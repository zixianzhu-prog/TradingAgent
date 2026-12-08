"""Monte Carlo around the drug rNPV: a range and a probability instead of one number (idea from the open-source
Asclepius rNPV engine). Each draw varies the three inputs nobody knows exactly:

  * peak sales: triangular between the bear, base and bull cases already in state/rnpv-valuations.json;
  * approval odds: uniform between BIO 2011-2020 (what the order range uses) and MIT Project ALPHA for the lead
    trial's therapeutic area (state/mit-pos-sensitivity.json); BIO only when the area is unknown;
  * discount rate: uniform 10%-14% around the 12% policy return.
Development cost, cash and shares follow rnpv_valuation exactly. Output per company: 10th/50th/90th percentile value
a share and the share of draws worth more than today's price. A reference only: order ranges do not change.
No model, no network.

    python3 scripts/rnpv_monte_carlo.py     -> state/rnpv-monte-carlo.json, outputs/rnpv-monte-carlo.md
"""
from __future__ import annotations

import json
import random
import sys
import zlib
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rnpv_valuation as rv  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "state/rnpv-monte-carlo.json"
REPORT = ROOT / "outputs/rnpv-monte-carlo.md"
DRAWS = 5000
SEED = 20261208


def quantile(values: list[float], q: float) -> float:
    s = sorted(values)
    return s[min(len(s) - 1, max(0, int(q * (len(s) - 1) + 0.5)))]


def simulate(c: dict, mit_odds: float | None, draws: int = DRAWS, seed: int = SEED) -> dict | None:
    phase, peaks = c.get("phase"), c.get("peakSalesM") or {}
    if not phase or not all(peaks.get(k) for k in ("bear", "base", "bull")) or not c.get("sharesM"):
        return None
    phase = int(phase)
    econ = c.get("economics") or {}
    margin, years = rv.economics_of({"economics": econ}, phase)     # royalty deals as in the main model
    bio = rv.approval_odds(phase)
    rng = random.Random(seed + zlib.crc32(c["ticker"].encode()) % 1000)   # stable across runs
    lo_peak, mode, hi_peak = sorted((peaks["bear"], peaks["base"], peaks["bull"]))
    values = []
    for _ in range(draws):
        rate = rng.uniform(0.10, 0.14)
        odds = rng.uniform(min(bio, mit_odds), max(bio, mit_odds)) if mit_odds else bio
        peak = rng.triangular(lo_peak, hi_peak, mode)
        k = rv.value_per_peak_dollar(phase, rate=rate, margin=margin, years=years) * odds / bio
        cost = rv.development_cost_pv(phase, c.get("burnPerYearM") or 0.0, rate=rate)
        values.append(max(0.0, c["cashM"] - cost + k * peak) / c["sharesM"])
    price = c.get("price")
    return {"p10": round(quantile(values, 0.10), 2), "p50": round(quantile(values, 0.50), 2), "p90": round(quantile(values, 0.90), 2),
            "probAbovePrice": round(sum(v > price for v in values) / len(values), 3) if price else None,
            "oddsRange": [round(min(bio, mit_odds or bio), 3), round(max(bio, mit_odds or bio), 3)]}


def build() -> list[dict]:
    data = json.loads((ROOT / "state/rnpv-valuations.json").read_text(encoding="utf-8"))
    companies = data["companies"] if isinstance(data["companies"], list) else list(data["companies"].values())
    try:
        mit = {r["ticker"]: r for r in json.loads((ROOT / "state/mit-pos-sensitivity.json").read_text(encoding="utf-8"))["rows"]}
    except (OSError, ValueError, KeyError):
        mit = {}
    out = []
    for c in companies:
        m = mit.get(c["ticker"], {})
        sim = simulate(c, m.get("mitOdds"))
        if sim:
            out.append({"ticker": c["ticker"], "phase": c["phase"], "area": m.get("area"), "price": c.get("price"),
                        "base": (c.get("valuePerShare") or {}).get("base"), "platform": bool(c.get("platform")), **sim})
    return sorted(out, key=lambda r: -(r["probAbovePrice"] or 0))


def render(rows: list[dict], generated: str) -> str:
    likely = [r for r in rows if (r["probAbovePrice"] or 0) >= 0.6]
    lines = ["# 药物开发公司估值的蒙特卡洛区间", "",
             f"生成：{generated}。每家公司模拟 {DRAWS} 次，同时变动三样不确定的输入：峰值销售（在悲观、基准、乐观三档之间按三角分布）、"
             "获批概率（在 BIO 平均值和 MIT 按治疗领域的数值之间均匀取值；领域未知时只用 BIO）、折现率（10%–14%）。研发成本、现金和股数与 rNPV 主模型一致。"
             "结果给出每股价值的 10%、50%、90% 分位数和\"价值高于现价\"的比例。只作参考，下单区间不变。", "",
             f"价值高于现价的比例在 60% 以上的有 {len(likely)} 家：{'、'.join(r['ticker'] for r in likely) or '无'}。"
             "峰值销售的三档大多是未经核实的分析师假设（rNPV 报告里标为 inputsVerified false），所以这个比例本身也有很大不确定性。", "",
             "| 公司 | 阶段 | 领域 | 现价 | 主模型基准 | 10% 分位 | 中位 | 90% 分位 | 价值高于现价 | 获批概率范围 | 平台型 |",
             "|---|---:|---|---:|---:|---:|---:|---:|---:|---|---|"]
    for r in rows:
        lines.append(f"| {r['ticker']} | {r['phase']} | {r['area'] or '—'} | ${r['price']:.2f} | ${(r['base'] or 0):.2f} | ${r['p10']:.2f} | ${r['p50']:.2f} | ${r['p90']:.2f} | "
                     f"{(r['probAbovePrice'] or 0):.0%} | {r['oddsRange'][0]:.0%}–{r['oddsRange'][1]:.0%} | {'是（下单用净现金法）' if r['platform'] else ''} |")
    lines += ["", "## 局限", "",
              "- 峰值销售三档多为假设，模拟只反映这三档之间的不确定，不反映三档本身可能都错。",
              "- 只算主药一个资产；平台型公司的管线价值被低估，所以它们的下单区间用净现金法。", ""]
    return "\n".join(lines)


def main() -> None:
    rows = build()
    generated = datetime.now(timezone.utc).isoformat(timespec="seconds")
    STATE.write_text(json.dumps({"generatedAt": generated, "draws": DRAWS, "rows": rows}, ensure_ascii=False, indent=1), encoding="utf-8")
    REPORT.write_text(render(rows, generated), encoding="utf-8")
    print(json.dumps({"companies": len(rows), "probAbove60": sum((r["probAbovePrice"] or 0) >= 0.6 for r in rows)}))


if __name__ == "__main__":
    main()
