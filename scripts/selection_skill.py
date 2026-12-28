"""Selection skill without beating XBI (pre-registered 2026-12-27, docs/agent-memory.md).

Data: the 28 quarterly gate + historical-limit backtest dates, 2019-2025 (state/gate-price-backtest.json). Each row is
one company on one date with its 120-trading-day excess return over XBI. No model, no network.

  1. Decomposition: agent buys (research-ready within the v1 limit) vs the same date's AI-medicine candidates
     (research-ready, watch, reject): agent vs XBI = candidates vs XBI (the sector) + agent minus candidates (selection).
     Equal weight within a date, then across dates; medians alongside.
  2. Per-date spread: S = agent buys' average minus the candidates' average (dates with a buy and 3+ candidates);
     is the average S above 0? Sign-flip permutation across dates, two-sided, 10,000 draws, fixed seed.
  3. IC: per date, Spearman rank correlation between cheapness (minus the gap to the v1 limit) and the 120-day excess,
     over candidates with a limit and an outcome (5+ a date); is the average IC above 0? Same sign-flip test.
Robustness: only June 30 and December 31 (holding periods do not overlap; 14 dates), v3 limits, and candidates
including the non-AI-medicine companies.

    python3 scripts/selection_skill.py   -> state/selection-skill.json, outputs/selection-skill.md
"""
from __future__ import annotations

import json
import random
import statistics
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "state/gate-price-backtest.json"
STATE = ROOT / "state/selection-skill.json"
REPORT = ROOT / "outputs/selection-skill.md"
AI_MEDICINE = ("research-ready", "watch", "reject")
DRAWS, SEED = 10000, 20261227


def excess(r: dict) -> float | None:
    return ((r.get("outcomes") or {}).get("120") or {}).get("excess")


def usable(r: dict) -> bool:
    return r.get("status") == "ok" and excess(r) is not None


def ranks(xs: list[float]) -> list[float]:
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    out = [0.0] * len(xs)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        for k in range(i, j + 1):
            out[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return out


def spearman(x: list[float], y: list[float]) -> float | None:
    if len(x) < 3:
        return None
    rx, ry = ranks(x), ranks(y)
    mx, my = statistics.mean(rx), statistics.mean(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = (sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry)) ** 0.5
    return num / den if den else None


def sign_flip_p(values: list[float], draws: int = DRAWS, seed: int = SEED) -> float | None:
    """Two-sided p-value for mean != 0 by flipping the sign of each date's value."""
    if len(values) < 5:
        return None
    observed = abs(statistics.mean(values))
    rng = random.Random(seed)
    hits = sum(1 for _ in range(draws) if abs(statistics.mean([v if rng.random() < 0.5 else -v for v in values])) >= observed - 1e-12)
    return (hits + 1) / (draws + 1)


def by_date(rows: list[dict]) -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = {}
    for r in rows:
        out.setdefault(r["visible"], []).append(r)
    return dict(sorted(out.items()))


def analyse(picks: list[dict], in_key: str = "inRange", gap_key: str = "gap", groups=AI_MEDICINE,
            dates: set[str] | None = None) -> dict:
    rows = [r for r in picks if usable(r) and r["group"] in groups and (dates is None or r["visible"] in dates)]
    per = []
    for day, rs in by_date(rows).items():
        buys = [r for r in rs if r["group"] == "research-ready" and r.get(in_key)]
        u = [excess(r) for r in rs]
        cheap = [(-r[gap_key], excess(r)) for r in rs if r.get(gap_key) is not None]
        ic = spearman([c for c, _ in cheap], [e for _, e in cheap]) if len(cheap) >= 5 else None
        a = [excess(r) for r in buys]
        per.append({"date": day, "candidates": len(u), "buys": len(a), "candidateMean": statistics.mean(u),
                    "buyMean": statistics.mean(a) if a else None,
                    "spread": statistics.mean(a) - statistics.mean(u) if a and len(u) >= 3 else None,
                    "icN": len(cheap), "ic": ic})
    spreads = [d["spread"] for d in per if d["spread"] is not None]
    ics = [d["ic"] for d in per if d["ic"] is not None]
    with_buys = [d for d in per if d["spread"] is not None]
    buys_all = [excess(r) for r in rows if r["group"] == "research-ready" and r.get(in_key)]
    return {"dates": len(per), "rows": len(rows),
            "decomposition": {"datesWithBuys": len(with_buys),
                              "agentVsXbi": statistics.mean(d["buyMean"] for d in with_buys) if with_buys else None,
                              "sector": statistics.mean(d["candidateMean"] for d in with_buys) if with_buys else None,
                              "selection": statistics.mean(spreads) if spreads else None,
                              "agentMedian": statistics.median(buys_all) if buys_all else None,
                              "candidateMedian": statistics.median([excess(r) for r in rows]) if rows else None},
            "spread": {"n": len(spreads), "mean": statistics.mean(spreads) if spreads else None,
                       "median": statistics.median(spreads) if spreads else None,
                       "positive": sum(s > 0 for s in spreads), "p": sign_flip_p(spreads)},
            "ic": {"n": len(ics), "mean": statistics.mean(ics) if ics else None,
                   "median": statistics.median(ics) if ics else None,
                   "positive": sum(i > 0 for i in ics), "p": sign_flip_p(ics)},
            "perDate": per}


def verdict(main: dict) -> str:
    s, i = main["spread"], main["ic"]
    ok_s = (s["mean"] or 0) > 0 and s["p"] is not None and s["p"] < 0.10
    ok_i = (i["mean"] or 0) > 0 and i["p"] is not None and i["p"] < 0.10
    if ok_s and ok_i:
        return "有选股能力的证据：按时点的多空差和 IC 都为正且 p<0.10；没跑赢 XBI 主要是行业原因"
    if ok_s or ok_i:
        return "部分证据：" + ("按时点的多空差" if ok_s else "IC") + " 为正且 p<0.10，另一项不显著"
    return "还没有选股能力的统计证据；Agent 目前是研究工具"


def main() -> None:
    picks = json.loads(SOURCE.read_text(encoding="utf-8"))["picks"]
    half = {r["visible"] for r in picks if r["visible"][5:] in ("06-30", "12-31")}
    out = {"generatedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"), "method": __doc__.split("\n\n")[1].strip(),
           "main": analyse(picks),
           "nonOverlapping": analyse(picks, dates=half),
           "v3": analyse(picks, in_key="inRangeV3", gap_key="gapV3"),
           "allCandidates": analyse(picks, groups=AI_MEDICINE + ("not-ai-medicine",))}
    out["verdict"] = verdict(out["main"])
    STATE.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    REPORT.write_text(render(out), encoding="utf-8")
    m = out["main"]
    print(json.dumps({"decomposition": m["decomposition"], "spread": m["spread"], "ic": m["ic"], "verdict": out["verdict"]},
                     ensure_ascii=False, default=lambda x: round(x, 4)))


