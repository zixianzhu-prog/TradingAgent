"""Backtest of the departure checklist (scripts/management_changes.py): do CEO/CFO/president departures that the
checklist marks "close review" do worse afterwards than those that look like an orderly handover?

1. Events: SEC full-text search for 8-Ks with Item 5.02 from 2021 to 2025 that name a CEO, CFO or president leaving,
   kept to health-care SIC codes; one event per company per 90 days.
2. Each filing (main document and EX-99) is read and run through the same rules as the live checklist:
   events_from_text (the departure sentence and its level), wording_checks (retire/resign/dismissed, timing,
   successor, disagreement) and the company's other filings within 30 days (nearby: earnings, restructuring,
   delisting notice, offerings, late filings). Insider trades and the founder check are left out here (too many
   requests); the verdict uses the remaining signals with the live thresholds.
3. Outcome: excess return over XBI from the close of the next session to +20, +63, +126 and +252 trading days,
   by verdict. No model.

    SEC_USER_AGENT="Name email" PYTHONPATH=scripts ai-fund-lab/.venv/bin/python scripts/departure_backtest.py
"""
from __future__ import annotations

import html
import json
import os
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import beneficiary_mapper as mapper  # noqa: E402
import guidance_cut_backtest as cut  # noqa: E402
import guidance_drop_backtest as gb  # noqa: E402
import management_changes as mc  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "state/departure-backtest"
REPORT = ROOT / "outputs/departure-backtest.md"
QUERIES = ('"chief executive officer" resign', '"chief executive officer" "step down"', '"chief executive officer" retire',
           '"chief financial officer" resign', '"chief financial officer" "step down"', '"chief financial officer" retire',
           '"president" resign "effective immediately"', '"chief executive officer" terminated', '"interim chief executive officer"',
           '"interim chief financial officer"')
HORIZONS = cut.HORIZONS
VERDICTS = ("像有序交接", "需复核", "需重点复核")


def read_filing(hit: dict, agent: str) -> tuple[str, dict]:
    adsh, name = hit["id"].split(":", 1)
    base = f"https://www.sec.gov/Archives/edgar/data/{hit['cik']}/{adsh.replace('-', '')}"
    texts = []
    for doc in [name] + [x["name"] for x in mapper.http_json(base + "/index.json", agent)["directory"]["item"]
                         if re.search(r"ex(?:hibit)?[-_a-z]{0,3}99", x["name"], re.I) and x["name"].endswith((".htm", ".html")) and x["name"] != name]:
        try:
            texts.append(html.unescape(re.sub(r"<[^>]+>", " ", mapper.http_text(f"{base}/{doc}", agent))))
        except Exception:
            continue
        time.sleep(0.12)
    return " ".join(texts), {"url": f"{base}/{name}"}


def classify(hit: dict, agent: str, docs: dict, subs: dict) -> dict | None:
    key = hit["id"]
    if key not in docs:
        try:
            text, meta = read_filing(hit, agent)
            found = [e for e in mc.events_from_text(text) if e["kind"] == "leave"]
            docs[key] = {**meta, "event": found[0] if found else None, "wording": mc.wording_checks(text, hit["filed"]) if found else None}
        except Exception as exc:
            docs[key] = {"error": str(exc)[:120]}
    d = docs[key]
    if not d.get("event") or d["event"]["level"] != "高":      # CEO, CFO or president leaving only
        return None
    if hit["cik"] not in subs:
        try:
            subs[hit["cik"]] = mapper.http_json(f"https://data.sec.gov/submissions/CIK{int(hit['cik']):010d}.json", agent)["filings"]["recent"]
        except Exception:
            subs[hit["cik"]] = {}
        time.sleep(0.12)
    near = mc.nearby(subs[hit["cik"]], hit["filed"]) if subs[hit["cik"]] else {"events": []}
    ctx = {"wording": d["wording"] or {}, "nearby": near["events"], "sells": 0, "buys": 0}
    a = mc.assess(d["event"], ctx, [], 0)
    return {"ticker": hit["ticker"], "filed": hit["filed"], "company": hit["company"], "url": d["url"], "quote": d["event"]["quote"][:240],
            "verdict": a["verdict"], "tier": a.get("tier"), "score": a.get("score"), "red": a["red"], "green": a["green"]}


def dedupe(rows: list[dict]) -> list[dict]:
    out, last = [], {}
    from datetime import date
    for r in sorted(rows, key=lambda r: (r["ticker"], r["filed"])):
        prev = last.get(r["ticker"])
        if prev and (date.fromisoformat(r["filed"]) - date.fromisoformat(prev)).days < 90:
            continue
        last[r["ticker"]] = r["filed"]
        out.append(r)
    return out


