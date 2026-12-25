"""Test-retest reliability of the historical gate grading (pre-registered 2026-12-25).

A fixed-seed sample of 60 graded company-dates from 2019-2025, stratified by the stored decision, is graded again
from scratch with the same rules and model (AI check included). The regrade is written to
state/gate-backtest/reliability.json and never overwrites the stored grades. Reported: decision agreement and Cohen's
kappa, per-gate status agreement, and how many research-ready picks went in or out. Description only.

    SEC_USER_AGENT="Name email" EXTRACT_BACKEND=claude python3 -I scripts/gate_reliability.py
"""
from __future__ import annotations

import argparse
import json
import random
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I drops PYTHONPATH

import claude_cli  # noqa: E402
import gate_backtest as gb  # noqa: E402
import gate_backtest_grade as gbg  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = gb.DIR / "reliability.json"
MD = ROOT / "outputs/gate-reliability.md"
N, SEED = 60, 20261225
GATES = ("customer_dependency", "supply_chain_map", "earnings_validation", "chokepoint_evidence", "multi_node_control", "counter_thesis")
DECIDED = ("research-ready", "watch", "reject", "not-ai-medicine")


def stratum(d: str) -> str:
    return d if d in ("research-ready", "watch") else "other"


def sample(snaps: list[dict], n: int = N, seed: int = SEED) -> list[tuple[str, dict]]:
    pool = [(s["as_of"], c) for s in snaps for c in s["companies"] if (c.get("gates") or {}).get("decision") in DECIDED]
    by = {}
    for as_of, c in sorted(pool, key=lambda x: (x[0], x[1]["ticker"])):
        by.setdefault(stratum(c["gates"]["decision"]), []).append((as_of, c))
    rng = random.Random(seed)
    out = []
    for k in sorted(by):
        take = round(n * len(by[k]) / len(pool))
        out += rng.sample(by[k], min(take, len(by[k])))
    return out


def kappa(pairs: list[tuple[str, str]]) -> float | None:
    if not pairs:
        return None
    n = len(pairs)
    po = sum(a == b for a, b in pairs) / n
    ca, cb = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / n / n
    return round((po - pe) / (1 - pe), 3) if pe < 1 else None


def compare(rows: list[dict]) -> dict:
    done = [r for r in rows if r.get("second", {}).get("decision") in DECIDED]
    pairs = [(r["first"]["decision"], r["second"]["decision"]) for r in done]
    gates = {}
    for g in GATES:
        gp = [((r["first"].get("gates") or {}).get(g, {}).get("status"), (r["second"].get("gates") or {}).get(g, {}).get("status"))
              for r in done if (r["first"].get("gates") or {}).get(g) and (r["second"].get("gates") or {}).get(g)]
        gates[g] = {"n": len(gp), "agree": round(sum(a == b for a, b in gp) / len(gp), 3) if gp else None, "kappa": kappa(gp)}
    return {"n": len(done), "agree": round(sum(a == b for a, b in pairs) / len(pairs), 3) if pairs else None,
            "kappa": kappa(pairs), "matrix": Counter(f"{a} -> {b}" for a, b in pairs),
            "readyOut": sum(a == "research-ready" and b != "research-ready" for a, b in pairs),
            "readyIn": sum(a != "research-ready" and b == "research-ready" for a, b in pairs),
            "readyFirst": sum(a == "research-ready" for a, _ in pairs), "gates": gates}


def render(o: dict) -> str:
    c = o["compare"]
    pc = lambda x: "—" if x is None else f"{x:.0%}"
    lines = ["# 打分一致性检验（重测信度）", "",
             f"生成时间：{o['generatedAt'][:10]}。事先写下的方法：从 2019–2025 已打分的公司-时点里固定种子随机抽 {N} 个（按结论分层），"
             "用同一规则、同一模型从头重打一次（含 AI 检查），不覆盖原结果。模型只摘原文，代码判分；这里看的是摘录随机性对结论的影响。", "",
             f"- 完成 {c['n']} 个。结论一致率 **{pc(c['agree'])}**，Cohen's kappa {c['kappa']}。",
             f"- 原来 research-ready 的 {c['readyFirst']} 个里，重打后 {c['readyOut']} 个不再是 research-ready；原来不是的有 {c['readyIn']} 个变成 research-ready。", "",
             "| 原结论 → 重打结论 | 次数 |", "| --- | ---: |"]
    lines += [f"| {k} | {v} |" for k, v in sorted(c["matrix"].items(), key=lambda kv: -kv[1])]
    lines += ["", "| 门槛 | 样本 | 状态一致率 | kappa |", "| --- | ---: | ---: | ---: |"]
    lines += [f"| {g} | {v['n']} | {pc(v['agree'])} | {v['kappa']} |" for g, v in c["gates"].items()]
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--model", default="sonnet")
    parser.add_argument("--parallel", type=int, default=2)
    args = parser.parse_args()
    snaps = [gb.load_snapshot(d) for d in gb.DATES if gb.snapshot_path(d).exists()]
    stored = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {"rows": []}
    have = {(r["asOf"], r["ticker"]): r for r in stored.get("rows", []) if r.get("second", {}).get("decision") in DECIDED}
    todo = [(a, c) for a, c in sample(snaps) if (a, c["ticker"]) not in have]
    print(f"{len(have)} done, {len(todo)} to regrade")

    def one(item):
        as_of, c = item
        fresh = {k: v for k, v in c.items() if k != "gates"}
        try:
            return as_of, c, gbg.grade(fresh, args.model)
        except claude_cli.ClaudeCLIError as exc:
            print(f"  {c['ticker']} {as_of}: not graded ({str(exc)[:100]})", flush=True)
            return as_of, c, None
        except Exception as exc:   # SEC download trouble: skip, a rerun retries it
            print(f"  {c['ticker']} {as_of}: not graded (data: {type(exc).__name__})", flush=True)
            return as_of, c, None

    rows = dict(have)
    with ThreadPoolExecutor(max_workers=args.parallel) as pool:
        for as_of, c, second in pool.map(one, todo):
            if not second:
                continue
            rows[(as_of, c["ticker"])] = {"asOf": as_of, "ticker": c["ticker"],
                                          "first": {"decision": c["gates"]["decision"], "gates": c["gates"].get("gates") or {}},
                                          "second": {"decision": second.get("decision"), "gates": second.get("gates") or {}}}
            print(f"  {c['ticker']} {as_of}: {c['gates']['decision']} -> {second.get('decision')}")
            OUT.write_text(json.dumps({"rows": list(rows.values())}, ensure_ascii=False, indent=2), encoding="utf-8")
    out = {"generatedAt": datetime.now(timezone.utc).isoformat(), "seed": SEED, "sampleSize": N,
           "rows": list(rows.values()), "compare": compare(list(rows.values()))}
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    MD.write_text(render(out), encoding="utf-8")
    print(json.dumps({k: v for k, v in out["compare"].items() if k != "gates"}, ensure_ascii=False, default=dict))


if __name__ == "__main__":
    main()
