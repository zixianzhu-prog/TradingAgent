"""What changed since the last run: research-ready list, ticket actions, gate verdicts, limit prices.

Each run saves a small snapshot (state/daily-snapshots/YYYY-MM-DD.json) and compares it with the latest earlier one.
A gate verdict can flip because a model read different passages, a filing changed, or an event reopened it; this
report puts every flip in front of a person instead of leaving it to be noticed. No model is used.

    python3 scripts/daily_changes.py                    # snapshot today and compare with the previous snapshot
    python3 scripts/daily_changes.py --seed DIR --date 2026-11-30   # snapshot from saved state files (a baseline)
"""
from __future__ import annotations

import argparse
import json
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOTS = ROOT / "state/daily-snapshots"
OUTPUT = ROOT / "state/daily-changes.json"
REPORT = ROOT / "outputs/daily-changes.md"
KEEP = 60
GATE_ZH = {"supply_chain_map": "供应链", "chokepoint_evidence": "卡脖子证据", "customer_dependency": "客户", "pure_play": "AI 纯度",
           "multi_node_control": "多环节控制", "earnings_validation": "财报", "counter_thesis": "反方", "management_governance": "治理"}
ACTION_ZH = {"buy": "模拟买入", "starter": "模拟试探仓", "wait": "等待", "avoid": "回避", None: "无"}
LIMIT_MOVE = 0.05
NEAR = 0.20   # a "wait" ticket whose price is at most 20% above its limit: close to the order range


def near_limit(old: dict, new: dict) -> list[dict]:
    """Waiting names close to their limit, nearest first, with the gap at the previous run. Not a change in itself:
    shown every day so a person sees a buy coming before the action flips."""
    rr = set(new.get("researchReady", []))
    out = []
    for t, b in new.get("tickets", {}).items():
        if b.get("action") != "wait" or not b.get("limit") or not b.get("price"):
            continue
        gap = b["price"] / b["limit"] - 1
        if 0 < gap <= NEAR:
            a = old.get("tickets", {}).get(t) or {}
            before = a["price"] / a["limit"] - 1 if a.get("limit") and a.get("price") else None
            out.append({"ticker": t, "price": b["price"], "limit": b["limit"], "gap": round(gap, 3),
                        "gapBefore": round(before, 3) if before is not None else None, "researchReady": t in rr})
    return sorted(out, key=lambda r: r["gap"])


