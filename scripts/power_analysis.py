"""How many picks the agent-vs-funds test needs before a real gap could show as significant.

Pre-registered 2026-12-24 (before running): take the historical 120-trading-day excess returns vs XBI
as the "true" distributions, in two scenarios:
  * all 28 dates: agent within the v1 limit (71 picks, median -3.2%) vs same-window fund new positions;
  * clean 2024-2025 dates: agent within the v3 limit (live tickets now use v3) vs same-window funds.
For each sample size n, draw n agent picks and 500 fund positions with replacement, run the same one-sided
median permutation test the backtest ledger uses, and count how often p < 0.10 and p < 0.05 (power).
Picks are drawn independently, so clustering by company (the same company on consecutive dates) makes
the real requirement larger than shown. The live accrual rate (new company-quarters with a buy or starter
ticket) comes from the daily frozen snapshots. Description only: it changes no rule.
"""
from __future__ import annotations

import json
import sys
from datetime import date, datetime, timezone
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
GATE = ROOT / "state/gate-price-backtest.json"
SNAPS = ROOT / "state/daily-snapshots"
OUT_JSON = ROOT / "state/power-analysis.json"
OUT_MD = ROOT / "outputs/power-analysis.md"
SIZES = (30, 60, 100, 150, 200, 300, 400, 600)
SIMS, PERMS, FUNDS_N, TARGET = 200, 300, 500, 0.8


def perm_p(a: np.ndarray, f: np.ndarray, rng: np.random.Generator, perms: int = PERMS) -> float:
    obs = np.median(a) - np.median(f)
    pool, n = np.concatenate([a, f]), len(a)
    hits = 0
    for _ in range(perms):
        rng.shuffle(pool)
        hits += (np.median(pool[:n]) - np.median(pool[n:])) >= obs
    return (hits + 1) / (perms + 1)


def power(agent: list[float], funds: list[float], seed: int = 1, sizes=SIZES, sims: int = SIMS) -> list[dict]:
    rng = np.random.default_rng(seed)
    A, F = np.array(agent), np.array(funds)
    rows = []
    for n in sizes:
        ps = np.array([perm_p(rng.choice(A, n), rng.choice(F, FUNDS_N), rng) for _ in range(sims)])
        rows.append({"n": n, "p10": round(float((ps < 0.10).mean()), 3), "p05": round(float((ps < 0.05).mean()), 3)})
    return rows


def needed(rows: list[dict], key: str) -> int | None:
    return next((r["n"] for r in rows if r[key] >= TARGET), None)


def accrual(snap_dir: Path = SNAPS) -> dict:
    """New company-quarters with a buy/starter ticket in the frozen snapshots, per quarter of calendar time."""
    seen, days = set(), []
    for path in sorted(snap_dir.glob("*.json")):
        try:
            snap = json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            continue
        d = snap.get("date") or path.stem
        days.append(d)
        q = f"{d[:4]}Q{(int(d[5:7]) - 1) // 3 + 1}"
        for t, x in (snap.get("tickets") or {}).items():
            if x.get("action") in ("buy", "starter"):
                seen.add((t, q))
    if not days:
        return {"picks": 0, "perQuarter": None}
    span = max((date.fromisoformat(days[-1]) - date.fromisoformat(days[0])).days, 1)
    quarters = {q for _, q in seen}
    per_q = len(seen) / max(len(quarters), 1)
    return {"picks": len(seen), "since": days[0], "days": span, "perQuarter": round(per_q, 1)}


def main() -> None:
    g = json.loads(GATE.read_text(encoding="utf-8"))
    scenarios = {
        "all28": {"label": "全部 28 个时点（v1 限价）", "agent": g["tests"]["primary"]["agent"], "funds": g["tests"]["primary"]["funds"]},
        "clean6v3": {"label": "2024–2025 干净检验（v3 限价，真实单子现在用的）",
                     "agent": g["clean6"]["v3"]["values"]["in"], "funds": g["clean6"]["v3"]["values"]["funds"]},
    }
    out = {"generatedAt": datetime.now(timezone.utc).isoformat(), "method": __doc__.split("\n\n")[1].strip(),
           "target": TARGET, "accrual": accrual(), "scenarios": {}}
    for key, s in scenarios.items():
        rows = power(s["agent"], s["funds"])
        out["scenarios"][key] = {"label": s["label"], "agentN": len(s["agent"]),
                                 "agentMedian": round(float(np.median(s["agent"])), 4),
                                 "fundsMedian": round(float(np.median(s["funds"])), 4),
                                 "rows": rows, "needed10": needed(rows, "p10"), "needed05": needed(rows, "p05")}
        print(key, rows, file=sys.stderr)
    OUT_JSON.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    OUT_MD.write_text(render(out), encoding="utf-8")


def pct(x: float) -> str:
    return f"{x * 100:+.1f}%"


def render(o: dict) -> str:
    a = o["accrual"]
    lines = ["# 统计功效：Agent 和基金的差距要多少样本才能显著", "",
             f"生成时间：{o['generatedAt'][:10]}。事先写下的方法：把历史上 120 个交易日相对 XBI 的超额当作真实分布，"
             f"每个样本量模拟 {SIMS} 次，用回测总账同样的单边中位数置换检验，统计 p<0.10 和 p<0.05 的比例（功效）；目标功效 {TARGET:.0%}。"
             "同一公司在相邻时点重复出现，实际需要的样本比这里更多。只作描述，不改规则。", ""]
    for s in o["scenarios"].values():
        lines += [f"## {s['label']}", "",
                  f"历史：Agent {s['agentN']} 次，中位数 {pct(s['agentMedian'])}；同期基金 {pct(s['fundsMedian'])}。", "",
                  "| Agent 样本数 | 功效（p<0.10） | 功效（p<0.05） |", "| ---: | ---: | ---: |"]
        lines += [f"| {r['n']} | {r['p10']:.0%} | {r['p05']:.0%} |" for r in s["rows"]]
        n10, n05 = s["needed10"], s["needed05"]
        lines += ["", f"- 达到 {TARGET:.0%} 功效需要：p<0.10 约 {n10 or f'超过 {SIZES[-1]}'} 次，p<0.05 约 {n05 or f'超过 {SIZES[-1]}'} 次。", ""]
    if a.get("perQuarter"):
        lines += ["## 真实记录的积累速度", "",
                  f"每日冻结快照从 {a['since']} 起，出现过买入或试探仓的公司-季度共 {a['picks']} 个，约每季度 {a['perQuarter']} 个。"
                  "按这个速度，真实记录要很多年才能单靠显著性下结论；所以真实记录主要看方向是否和历史一致、是否持续好于同期基金，而不是等一个 p 值。", ""]
    return "\n".join(lines)


if __name__ == "__main__":
    main()
