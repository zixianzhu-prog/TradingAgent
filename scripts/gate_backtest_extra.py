"""Readout for the two gate-backtest extensions pre-registered 2026-12-25 (see docs/agent-memory.md):

  * early dates (2016-03-31 to 2018-12-31, original candidate rule), history never looked at before;
  * wider candidate lists (state/gate-backtest/wide/, all 40 dates), companies never graded before.

Same frozen machinery as gate_price_backtest: historical limits v1 and v3 (early dates use the pooled 2015-2018 peer
multiple), outcomes over 120 trading days against XBI from the first close after the date, and same-window (91 days
either side) specialist-fund new positions, 2015-2017 ones from state/fund-13f-early.json. Primary for each extension:
research-ready within the v1 limit vs the funds, and vs above the limit; v3 alongside; company-level values (one per
company) as the clustering check; original 2019-2025 + both extensions as the secondary pooled view. Coverage of the
grading is reported with every number. Run it once the grading is done (or the model quota is gone), not mid-way.

    SEC_USER_AGENT="Name email" ai-fund-lab/.venv/bin/python -I scripts/gate_backtest_extra.py
"""
from __future__ import annotations

import json
import os
import statistics
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I drops PYTHONPATH

import agent_vs_funds as avf  # noqa: E402
import backtest_ledger as bl  # noqa: E402
import fund_13f_history as fh  # noqa: E402
import gate_backtest as gb  # noqa: E402
import gate_backtest_wide as gw  # noqa: E402
import gate_price_backtest as gp  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "state/gate-backtest-extra.json"
REPORT = ROOT / "outputs/gate-backtest-extra.md"
EARLY_FUNDS = ROOT / "state/fund-13f-early.json"
fh.START = "2015-06-01"                                    # outcomes for 2016 dates need closes from before 2018
fh.PRICES = ROOT / "state/gate-backtest/readout-prices.json"


def snapshots() -> list[tuple[str, dict]]:
    out = [("early", gb.load_snapshot(d)) for d in gb.EARLY_DATES if gb.snapshot_path(d).exists()]
    out += [("wide", json.loads(p.read_text(encoding="utf-8"))) for p in sorted(gw.WIDE_DIR.glob("*.json"))]
    return out


def coverage(snaps: list[tuple[str, dict]]) -> dict:
    out = {}
    for source, s in snaps:
        c = out.setdefault(source, {"dates": 0, "companies": 0, "graded": 0, "researchReady": 0})
        c["dates"] += 1
        c["companies"] += len(s["companies"])
        c["graded"] += sum(1 for x in s["companies"] if (x.get("gates") or {}).get("decision") in gp.DECIDED)
        c["researchReady"] += sum(1 for x in s["companies"] if (x.get("gates") or {}).get("decision") == "research-ready")
    return out


def company_values(rows: list[dict], horizon: int = 120) -> list[float]:
    by: dict[str, list[float]] = {}
    for r in rows:
        v = (r.get("outcomes", {}).get(str(horizon)) or {}).get("excess")
        if v is not None:
            by.setdefault(r["ticker"], []).append(v)
    return [statistics.median(v) for v in by.values()]


def compare(picks: list[dict], funds: list[dict]) -> dict:
    """research-ready within the limit vs same-window funds and vs above the limit, for v1 and v3."""
    ready = [r for r in picks if r["group"] == "research-ready"]
    ok = [r for r in ready if r.get("status") == "ok"]
    window = avf.same_window(ready, funds) if ready else []
    out = {"funds": avf.summary(window) if window else None, "researchReady": len(ready)}
    for v, key in (("v1", "inRange"), ("v3", "inRangeV3")):
        rin = [r for r in ok if r.get(key)]
        rout = [r for r in ok if r.get(key) is False]
        a, f, b = fh.values(rin), fh.values(window), fh.values(rout)
        ca = company_values(rin)
        out[v] = {"in": avf.summary(rin) if rin else None, "above": avf.summary(rout) if rout else None,
                  "pFunds": bl.permutation_p(a, f), "pAbove": bl.permutation_p(a, b),
                  "companyMedian": round(statistics.median(ca), 4) if ca else None, "companies": len(ca),
                  "pCompanyFunds": bl.permutation_p(ca, f),
                  "values": {"in": a, "above": b, "funds": f, "companyIn": ca}}
    return out


