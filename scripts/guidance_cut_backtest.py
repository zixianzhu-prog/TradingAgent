"""Backtest: a health-care company lowers full-year guidance. Is selling the next day still worth it?

The invalidation monitor (invalidation_monitor.py) triggers when the latest earnings release lowers guidance. This
tests whether acting on that trigger the day after the release has historically avoided further losses, using only
SEC text and prices, no model:

1. Events: SEC full-text search for earnings 8-Ks (Item 2.02) from 2021 to 2025 with guidance-cut wording, kept to
   health-care SIC codes. Each press release is read and its direction checked with the order-ticket rule
   (order_tickets.guidance_from_text); only "lowered" counts.
2. Reaction: excess return over XBI from the close before the filing to the next trading day's close (the part we
   cannot avoid, because the monitor only sees the filing after it is public).
3. After: excess return from that next day's close to +20, +63, +126 and +252 trading days. Compared with the
   raised-guidance events measured the same way (state/guidance-backtest/hits.json and docs.json) as the base rate.
Medians with a bootstrap 90% interval. Delisted companies often have no price history in Yahoo (survivorship bias,
which here makes the cut group look better than it was).

    SEC_USER_AGENT="Name email" PYTHONPATH=scripts ai-fund-lab/.venv/bin/python scripts/guidance_cut_backtest.py
"""
from __future__ import annotations

import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import guidance_drop_backtest as gb  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "state/guidance-cut-backtest"
REPORT = ROOT / "outputs/guidance-cut-backtest.md"
QUERIES = ('"lowers full year" guidance', '"lowering full year" guidance', '"reduces full year" guidance',
           '"lowered" "full year" guidance', '"lowers" "revenue guidance"', '"lowering" "revenue guidance"',
           '"reducing" "revenue guidance"', '"revises full year" guidance', '"withdraws" guidance',
           '"lowers 2021"', '"lowers 2022"', '"lowers 2023"', '"lowers 2024"', '"lowers 2025"')
HORIZONS = (20, 63, 126, 252)


def outcome(event: dict, px: dict) -> dict | None:
    s, x = px.get(event["ticker"]), px.get("XBI")
    if not s or not x:
        return None
    days = sorted(d for d in s if d in x)
    before = [d for d in days if d < event["filed"]]
    after = [d for d in days if d >= event["filed"]]
    if not before or len(after) < 2:
        return None
    d0 = before[-1]
    # the filing date's own close if it was filed before the open is unknowable here; the next session is the first
    # one where the monitor can have acted
    d1 = after[1] if after[0] == event["filed"] else after[0]
    rel = lambda a, b: (s[b] / s[a] - 1) - (x[b] / x[a] - 1)
    row = {"ticker": event["ticker"], "filed": event["filed"], "exitDay": d1, "reaction": round(rel(d0, d1), 4),
           "url": event.get("url"), "company": event.get("company")}
    i1 = days.index(d1)
    for h in HORIZONS:
        if i1 + h < len(days):
            row[str(h)] = round(rel(d1, days[i1 + h]), 4)
    return row


def render(cut: list[dict], base: list[dict], events: int, generated: str) -> str:
    pct = lambda v: "—" if v is None else f"{v:+.1%}"
    react = gb.summary([r["reaction"] for r in cut])
    lines = ["# 回测：指引下调后第二天卖出，还来得及吗", "",
             f"生成：{generated}。事件：2021-01 至 2025-09 医疗公司季报 8-K（Item 2.02）里下调全年指引的 {events} 次"
             f"（按单子同一规则逐份确认为\"下调\"）；有股价可算的 {len(cut)} 次。对照：同期上调指引的 {len(base)} 次，用同样方法计算。", "",
             "认错监控只能在公告出来之后看到它，所以分两段：", "",
             f"- **公告反应（躲不掉）**：公告前一日收盘到下一个交易日收盘，相对 XBI 中位 {pct(react.get('median'))}"
             f"（90% 区间 {pct(react['ci90'][0])} 至 {pct(react['ci90'][1])}，{react['n']} 次）。" if react["n"] else "- 公告反应：无样本。",
             "- **之后（卖出能躲掉的部分）**：从下一个交易日收盘起算，相对 XBI 的超额收益。", "",
             "| 期限 | 组 | 样本 | 中位超额 | 平均超额 | 跑赢 XBI 比例 | 中位数 90% 区间 |", "|---|---|---:|---:|---:|---:|---|"]
    for h in HORIZONS:
        for name, group in (("指引下调", cut), ("指引上调（对照）", base)):
            s = gb.summary([r[str(h)] for r in group if str(h) in r])
            if s["n"]:
                lines.append(f"| {h} 交易日 | {name} | {s['n']} | {pct(s['median'])} | {pct(s['mean'])} | {s['beatXbi']:.0%} | {pct(s['ci90'][0])} 至 {pct(s['ci90'][1])} |")
    lines += ["", "## 结论", "", conclusion(cut, base), "",
              "## 局限", "",
              "- 已退市、被收购的公司在 Yahoo 常常没有股价。下调指引后退市的公司更多，所以下调组的真实结果可能比表里更差。",
              "- 指引方向只按新闻稿措辞判断（与单子同一规则），没有区分下调幅度，也没有对比分析师预期。",
              "- \"下调\"规则也会命中撤回指引（withdraw），2021 年初有部分是疫情相关。",
              "", "## 事件明细", "",
              "| 公司 | 申报日 | 公告反应 | 之后 20 日 | 63 日 | 252 日 | 原文 |", "|---|---|---:|---:|---:|---:|---|"]
    for r in sorted(cut, key=lambda r: r["filed"]):
        lines.append(f"| {r['ticker']} | {r['filed']} | {pct(r['reaction'])} | {pct(r.get('20'))} | {pct(r.get('63'))} | {pct(r.get('252'))} | [8-K]({r['url']}) |")
    return "\n".join(lines) + "\n"


