"""Cross-check of the pre-registered selection-skill tests (scripts/selection_skill.py) with alphalens-reloaded,
the standard open-source factor-analysis tool (github.com/stefan-jansen/alphalens-reloaded).

Same data and the same 28 dates: factor = cheapness (minus the gap to the v1 limit), forward return = the stored
120-trading-day excess over XBI, universe = AI-medicine candidates (research-ready, watch, reject). alphalens computes
the per-date Spearman IC (with its t-statistic) and the mean return by factor quintile. Nothing new is tested; this only
checks that a standard tool reproduces our numbers. No model, no network.

    <venv with alphalens-reloaded>/bin/python scripts/selection_skill_alphalens.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pandas as pd
from alphalens import performance as perf
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "state/gate-price-backtest.json"
STATE = ROOT / "state/selection-skill-alphalens.json"
REPORT = ROOT / "outputs/selection-skill-alphalens.md"
AI_MEDICINE = ("research-ready", "watch", "reject")


def factor_data(picks: list[dict], gap_key: str = "gap", quantiles: int = 5) -> pd.DataFrame:
    rows = []
    for r in picks:
        ex = ((r.get("outcomes") or {}).get("120") or {}).get("excess")
        if r.get("status") != "ok" or r["group"] not in AI_MEDICINE or ex is None or r.get(gap_key) is None:
            continue
        rows.append({"date": pd.Timestamp(r["visible"]), "asset": r["ticker"], "120D": ex, "factor": -r[gap_key]})
    df = pd.DataFrame(rows).drop_duplicates(["date", "asset"]).set_index(["date", "asset"]).sort_index()
    df = df.groupby(level="date").filter(lambda g: len(g) >= 5)   # same minimum as selection_skill.py
    df["factor_quantile"] = df.groupby(level="date")["factor"].transform(
        lambda s: pd.qcut(s.rank(method="first"), min(quantiles, len(s)), labels=False) + 1)
    return df


def summarise(df: pd.DataFrame) -> dict:
    ic = perf.factor_information_coefficient(df, group_adjust=False, by_group=False)["120D"]
    t, p = stats.ttest_1samp(ic, 0.0)
    q, _ = perf.mean_return_by_quantile(df, by_date=False, demeaned=True)
    return {"dates": int(ic.size), "rows": int(len(df)), "icMean": float(ic.mean()), "icPositive": int((ic > 0).sum()),
            "icT": float(t), "icP": float(p), "icIR": float(ic.mean() / ic.std()) if ic.std() else None,
            "quintileDemeaned": {int(k): float(v) for k, v in q["120D"].items()}}


def main() -> None:
    picks = json.loads(SOURCE.read_text(encoding="utf-8"))["picks"]
    out = {"v1": summarise(factor_data(picks)), "v3": summarise(factor_data(picks, "gapV3"))}
    STATE.write_text(json.dumps(out, indent=1), encoding="utf-8")
    lines = ["# 选股能力：用 alphalens-reloaded 交叉核对", "",
             "用业界标准的开源因子分析工具 alphalens-reloaded，对同一批数据（2019–2025 原 28 个时点，AI 医疗候选池）重算："
             "因子是\"便宜程度\"（负的离限价距离），收益是之后 120 个交易日相对 XBI 的超额。只是核对，不是新的检验。", "",
             "| 限价 | 时点 | 公司-时点 | 平均 IC | IC 为正的时点 | t 检验 p | 最便宜 1/5 减平均 | 最贵 1/5 减平均 |",
             "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for k, x in out.items():
        q = x["quintileDemeaned"]
        lines.append(f"| {k} | {x['dates']} | {x['rows']} | {x['icMean']:+.3f} | {x['icPositive']}/{x['dates']} | {x['icP']:.3f} | "
                     f"{q[max(q)] * 100:+.1f}% | {q[min(q)] * 100:+.1f}% |")
    lines += ["", "说明：alphalens 的 p 值来自 t 检验；selection_skill.py 用按时点符号置换（预注册的方法），两者应接近。"
              "分位数收益是\"减去同一时点平均\"后的值，最便宜的 1/5 为正、最贵的 1/5 为负，说明越便宜越好。"]
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    sys.exit(main())