def pct(x) -> str:
    return "—" if x is None else f"{x * 100:+.1f}%"


def num(x, d=3) -> str:
    return "—" if x is None else f"{x:+.{d}f}"


def render(o: dict) -> str:
    m = o["main"]
    d = m["decomposition"]
    lines = ["# 选股能力：不跑赢 XBI，怎么证明 Agent 会挑", "",
             f"生成时间：{o['generatedAt'][:10]}。2026-12-27 事先写下的检验（docs/agent-memory.md）；数据是 2019–2025 原 28 个时点的门槛 + 历史限价回测，"
             "每家公司之后 120 个交易日相对 XBI 的超额。", "", f"**结论：{o['verdict']}**", "",
             "## 1. 收益拆分（每个时点等权，再跨时点平均）", "",
             "| 部分 | 平均 |", "| --- | ---: |",
             f"| Agent 买入组对 XBI | {pct(d['agentVsXbi'])} |",
             f"| 其中：AI 医疗候选池对 XBI（行业） | {pct(d['sector'])} |",
             f"| 其中：Agent 减候选池（选股） | {pct(d['selection'])} |", "",
             f"有买入的时点 {d['datesWithBuys']} 个。中位数：Agent 买入组 {pct(d['agentMedian'])}，候选池 {pct(d['candidateMedian'])}。", "",
             "## 2. 按时点的多空差、3. IC", "",
             "| 检验 | 时点数 | 平均 | 中位数 | 为正的时点 | p |", "| --- | ---: | ---: | ---: | ---: | ---: |"]
    for key, label in (("main", "全部 28 个时点（主）"), ("nonOverlapping", "只用 6-30、12-31（持有期不重叠）"),
                       ("v3", "v3 限价"), ("allCandidates", "候选池含非 AI 医疗公司")):
        x = o[key]
        s, i = x["spread"], x["ic"]
        lines.append(f"| 多空差：{label} | {s['n']} | {pct(s['mean'])} | {pct(s['median'])} | {s['positive']}/{s['n']} | {num(s['p'])} |")
        lines.append(f"| IC：{label} | {i['n']} | {num(i['mean'])} | {num(i['median'])} | {i['positive']}/{i['n']} | {num(i['p'])} |")
    lines += ["", "## 逐个时点（主）", "", "| 时点 | 候选 | 买入 | 候选池平均 | 买入组平均 | 差 | IC（家数） |", "| --- | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for r in m["perDate"]:
        lines.append(f"| {r['date']} | {r['candidates']} | {r['buys']} | {pct(r['candidateMean'])} | {pct(r['buyMean'])} | "
                     f"{pct(r['spread'])} | {num(r['ic'], 2)}（{r['icN']}） |")
    lines += ["", "说明：相邻季度的 120 日持有期部分重叠，所以另报只用半年一个时点的结果；同一家公司会在多个时点出现。"
              "这些检验衡量的是\"在同一批 AI 医疗公司里挑得好不好\"，不是\"能不能跑赢 XBI\"。"]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    main()