def render(rows: list[dict], events: int, generated: str) -> str:
    pct = lambda v: "—" if v is None else f"{v:+.1%}"
    lines = ["# 回测：离任背景核查有没有用", "",
             f"生成：{generated}。事件：2021–2025 年医疗公司 8-K（Item 5.02）里 CEO、CFO 或总裁离任 {events} 次（同一公司 90 天内只算一次），"
             f"有股价可算的 {len(rows)} 次。每份公告按实时系统同一套规则判断（退休/辞职/解职、生效时间、继任、是否声明无分歧、前后 30 天的其他文件）；"
             "内部人交易和创始人检查在这里没做（请求太多），其余阈值与实时系统相同。", "",
             "| 期限 | 结论 | 样本 | 中位超额（对 XBI） | 跑赢 XBI 比例 | 中位数 90% 区间 |", "|---|---|---:|---:|---:|---|"]
    for h in HORIZONS:
        for v in VERDICTS:
            s = gb.summary([r[str(h)] for r in rows if r["verdict"] == v and str(h) in r])
            if s["n"]:
                lines.append(f"| {h} 交易日 | {v} | {s['n']} | {pct(s['median'])} | {s['beatXbi']:.0%} | {pct(s['ci90'][0])} 至 {pct(s['ci90'][1])} |")
    lines += ["", "## 分训练期和检验期（防止看着结果定规则）", "",
              "打分权重只用 2021–2023 年的数据确定（每个信号的方向），2024–2025 年是规则没见过的检验期。", "",
              "| 时期 | 档位 | 样本 | 63 日中位 | 63 日 90% 区间 | 126 日中位 | 126 日 90% 区间 |", "|---|---|---:|---:|---|---:|---|"]
    for period, part in (("训练 2021–2023", [r for r in rows if r["filed"] < "2024-01-01"]), ("检验 2024–2025", [r for r in rows if r["filed"] >= "2024-01-01"])):
        for v in VERDICTS:
            a = gb.summary([r["63"] for r in part if r["verdict"] == v and "63" in r])
            b = gb.summary([r["126"] for r in part if r["verdict"] == v and "126" in r])
            if a["n"]:
                lines.append(f"| {period} | {v} | {a['n']} | {pct(a['median'])} | {pct(a['ci90'][0])} 至 {pct(a['ci90'][1])} | "
                             f"{pct(b.get('median'))} | {pct(b['ci90'][0]) if b['n'] else '—'} 至 {pct(b['ci90'][1]) if b['n'] else '—'} |")
    lines += ["", "## 公告当天反应", "", "| 结论 | 样本 | 中位反应 |", "|---|---:|---:|"]
    for v in VERDICTS:
        s = gb.summary([r["reaction"] for r in rows if r["verdict"] == v])
        if s["n"]:
            lines.append(f"| {v} | {s['n']} | {pct(s['median'])} |")
    lines += ["", "## 局限", "",
              "- 已退市、被收购的公司常常没有股价，样本偏向幸存公司。",
              "- 清单只按公告措辞判断，可能误读；结论是复核优先级，不是对公司的判断。",
              "- 这里少了内部人交易和创始人两项信号，比实时系统宽松。",
              "- 分档：像有序交接 = 低风险（总分 ≤ 0），需复核 = 中风险（1–2 分），需重点复核 = 高风险（≥ 3 分），权重见 scripts/management_changes.py。", ""]
    return "\n".join(lines)


def main() -> None:
    agent = os.environ.get("SEC_USER_AGENT")
    if not agent:
        raise SystemExit("SEC_USER_AGENT is required; nothing was run.")
    CACHE.mkdir(parents=True, exist_ok=True)
    hits_path, docs_path = CACHE / "hits.json", CACHE / "docs.json"
    hits = json.loads(hits_path.read_text()) if hits_path.exists() else gb.search(agent, queries=QUERIES, item="5.02")
    hits_path.write_text(json.dumps(hits, ensure_ascii=False))
    unique = {}
    for h in hits:
        unique.setdefault((h["ticker"], h["filed"]), h)
    print(f"{len(hits)} hits, {len(unique)} filings", flush=True)
    docs = json.loads(docs_path.read_text()) if docs_path.exists() else {}
    subs, events = {}, []
    for i, h in enumerate(sorted(unique.values(), key=lambda h: h["filed"])):
        r = classify(h, agent, docs, subs)
        if r:
            events.append(r)
        if i % 50 == 0:
            docs_path.write_text(json.dumps(docs, ensure_ascii=False))
    docs_path.write_text(json.dumps(docs, ensure_ascii=False))
    events = dedupe(events)
    print(f"{len(events)} CEO/CFO/president departures", flush=True)
    px = gb.prices([e["ticker"] for e in events])
    rows = []
    for e in events:
        o = cut.outcome({"ticker": e["ticker"], "filed": e["filed"], "url": e["url"], "company": e["company"]}, px)
        if o:
            rows.append({**e, **{k: o[k] for k in o if k in ("reaction", "exitDay") or k.isdigit()}})
    generated = datetime.now(timezone.utc).isoformat(timespec="seconds")
    (CACHE / "results.json").write_text(json.dumps({"generatedAt": generated, "events": len(events), "rows": rows}, ensure_ascii=False, indent=1))
    REPORT.write_text(render(rows, len(events), generated), encoding="utf-8")
    print(f"{len(rows)} with prices", flush=True)


if __name__ == "__main__":
    main()
