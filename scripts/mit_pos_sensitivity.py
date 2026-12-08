"""Sensitivity of the drug rNPV to the approval odds: BIO 2011-2020 (all indications, what rnpv_valuation uses) vs
MIT Project ALPHA by therapeutic area (Wong, Siah & Lo, "Estimation of clinical trial success rates and related
parameters", Biostatistics 2019;20(2):273-286, Table 2, industry, path-by-path; data 2000-2015).

The lead trial's title (state/rnpv-valuations.json) is mapped to an MIT therapeutic group by keywords; the MIT odds
from the current phase replace BIO's, and the risked asset value moves in proportion (rNPV is linear in the odds;
cash per share does not move). A reference only: the order range keeps using BIO until a person chooses otherwise.
No model, no network.

    python3 scripts/mit_pos_sensitivity.py    -> outputs/mit-pos-sensitivity.md, state/mit-pos-sensitivity.json
"""
from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "state/mit-pos-sensitivity.json"
REPORT = ROOT / "outputs/mit-pos-sensitivity.md"
SOURCE = ("Wong, Siah & Lo (2019), Biostatistics 20(2):273-286, Table 2 (industry, path-by-path, 2000-2015); "
          "https://pmc.ncbi.nlm.nih.gov/articles/PMC6409418/")
# Probability of approval from the start of phase 1, 2, 3 (Table 2: Overall POS, POS2,APP, POS3,APP), in %.
MIT = {
    "肿瘤": (3.4, 6.7, 35.5), "代谢/内分泌": (19.6, 24.1, 51.6), "心血管": (25.5, 32.3, 62.2), "中枢神经": (15.0, 19.5, 51.1),
    "自身免疫/炎症": (15.1, 21.2, 63.7), "泌尿生殖": (21.6, 29.7, 66.5), "感染": (25.2, 35.1, 75.3), "眼科": (32.6, 33.6, 74.9),
    "疫苗": (33.4, 42.1, 85.4),
}
AREAS = (   # first match wins: a "bladder cancer" trial is oncology, not genitourinary
    ("疫苗", r"vaccin"),
    ("肿瘤", r"cancer|tumou?r|carcinoma|lymphoma|leuka?emia|myeloma|sarcoma|glioma|glioblastoma|melanoma|neoplas|oncolog|metasta|malignan|mesothelioma|myelodysplastic|\bgbm\b|mcrpc|nsclc|polycythemia|myeloprolif"),
    ("眼科", r"retin|macular|\beye\b|ocular|glaucoma|uveitis|optic|cornea|stargardt|choroid|geographic atrophy|kerat|presbyopia"),
    ("感染", r"infect|viral|virus|\bhiv\b|hepatitis|covid|sars|bacteri|fungal|influenza|\brsv\b|antibiotic"),
    ("中枢神经", r"alzheimer|parkinson|depress|schizophren|epilep|seizure|amyotrophic|\bals\b|migraine|neuropath|neurodegener|huntington|autism|\bpain\b|stroke|multiple sclerosis|dementia|anxiety|insomnia"),
    ("心血管", r"heart|cardiac|cardio|hypertension|atrial|vascular|thrombo|coronary|lipoprotein|cholesterol"),
    ("自身免疫/炎症", r"lupus|arthritis|psoria|crohn|colitis|atopic|dermatitis|inflamm|autoimmun|sj[oö]gren|asthma|fibrosis|celiac|hidradenitis|alopecia"),
    ("代谢/内分泌", r"diabet|obes|nash|mash|steatohepatitis|metabolic|thyroid|lipodystrophy|hypoglyc|growth hormone|cushing|prader|menopaus"),
    ("泌尿生殖", r"kidney|renal|\bckd\b|urinar|bladder|prostat|dialysis|nephro|overactive|alport"),
)


def area_of(title: str) -> str | None:
    for area, pattern in AREAS:
        if re.search(pattern, title or "", re.I):
            return area
    return None


def mit_odds(area: str, phase: int) -> float | None:
    if area not in MIT or phase not in (1, 2, 3):
        return None
    return MIT[area][phase - 1] / 100


