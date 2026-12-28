"""Backtest ledger: every hypothesis we have tested, in one table, with a multiple-testing correction.

Testing many ideas makes some look significant by luck. Borrowed from open-source backtest-overfitting tools
(deflated Sharpe ratio, Benjamini-Hochberg): each comparison gets a two-sided p-value, and the whole family is
corrected with Benjamini-Hochberg at a 10% false discovery rate. A rule should rest only on results that survive.

  - Row-level studies: permutation test on the difference in medians (group vs its own control), 4000 shuffles,
    fixed seed. Sources: state/guidance-backtest, state/guidance-cut-backtest, state/first-patient-backtest,
    state/crl-drift-study.json, state/gate-backtest-results.json.
  - Studies that saved only summaries (insider buys, fund stakes): their z statistic for the share beating XBI
    against the any-month control, converted to a two-sided normal p-value.
No model, no network.

    python3 scripts/backtest_ledger.py      -> state/backtest-ledger.json, outputs/backtest-ledger.md
"""
from __future__ import annotations

import json
import math
import random
import statistics
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "state/backtest-ledger.json"
REPORT = ROOT / "outputs/backtest-ledger.md"
Q = 0.10
SHUFFLES = 4000


def load(name: str, default):
    try:
        return json.loads((ROOT / name).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def permutation_p(a: list[float], b: list[float], shuffles: int = SHUFFLES, seed: int = 11) -> float | None:
    """Two-sided p-value for the difference in medians, by shuffling group labels."""
    if len(a) < 10 or len(b) < 10:
        return None
    observed = abs(statistics.median(a) - statistics.median(b))
    pooled = a + b
    rng = random.Random(seed)
    hits = 0
    for _ in range(shuffles):
        rng.shuffle(pooled)
        if abs(statistics.median(pooled[:len(a)]) - statistics.median(pooled[len(a):])) >= observed - 1e-12:
            hits += 1
    return (hits + 1) / (shuffles + 1)


def z_p(z: float | None) -> float | None:
    return None if z is None else math.erfc(abs(z) / math.sqrt(2))


def bh(pvalues: list[float | None], q: float = Q) -> list[tuple[float | None, bool]]:
    """Benjamini-Hochberg: adjusted p-values (monotone) and whether each survives at false discovery rate q."""
    idx = [i for i, p in enumerate(pvalues) if p is not None]
    m = len(idx)
    order = sorted(idx, key=lambda i: pvalues[i])
    adjusted = [None] * len(pvalues)
    running = 1.0
    for rank in range(m, 0, -1):
        i = order[rank - 1]
        running = min(running, pvalues[i] * m / rank)
        adjusted[i] = running
    return [(adjusted[i], adjusted[i] is not None and adjusted[i] <= q) for i in range(len(pvalues))]


def row_test(name, use, a, b, label_a, label_b, horizon):
    return {"name": name, "use": use, "horizon": horizon, "kind": "置换检验（中位数差）",
            "n": len(a), "nControl": len(b), "effect": (statistics.median(a) - statistics.median(b)) if a and b else None,
            "detail": f"{label_a} 中位 {statistics.median(a):+.1%}（{len(a)}） vs {label_b} {statistics.median(b):+.1%}（{len(b)}）" if a and b else "数据不足",
            "p": permutation_p(a, b)}


def tests() -> list[dict]:
    out = []
    g = [r for r in load("state/guidance-backtest/results.json", {}).get("rows", []) if "252" in r]
    if g:
        drop = [r["252"] for r in g if r["move20"] <= -0.15]
        up = [r["252"] for r in g if r["move20"] >= 0.15]
        out.append(row_test("上调指引后 20 日大跌 15% 以上", "不抄底（只给试探仓）", drop, [r["252"] for r in g if r["move20"] > -0.15],
                            "大跌组", "其余上调", "12 个月"))
        out.append(row_test("上调指引后 20 日大涨 15% 以上", "追涨提醒", up, [r["252"] for r in g if r["move20"] < 0.15],
                            "大涨组", "其余上调", "12 个月"))
    cut = load("state/guidance-cut-backtest/results.json", {})
    if cut.get("baseRows"):
        out.append(row_test("指引下调（第二天卖出之后）", "认错复核", [r["252"] for r in cut["rows"] if "252" in r],
                            [r["252"] for r in cut["baseRows"] if "252" in r], "下调", "上调对照", "12 个月"))
    fp = load("state/first-patient-backtest/results.json", {})
    if fp.get("baseRows"):
        out.append(row_test("宣布首位患者给药", "只作阶段标记", [r["252"] for r in fp["rows"] if r.get("252") is not None],
                            [r["252"] for r in fp["baseRows"] if r.get("252") is not None], "事件", "同公司随机日期", "12 个月"))
    dep = load("state/departure-backtest/results.json", {}).get("rows", [])
    hold = [r for r in dep if r.get("filed", "") >= "2024-01-01"]     # weights were set on 2021-2023 only
    for h, label in (("63", "3 个月"), ("126", "6 个月")):
        high = [r[h] for r in hold if r.get("verdict") == "需重点复核" and h in r]
        low = [r[h] for r in hold if r.get("verdict") == "像有序交接" and h in r]
        if high and low:
            out.append(row_test(f"高管离任打分：高风险 vs 低风险（检验期 2024–25，{label}）", "离任背景核查的复核优先级", high, low,
                                "高风险", "低风险", label))
    high = [r["252"] for r in dep if r.get("verdict") == "需重点复核" and "252" in r]
    low = [r["252"] for r in dep if r.get("verdict") == "像有序交接" and "252" in r]
    if high and low:
        out.append(row_test("高管离任打分：高风险 vs 低风险（全样本，含训练期，12 个月）", "离任背景核查的复核优先级", high, low,
                            "高风险", "低风险", "12 个月"))
    crl = load("state/crl-drift-study.json", {}).get("eventRows", [])
    if crl:
        heavy = [r["12m"] for r in crl if r.get("severity") == "heavy" and r.get("12m") is not None]
        light = [r["12m"] for r in crl if r.get("severity") == "light" and r.get("12m") is not None]
        out.append(row_test("FDA 拒批信要求新试验（heavy）vs 较轻（light）", "近 12 个月有 heavy 拒批信先等待", heavy, light, "heavy", "light", "12 个月"))
    gate = load("state/gate-backtest-results.json", {}).get("horizons", {})
    for years, groups in gate.items():
        # One value per company (its median over the dates it was in the group): rows from the same company are not
        # independent, and a row-level test would overstate the evidence.
        def company_medians(rows):
            m = {}
            for r in rows:
                if r.get("excess") is not None:
                    m.setdefault(r["ticker"], []).append(r["excess"])
            return [statistics.median(v) for v in m.values()]
        rr = company_medians(groups.get("research-ready", {}).get("rows", []))
        wt = company_medians(groups.get("watch", {}).get("rows", []))
        if rr and wt:
            out.append(row_test(f"Serenity 门槛：research-ready vs watch（{years} 年，每家公司一个值）", "门槛只作研究排序", rr, wt, "research-ready", "watch", f"{years} 年"))
    # 13F stronger signals, pre-registered 2026-12-15 before the results: each against the other new positions.
    cohorts = load("state/fund-13f-history.json", {}).get("cohorts", {})
    for key, label in (("heavy", "13F 重仓新建（占组合至少 3%）vs 其余新建仓"), ("top5", "13F 五家顶级基金新建仓 vs 其他基金"),
                       ("consensus", "13F 多家基金同季新建仓 vs 其余新建仓")):
        g = cohorts.get(key) or {}
        if g.get("values120") and g.get("restValues120"):
            out.append(row_test(label, "基金对标的强信号（只作印证）", g["values120"], g["restValues120"], "信号组", "其余", "120 个交易日"))
    # Agent vs specialist funds, pre-registered 2026-12-16: research-ready picks vs fund new positions public within 91 days.
    avf = load("state/agent-vs-funds.json", {}).get("test", {})
    if avf.get("agent") and avf.get("funds"):
        out.append(row_test("Agent research-ready vs 同期专业基金新建仓", "Agent 和基金同场比较（只作描述）", avf["agent"], avf["funds"],
                            "Agent", "基金", "120 个交易日"))
    # Overlap, pre-registered 2026-12-17: research-ready picks a specialist fund also opened within a year vs the rest.
    ovt = load("state/agent-vs-funds.json", {}).get("overlapTest") or {}
    if ovt.get("both") and ovt.get("agentOnly"):
        out.append(row_test("重合：两边都选 vs 只有 Agent 选（research-ready）", "基金重合只作印证", ovt["both"], ovt["agentOnly"],
                            "两边都选", "只有 Agent", "120 个交易日"))
    # Gate + price range, pre-registered 2026-12-16: in range vs same-window fund entries, and in range vs above range.
    gp = load("state/gate-price-backtest.json", {}).get("tests", {})
    if (gp.get("primary") or {}).get("agent") and gp["primary"].get("funds"):
        out.append(row_test("门槛 + 价格区间：research-ready 在区间内 vs 同期基金新建仓", "Agent 和基金同场比较（只作描述）",
                            gp["primary"]["agent"], gp["primary"]["funds"], "在区间内", "基金", "120 个交易日"))
    if (gp.get("increment") or {}).get("gated") and gp["increment"].get("others"):
        out.append(row_test("门槛的增量：research-ready 在区间内 vs 其他在区间内的公司", "门槛只作研究排序",
                            gp["increment"]["gated"], gp["increment"]["others"], "research-ready", "其他", "120 个交易日"))
    if (gp.get("secondary") or {}).get("inRange") and gp["secondary"].get("aboveRange"):
        out.append(row_test("门槛 + 价格区间：research-ready 在区间内 vs 高于限价", "买入以价格区间为准",
                            gp["secondary"]["inRange"], gp["secondary"]["aboveRange"], "在区间内", "高于限价", "120 个交易日"))
    # Extensions pre-registered 2026-12-25 (scripts/gate_backtest_extra.py, written once the grading is done): the early
    # dates (2016-2018) and the wider candidate lists, research-ready within the v1 limit.
    gx = load("state/gate-backtest-extra.json", {})
    for key, label in (("early", "早期时点 2016–2018"), ("wide", "放宽候选名单（新增公司）")):
        v1 = ((gx.get(key) or {}).get("v1") or {}).get("values") or {}
        if v1.get("in") and v1.get("funds"):
            out.append(row_test(f"{label}：research-ready 在限价以内 vs 同期基金新建仓", "Agent 和基金同场比较（只作描述）",
                                v1["in"], v1["funds"], "在区间内", "基金", "120 个交易日"))
        if v1.get("in") and v1.get("above"):
            out.append(row_test(f"{label}：research-ready 在限价以内 vs 高于限价", "买入以价格区间为准",
                                v1["in"], v1["above"], "在区间内", "高于限价", "120 个交易日"))
    # Selection skill, pre-registered 2026-12-27 (scripts/selection_skill.py): per-date spread over the same date's
    # AI-medicine candidates, and the per-date rank correlation of cheapness with the 120-day outcome.
    sk = (load("state/selection-skill.json", {}).get("main") or {})
    for key, name, unit in (("spread", "选股能力：Agent 买入组 − 同时点 AI 医疗候选池（按时点）", "pct"),
                            ("ic", "选股能力：IC（便宜程度 vs 之后 120 日超额，按时点）", "ic")):
        t = sk.get(key) or {}
        if t.get("p") is not None:
            mean = f"{t['mean']:+.1%}" if unit == "pct" else f"{t['mean']:+.3f}"
            out.append({"name": name, "use": "选股能力的证据", "horizon": "120 个交易日", "kind": "按时点符号置换（均值）",
                        "n": t["n"], "nControl": t["n"], "effect": t["mean"],
                        "detail": f"平均 {mean}，{t['positive']}/{t['n']} 个时点为正", "p": t["p"]})
    # Buy-layer filters, pre-registered 2026-12-18: in range and no distress / falling / departure flag vs same-window funds.
    pf = load("state/price-filter-backtest.json", {}).get("tests", {})
    for key, name in (("primary", "买入层过滤：在区间内且无濒危/下跌/离任标记 vs 同期基金（全部时点）"),
                      ("clean", "买入层过滤：同上，六个未打分时点（干净检验）")):
        if (pf.get(key) or {}).get("kept") and pf[key].get("funds"):
            out.append(row_test(name, "未采用：预注册过滤没有改善", pf[key]["kept"], pf[key]["funds"], "过滤后", "基金", "120 个交易日"))
    # Sell discipline, pre-registered 2026-12-20: H3 (sell above the limit 5 days, or on a distress filing) vs buy-and-hold.
    er = load("state/exit-rule-backtest.json", {}).get("test", {})
    for key, label in (("old", "22 个旧时点"), ("clean", "2024–2025 六个时点")):
        t = er.get(key) or {}
        if t.get("p") is not None and (key == "old" or t.get("n", 0) >= 10):
            out.append({"name": f"卖出纪律：H3 vs 买入持有（{label}，同一次选股配对）", "use": "卖出规则", "horizon": "120 个交易日",
                        "kind": "配对符号置换（均值）", "n": t["n"], "nControl": t["n"], "effect": (t["H3"] or 0) - (t["hold"] or 0),
                        "detail": f"H3 中位 {t['H3']:+.1%} vs 买入持有 {t['hold']:+.1%}（{t['n']} 次）", "p": t["p"]})
    for study, label, use in (("state/insider-buy-study.json", "内部人买入", "只当背景"), ("state/fund-stake-study.json", "基金首次过 5%", "只当背景")):
        groups = load(study, {}).get("groups", {})
        control = (groups.get("control: any month") or {}).get("12m", {})
        for name, g12 in ((k, v.get("12m", {})) for k, v in groups.items() if not k.startswith("control")):
            if g12.get("zBeat") is None:
                continue
            out.append({"name": f"{label}：{name}", "use": use, "horizon": "12 个月", "kind": "z 检验（跑赢比例 vs 任意月份）",
                        "n": g12.get("n"), "nControl": control.get("n"), "effect": (g12.get("beatXbi") or 0) - (control.get("beatXbi") or 0),
                        "detail": f"跑赢 XBI {g12.get('beatXbi', 0):.0%} vs 任意月份 {control.get('beatXbi', 0):.0%}，z = {g12['zBeat']:+.2f}",
                        "p": z_p(g12["zBeat"])})
    return out


def render(rows: list[dict], generated: str) -> str:
    kept = [r for r in rows if r.get("survives")]
    nominal = [r for r in rows if r.get("p") is not None and r["p"] < 0.05]
    lines = ["# 回测总账：测过的每个假设，统一校正", "",
             f"生成：{generated}。一共 {len(rows)} 个假设；不校正时 p < 0.05 的有 {len(nominal)} 个；"
             f"按 Benjamini-Hochberg 方法把错误发现率控制在 {Q:.0%} 以后，站得住的有 {len(kept)} 个。", "",
             "为什么要校正：同时测很多个想法，总会有几个碰巧看起来\"显著\"。参考开源回测过拟合工具（deflated Sharpe ratio、BH 校正）的做法，"
             "所有结论放在一起校正，规则只依据校正后站得住的结果。有逐条数据的用置换检验（中位数差，4000 次，固定种子），"
             "只保存了汇总的用跑赢比例的 z 值换算。", "",
             "| 假设 | 期限 | 比较 | p 值 | 校正后 | 结论 | 规则里的用法 |", "|---|---|---|---:|---:|---|---|"]
    for r in sorted(rows, key=lambda r: (r.get("p") is None, r.get("p") or 1)):
        p = "—" if r.get("p") is None else f"{r['p']:.3f}"
        adj = "—" if r.get("adjusted") is None else f"{r['adjusted']:.3f}"
        verdict = "站得住" if r.get("survives") else ("名义显著，校正后不算" if r.get("p") is not None and r["p"] < 0.05 else "不显著" if r.get("p") is not None else "样本不足")
        lines.append(f"| {r['name']} | {r['horizon']} | {r['detail']} | {p} | {adj} | {verdict} | {r['use']} |")
    lines += ["", "## 怎么读", "",
              "- \"站得住\"：校正后仍显著，可以作为规则依据。",
              "- \"名义显著，校正后不算\"：单看像有效，但放在这么多次测试里，很可能是运气，不作为规则依据。",
              "- \"不显著\"：和对照没有可靠差别。很多规则本来就是\"不要因为这个事件买入\"，不显著正好支持这种规则。",
              "- 局限：各项回测样本有重叠（同一批医疗公司），不是完全独立；已退市公司缺股价，结果偏向幸存公司。", ""]
    return "\n".join(lines)


def main() -> None:
    rows = tests()
    for r, (adj, ok) in zip(rows, bh([r.get("p") for r in rows])):
        r["adjusted"], r["survives"] = adj, ok
    generated = datetime.now(timezone.utc).isoformat(timespec="seconds")
    STATE.write_text(json.dumps({"generatedAt": generated, "q": Q, "tests": rows}, ensure_ascii=False, indent=1), encoding="utf-8")
    REPORT.write_text(render(rows, generated), encoding="utf-8")
    print(json.dumps({"tests": len(rows), "nominal": sum(1 for r in rows if r.get("p") is not None and r["p"] < 0.05),
                      "survive": sum(1 for r in rows if r.get("survives"))}))


if __name__ == "__main__":
    main()