def load(path: Path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return default


def snapshot(state: Path, day: str) -> dict:
    flt = load(state / "candidate-filter.json", {})
    companies = flt.get("companies", {}) if isinstance(flt.get("companies"), dict) else {}
    tickets = load(state / "order-tickets.json", {}).get("tickets", [])
    cites = load(state / "serenity-claude-citations.json", {}).get("companies", {})
    watched = set(flt.get("deepReview", [])) | {t["ticker"] for t in tickets}
    alerts = [a for a in load(state / "filing-alerts.json", {}).get("alerts", []) if a.get("level") == "高"]
    mgmt = [e for e in load(state / "management-changes.json", {}).get("events", []) if e.get("level") in ("高", "中")]
    recalls = [dict(r, ticker=t) for t, rs in load(state / "fda-recalls.json", {}).get("companies", {}).items() for r in rs if r.get("level") == "高"]
    return {
        "date": day,
        "recalls": [{k: r.get(k) for k in ("id", "ticker", "date", "product", "url")} for r in recalls],
        "mgmt": [{k: e.get(k) for k in ("id", "ticker", "date", "kind", "level", "quote", "url", "source")} for e in mgmt],
        "highFilings": [{k: a.get(k) for k in ("ticker", "form", "date", "label", "url", "accession")} for a in alerts],
        "researchReady": sorted(t for t, c in companies.items() if c.get("serenity") == "research-ready"),
        # AI-medicine candidate pool (passed the candidate filter): the live benchmark for the agent's picks (pre-registered 2026-12-31)
        "pool": sorted(t for t, c in companies.items() if c.get("pass")),
        "tickets": {t["ticker"]: {"action": t.get("action"), "limit": t.get("limitPrice"), "price": t.get("price")} for t in tickets},
        "gates": {t: {g: {"status": v.get("status"), "reason": (v.get("reason") or "")[:140]} for g, v in (cites.get(t) or {}).get("gates", {}).items()}
                  for t in sorted(watched) if t in cites},
    }


def compare(old: dict, new: dict) -> dict:
    rr_old, rr_new = set(old.get("researchReady", [])), set(new.get("researchReady", []))
    actions, limits = [], []
    for t in sorted(set(old.get("tickets", {})) | set(new.get("tickets", {}))):
        a, b = old.get("tickets", {}).get(t) or {}, new.get("tickets", {}).get(t) or {}
        if a.get("action") != b.get("action"):
            actions.append({"ticker": t, "from": a.get("action"), "to": b.get("action")})
        if a.get("limit") and b.get("limit") and abs(b["limit"] / a["limit"] - 1) >= LIMIT_MOVE:
            limits.append({"ticker": t, "from": a["limit"], "to": b["limit"]})
    gates = []
    for t in sorted(set(old.get("gates", {})) & set(new.get("gates", {}))):
        for g, v in new["gates"][t].items():
            before = (old["gates"][t].get(g) or {}).get("status")
            if before and before != v.get("status"):
                gates.append({"ticker": t, "gate": g, "from": before, "to": v.get("status"), "reason": v.get("reason")})
    return {"since": old.get("date"), "today": new.get("date"),
            "enteredResearchReady": sorted(rr_new - rr_old), "leftResearchReady": sorted(rr_old - rr_new),
            "ticketActions": actions, "limitMoves": limits, "gateFlips": gates, "nearLimit": near_limit(old, new),
            "highFilings": new_filings(old, new),
            "mgmtChanges": new_mgmt(old, new),
            "classOneRecalls": [r for r in new.get("recalls", []) if r["id"] not in {x["id"] for x in old.get("recalls", [])}
                                and ("recalls" in old or r["date"] > (old.get("date") or ""))],
            "quiet": not (rr_new ^ rr_old or actions or limits or gates)}


def previous(day: str) -> dict | None:
    files = sorted(p for p in SNAPSHOTS.glob("*.json") if p.stem < day)
    return load(files[-1], None) if files else None


def new_filings(old: dict, new: dict) -> list[dict]:
    """Important SEC filings (scripts/filing_alerts.py) on held or ticketed names that the last run had not seen.
    A pointer to read the filing, like nearLimit: it does not count as a change in our own outputs."""
    if "highFilings" in old:
        before = {a["accession"] for a in old["highFilings"]}
    else:   # older snapshot without the field: anything filed after its date is new
        before = {a["accession"] for a in new.get("highFilings", []) if a["date"] <= (old.get("date") or "")}
    out = {}
    for a in new.get("highFilings", []):
        if a["accession"] not in before:
            out.setdefault(a["accession"], a)
    return list(out.values())


def new_mgmt(old: dict, new: dict) -> list[dict]:
    """High and medium management changes (scripts/management_changes.py) the last run had not seen. Without the field
    in the old snapshot, only changes dated after it count, so the first run does not replay two months."""
    if "mgmt" in old:
        before = {e["id"] for e in old["mgmt"]}
        return [e for e in new.get("mgmt", []) if e["id"] not in before]
    return [e for e in new.get("mgmt", []) if e["date"] > (old.get("date") or "")]


def mgmt_text(rows: list[dict]) -> str:
    kind = {"leave": "离任", "join": "新任", "unknown": "人事变动"}
    return "管理层变化（请读原文）：" + "；".join(f"{e['ticker']} {e['date']} {kind.get(e['kind'], e['kind'])}（{e['level']}）{e['quote'][:80]}" for e in rows) if rows else ""


def filings_text(rows: list[dict]) -> str:
    return "重要新文件（请读原文，单子不因此自动改变）：" + "；".join(f"{a['ticker']} {a['date']} {a['form']} {a['label']}" for a in rows) if rows else ""


def near_text(rows: list[dict]) -> str:
    def one(r):
        was = f"，上次 +{r['gapBefore']:.1%}" if r.get("gapBefore") is not None else ""
        return f"{r['ticker']}{'（research-ready）' if r['researchReady'] else ''} 高出限价 {r['gap']:.1%}（${r['price']:.2f} / ${r['limit']:.2f}{was}）"
    return "接近买入区间（等待中，现价高出限价不到 20%）：" + "；".join(one(r) for r in rows) if rows else ""


def render(c: dict) -> str:
    if not c.get("since"):
        return "# 每日变化\n\n第一份快照，没有可对比的上一次运行。\n"
    lines = ["# 每日变化", "", f"{c['today']} 对比 {c['since']}。", ""]
    near = near_text(c.get("nearLimit") or [])
    files = filings_text(c.get("highFilings") or [])
    recall = ("新的 FDA 一级召回（请读原文）：" + "；".join(f"{r['ticker']} {r['date']} {r['product'][:60]}" for r in c.get("classOneRecalls") or [])) if c.get("classOneRecalls") else ""
    notes = [f"- {x}" for x in (mgmt_text(c.get("mgmtChanges") or []), recall, files, near) if x]
    if c["quiet"]:
        return "\n".join(lines + ["没有变化：research-ready 名单、下单动作、门槛结论和限价都和上一次一样。", ""] + (notes + [""] if notes else []))
    lines += notes
    if c["enteredResearchReady"] or c["leftResearchReady"]:
        lines.append(f"- research-ready 新进：{'、'.join(c['enteredResearchReady']) or '无'}；掉出：{'、'.join(c['leftResearchReady']) or '无'}")
    for a in c["ticketActions"]:
        lines.append(f"- {a['ticker']} 下单动作：{ACTION_ZH.get(a['from'], a['from'])} → {ACTION_ZH.get(a['to'], a['to'])}")
    for m in c["limitMoves"]:
        lines.append(f"- {m['ticker']} 限价：${m['from']:.2f} → ${m['to']:.2f}")
    for g in c["gateFlips"]:
        lines.append(f"- {g['ticker']} {GATE_ZH.get(g['gate'], g['gate'])}门槛：{g['from']} → {g['to']}。{g['reason']}")
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--seed", help="directory holding saved state files, to write a baseline snapshot")
    parser.add_argument("--date", default=date.today().isoformat())
    args = parser.parse_args()
    SNAPSHOTS.mkdir(parents=True, exist_ok=True)
    snap = snapshot(Path(args.seed) if args.seed else ROOT / "state", args.date)
    (SNAPSHOTS / f"{args.date}.json").write_text(json.dumps(snap, ensure_ascii=False, indent=1), encoding="utf-8")
    for old in sorted(SNAPSHOTS.glob("*.json"))[:-KEEP]:
        old.unlink()
    if args.seed:
        print(json.dumps({"seeded": args.date}))
        return
    prev = previous(args.date)
    changes = compare(prev, snap) if prev else {"since": None, "today": args.date, "quiet": True}
    changes["generatedAt"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    OUTPUT.write_text(json.dumps(changes, ensure_ascii=False, indent=2), encoding="utf-8")
    REPORT.write_text(render(changes), encoding="utf-8")
    print(json.dumps({k: changes.get(k) for k in ("since", "enteredResearchReady", "leftResearchReady", "quiet")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