def evaluate(snaps: list[tuple[str, dict]], agent: str) -> list[dict]:
    pairs = [(source, s["as_of"], c) for source, s in snaps for c in s["companies"]
             if (c.get("gates") or {}).get("decision") in gp.DECIDED]
    tickers = sorted({c["ticker"] for _, _, c in pairs})
    px = {}
    for i in range(0, len(tickers), 150):
        px.update(gp.closes_with_splits(tickers[i:i + 150]))
    multiples = json.loads((ROOT / "state/exit-multiple-history.json").read_text(encoding="utf-8"))["years"]
    sics = gp.sic_codes(sorted({str(c.get("cik")) for _, _, c in pairs if c.get("cik")}), agent)
    facts, picks = {}, []
    for source, as_of, c in pairs:
        if c["ticker"] not in facts:
            facts[c["ticker"]] = gp.facts_for(c["ticker"], c.get("cik"), agent)
        r = gp.evaluate_pick(c, as_of, facts[c["ticker"]], px.get(c["ticker"]), gp.peer_multiple(multiples, as_of),
                             sics.get(str(c.get("cik"))))
        picks.append({**r, "source": source, "tier": c.get("tier"), "rank": c.get("rank"),
                      "backend": (c.get("gates") or {}).get("backend", "claude")})
    avf.score(picks, fh.prices(tickers))
    return picks


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--part", choices=("all", "early"), default="all",
                        help="early: read only the early dates (they are read as soon as they are graded; the wider lists "
                             "are read once, at the fixed readout point)")
    part = parser.parse_args().part
    agent = os.getenv("SEC_USER_AGENT", "")
    if "@" not in agent:
        sys.exit("Set SEC_USER_AGENT with your contact email (SEC fair-access policy).")
    snaps = [x for x in snapshots() if part == "all" or x[0] == "early"]
    picks = evaluate(snaps, agent)
    early_funds = json.loads(EARLY_FUNDS.read_text(encoding="utf-8"))["events"] if EARLY_FUNDS.exists() else []
    funds = early_funds + json.loads(fh.STATE.read_text(encoding="utf-8"))["events"]
    original = [r for r in json.loads(gp.STATE.read_text(encoding="utf-8"))["picks"]]
    early = [r for r in picks if r["source"] == "early"]
    wide = [r for r in picks if r["source"] == "wide"]
    payload = {"generatedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"), "method": __doc__.split("\n\n")[1].strip(),
               "coverage": coverage(snaps), "earlyFundEvents": len(early_funds),
               "part": part, "early": compare(early, funds),
               "wide": compare(wide, funds) if part == "all" else None,
               "wideByPeriod": {"2016-2018": compare([r for r in wide if r["visible"] < "2019-01-01"], funds),
                                "2019-2025": compare([r for r in wide if r["visible"] >= "2019-01-01"], funds)} if part == "all" else None,
               "pooled": compare(original + early + wide, funds) if part == "all" else None,
               # Amendment 2026-12-27: the wider list was graded by two models; report each part's direction.
               "wideByBackend": {b: compare([r for r in wide if r.get("backend") == b], funds) for b in ("claude", "codex")}
               if part == "all" else None,
               "picks": picks}
    STATE.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
    REPORT.write_text(render(payload), encoding="utf-8")
    print(json.dumps({k: {"in": (payload[k]["v1"]["in"] or {}).get("median"), "n": (payload[k]["v1"]["in"] or {}).get("n"),
                          "funds": (payload[k]["funds"] or {}).get("median"), "p": payload[k]["v1"]["pFunds"]}
                      for k in ("early", "wide", "pooled") if payload.get(k)}, ensure_ascii=False))