def verdict(cut: list[dict], base: list[dict], h: int = 252) -> dict:
    a = gb.summary([r[str(h)] for r in cut if str(h) in r])
    b = gb.summary([r[str(h)] for r in base if str(h) in r])
    if a["n"] < 15 or not b["n"]:
        return {"horizon": h, "n": a["n"], "supported": None}
    return {"horizon": h, "n": a["n"], "median": a["median"], "ci90": a["ci90"], "baseMedian": b["median"],
            "supported": a["ci90"][1] < b["median"]}


def conclusion(cut: list[dict], base: list[dict]) -> str:
    parts = []
    for h in HORIZONS:
        v = verdict(cut, base, h)
        if v["supported"] is None:
            parts.append(f"{h} 交易日：样本 {v['n']} 个，不下结论")
            continue
        parts.append(f"{h} 交易日：下调组中位 {v['median']:+.1%}（90% 区间 {v['ci90'][0]:+.1%} 至 {v['ci90'][1]:+.1%}），"
                     f"上调对照 {v['baseMedian']:+.1%}，{'区间整体低于对照' if v['supported'] else '区间与对照重叠'}")
    v = verdict(cut, base)
    tail = ("下调后第二天卖出，平均能躲掉之后一年里比上调公司更差的那一段，认错规则有数据支持。" if v.get("supported")
            else "下调后第二天再卖，之后一年并不比上调公司差得明显，损失主要发生在公告当天；认错规则保留，但不能声称它能躲掉后续损失。"
            if v.get("supported") is False else "样本不足，不下结论。")
    return "；".join(parts) + "。" + tail


def main() -> None:
    agent = os.environ.get("SEC_USER_AGENT")
    if not agent:
        raise SystemExit("SEC_USER_AGENT is required; nothing was run.")
    CACHE.mkdir(parents=True, exist_ok=True)
    hits_path, docs_path = CACHE / "hits.json", CACHE / "docs.json"
    hits = json.loads(hits_path.read_text()) if hits_path.exists() else gb.search(agent, queries=QUERIES)
    hits_path.write_text(json.dumps(hits, ensure_ascii=False))
    print(f"{len(hits)} health-care earnings 8-K hits", flush=True)
    docs = json.loads(docs_path.read_text()) if docs_path.exists() else {}
    events = gb.confirm(hits, agent, docs, direction="lowered")
    docs_path.write_text(json.dumps(docs, ensure_ascii=False))
    print(f"{len(events)} confirmed guidance cuts", flush=True)
    raised_hits = json.loads((gb.CACHE / "hits.json").read_text())
    raised_docs = json.loads((gb.CACHE / "docs.json").read_text())
    raised = gb.confirm(raised_hits, agent, raised_docs)    # all cached: no SEC requests
    px = gb.prices([e["ticker"] for e in events + raised])
    cut = [r for r in (outcome(e, px) for e in events) if r]
    base = [r for r in (outcome(e, px) for e in raised) if r]
    generated = datetime.now(timezone.utc).isoformat(timespec="seconds")
    (CACHE / "results.json").write_text(json.dumps({"generatedAt": generated, "events": len(events), "rows": cut,
                                                    "verdict": verdict(cut, base),
                                                    "baseCount": len(base), "baseRows": base}, ensure_ascii=False, indent=1))
    REPORT.write_text(render(cut, base, len(events), generated), encoding="utf-8")
    print(f"{len(cut)} cuts with prices; {len(base)} raises as base", flush=True)


if __name__ == "__main__":
    main()