def rows() -> list[dict]:
    data = json.loads((ROOT / "state/rnpv-valuations.json").read_text(encoding="utf-8"))
    companies = data["companies"] if isinstance(data["companies"], list) else list(data["companies"].values())
    out = []
    for c in companies:
        phase, bio = c.get("phase"), c.get("approvalOdds")
        title = (c.get("leadTrial") or {}).get("title") or c.get("asset") or ""
        area = area_of(title)
        mit = mit_odds(area, phase) if area and phase else None
        row = {"ticker": c["ticker"], "phase": phase, "area": area, "trial": title[:120], "bioOdds": bio, "mitOdds": mit}
        base = (c.get("valuePerShare") or {}).get("base")
        peak = (c.get("peakSalesM") or {}).get("base")
        vppd, shares = c.get("valuePerPeakDollar"), c.get("sharesM")
        if mit and bio and base is not None and peak and vppd and shares:
            ratio = mit / bio
            # Only the risked sales value scales with the odds; development cost, cash and debt stay as they are.
            row.update(ratio=round(ratio, 2), baseValue=base, mitBaseValue=round(max(0.0, base + peak * vppd * (ratio - 1) / shares), 2), price=c.get("price"))
        out.append(row)
    return out


def render(rs: list[dict], generated: str) -> str:
    mapped = [r for r in rs if r.get("ratio") is not None]
    down = [r for r in mapped if r["ratio"] < 0.8]
    up = [r for r in mapped if r["ratio"] > 1.25]
    lines = ["# 临床成功率敏感性：BIO（现用） vs MIT Project ALPHA（按治疗领域）", "",
             f"生成：{generated}。现在 rNPV 用 BIO 2011–2020 全部适应症的平均成功率，所有领域一样；MIT 的数据按治疗领域区分（肿瘤最低、疫苗和眼科最高）。"
             f"按主要试验的标题把 {len(rs)} 家药物开发公司归到 MIT 的领域（能归类的 {len(mapped)} 家），用 MIT 的获批概率替换后，"
             "获批后销售的风险调整价值按比例变化（研发成本、现金和负债不变）。只作参考，下单区间仍按 BIO 计算。", "",
             f"来源：{SOURCE}。", "",
             f"结论：换成 MIT 口径后，{len(down)} 家的估值明显下降（多为肿瘤药），{len(up)} 家明显上升。", "",
             "| 公司 | 阶段 | MIT 领域 | 获批概率 BIO → MIT | 基准每股价值 BIO → MIT | 现价 | 主要试验 |", "|---|---:|---|---|---|---:|---|"]
    for r in sorted(rs, key=lambda r: (r.get("ratio") is None, r.get("ratio") or 9)):
        odds = f"{r['bioOdds']:.0%} → {r['mitOdds']:.0%}" if r.get("mitOdds") is not None and r.get("bioOdds") is not None else "—"
        value = f"${r['baseValue']:.2f} → ${r['mitBaseValue']:.2f}" if r.get("mitBaseValue") is not None else "—"
        price = f"${r['price']:.2f}" if r.get("price") is not None else "—"
        lines.append(f"| {r['ticker']} | {r['phase'] or '—'} | {r['area'] or '未能归类'} | {odds} | {value} | {price} | {r['trial'][:80]} |")
    lines += ["", "## 局限", "",
              "- 领域只按试验标题关键词归类，可能归错；归不了的不计算。",
              "- MIT 数据期间是 2000–2015 年，BIO 是 2011–2020 年；两者统计口径不同（MIT 按研发路径追踪，BIO 按阶段转化相乘），不能直接说谁更准。",
              "- MIT 论文的网络版本里\"全部领域 2 期→3 期\"有两个不同数字（48.6% 和 58.3%）；这里只用按领域的数字，两个版本一致。", ""]
    return "\n".join(lines)


def main() -> None:
    rs = rows()
    generated = datetime.now(timezone.utc).isoformat(timespec="seconds")
    STATE.write_text(json.dumps({"generatedAt": generated, "source": SOURCE, "rows": rs}, ensure_ascii=False, indent=1), encoding="utf-8")
    REPORT.write_text(render(rs, generated), encoding="utf-8")
    mapped = [r for r in rs if r.get("ratio") is not None]
    print(json.dumps({"companies": len(rs), "mapped": len(mapped), "down": sum(r["ratio"] < 0.8 for r in mapped), "up": sum(r["ratio"] > 1.25 for r in mapped)}))


if __name__ == "__main__":
    main()