def pct(x) -> str:
    return "—" if x is None else f"{x * 100:+.1f}%"


def pv(x) -> str:
    return "样本不足" if x is None else f"{x:.3f}"


def render(p: dict) -> str:
    cov = p["coverage"]
    lines = ["# 门槛回测的两项扩展：2016–2018 早期时点和放宽候选名单", "",
             f"生成时间：{p['generatedAt'][:10]}。两项都在 2026-12-25 事先写下规则（docs/agent-memory.md），打分代码、限价公式全部冻结。"
             "120 个交易日相对 XBI；基金是同期（前后 91 天）公开的专业基金 13F 新建仓。", "",
             "| 扩展 | 时点 | 候选 | 已打分 | research-ready |", "| --- | ---: | ---: | ---: | ---: |"]
    for k, label in (("early", "早期时点（原规则）"), ("wide", "放宽候选名单（新增公司）")):
        c = cov.get(k) or {}
        lines.append(f"| {label} | {c.get('dates', 0)} | {c.get('companies', 0)} | {c.get('graded', 0)} | {c.get('researchReady', 0)} |")
    lines.append("")
    for k, label in (("early", "早期时点 2016–2018（主读法）"), ("wide", "放宽候选名单（主读法：只看新增公司）"),
                     ("pooled", "合并：原 2019–2025 + 早期 + 放宽（次要）")):
        x = p.get(k)
        if not x:
            lines += [f"## {label}", "", "还没到事先定的读结果时点，未读。", ""]
            continue
        lines += [f"## {label}", "", "| 组 | 次数 | 公司 | 中位数 | 跑赢 XBI | 对基金 p | 对高于限价 p |", "| --- | ---: | ---: | ---: | ---: | ---: | ---: |"]
        for v in ("v1", "v3"):
            s, a = x[v]["in"] or {}, x[v]["above"] or {}
            lines.append(f"| research-ready 在 {v} 限价以内 | {s.get('n', 0)} | {s.get('companies', 0)} | {pct(s.get('median'))} | "
                         f"{pct(s.get('hit'))[1:] if s.get('hit') is not None else '—'} | {pv(x[v]['pFunds'])} | {pv(x[v]['pAbove'])} |")
            lines.append(f"| research-ready 高于 {v} 限价 | {a.get('n', 0)} | {a.get('companies', 0)} | {pct(a.get('median'))} | "
                         f"{pct(a.get('hit'))[1:] if a.get('hit') is not None else '—'} | | |")
        f = x["funds"] or {}
        lines += [f"| 同期基金新建仓 | {f.get('n', 0)} | {f.get('companies', 0)} | {pct(f.get('median'))} | "
                  f"{pct(f.get('hit'))[1:] if f.get('hit') is not None else '—'} | | |", "",
                  f"按公司聚类（每家公司一个值）：v1 限价以内 {x['v1']['companies']} 家，中位数 {pct(x['v1']['companyMedian'])}，对基金 p = {pv(x['v1']['pCompanyFunds'])}。", ""]
    if p.get("wideByBackend"):
        lines += ["## 放宽名单：按打分模型分开（12-27 修正要求）", "", "| 模型 | research-ready 在 v1 限价以内 | 中位数 | 高于限价 | 中位数 | 同期基金 |",
                  "| --- | ---: | ---: | ---: | ---: | ---: |"]
        for b, x in p["wideByBackend"].items():
            i, a2, f = x["v1"]["in"] or {}, x["v1"]["above"] or {}, x["funds"] or {}
            lines.append(f"| {b} | {i.get('n', 0)} | {pct(i.get('median'))} | {a2.get('n', 0)} | {pct(a2.get('median'))} | {pct(f.get('median'))} |")
        lines.append("")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    main()
