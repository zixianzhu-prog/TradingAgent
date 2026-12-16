"""Freeze fair controls for new Serenity Agent stock calls.

The control is selected only from companies that were in the same frozen blind
test universe and were not selected by the Agent.  Matching uses company size,
development stage, trailing 60-session momentum and volatility.  Crucially, a
profile created after the Agent call is never used to backfill an old control.
The append-only ledger therefore grows slowly but remains a real forward test.
"""
from __future__ import annotations

import json
from datetime import datetime, timezone
from math import log
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BLIND_LEDGER = ROOT / "outputs/blind-test-ledger.jsonl"
MARKET_PROFILES = ROOT / "state/market-profiles.json"
STAGES = ROOT / "state/small-cap-stage.json"
LEDGER = ROOT / "outputs/agent-matched-control-ledger.jsonl"
REPORT = ROOT / "outputs/agent-matched-control.md"
POSITIVE = {"buy", "starter"}


def load(path: Path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return default


def read_jsonl(path: Path) -> list[dict]:
    try:
        return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    except (OSError, json.JSONDecodeError):
        return []


def profile_distance(target: dict, control: dict, target_stage: str, control_stage: str) -> float | None:
    required = ("marketCapM", "momentum60d", "annualizedVolatility")
    if any(target.get(key) is None or control.get(key) is None for key in required):
        return None
    if target["marketCapM"] <= 0 or control["marketCapM"] <= 0:
        return None
    cap = abs(log(control["marketCapM"] / target["marketCapM"]))
    stage = 0.0 if target_stage == control_stage else (0.5 if "unknown" in {target_stage, control_stage} else 1.5)
    momentum = 2.0 * abs(control["momentum60d"] - target["momentum60d"])
    volatility = 0.25 * abs(control["annualizedVolatility"] - target["annualizedVolatility"])
    return round(cap + stage + momentum + volatility, 6)


def covariates(profile: dict, stage: str) -> dict:
    return {"marketCapM": profile.get("marketCapM"), "stage": stage,
            "momentum60d": profile.get("momentum60d"),
            "annualizedVolatility": profile.get("annualizedVolatility")}


def match_new_calls(blind_rows: list[dict], market: dict, stages: dict, existing: list[dict]) -> tuple[list[dict], list[dict]]:
    profiles = {str(row.get("ticker") or "").upper(): row for row in market.get("companies", [])}
    stage_map = {str(row.get("ticker") or "").upper(): str(row.get("stage") or "unknown")
                 for row in stages.get("companies", [])}
    profile_date = str(market.get("generatedAt") or "")[:10]
    stage_date = str(stages.get("generatedAt") or "")[:10]
    already = {(row.get("frozenAt"), row.get("targetTicker")) for row in existing}
    matches, skipped = [], []
    for row in sorted((item for item in blind_rows if item.get("system") == "serenity-agent"),
                      key=lambda item: str(item.get("frozenAt") or item.get("week") or "")):
        frozen = str(row.get("frozenAt") or row.get("week") or "")[:10]
        if not profile_date or profile_date > frozen:
            skipped.append({"frozenAt": frozen, "reason": "market-profile-newer-than-call"})
            continue
        calls = {str(call.get("ticker") or "").upper(): call for call in row.get("calls", [])}
        targets = sorted(ticker for ticker, call in calls.items() if call.get("action") in POSITIVE)
        controls = sorted(ticker for ticker, call in calls.items() if call.get("action") not in POSITIVE)
        used = set()
        for ticker in targets:
            if (frozen, ticker) in already:
                continue
            target = profiles.get(ticker)
            if not target:
                skipped.append({"frozenAt": frozen, "ticker": ticker, "reason": "target-profile-missing"})
                continue
            candidates = []
            for candidate in controls:
                if candidate in used or candidate not in profiles:
                    continue
                distance = profile_distance(target, profiles[candidate], stage_map.get(ticker, "unknown"),
                                            stage_map.get(candidate, "unknown"))
                if distance is not None:
                    candidates.append((distance, candidate))
            if not candidates:
                skipped.append({"frozenAt": frozen, "ticker": ticker, "reason": "no-complete-control-profile"})
                continue
            distance, candidate = min(candidates)
            used.add(candidate)
            matches.append({
                "frozenAt": frozen,
                "targetTicker": ticker,
                "targetAction": calls[ticker].get("action"),
                "controlTicker": candidate,
                "distance": distance,
                "target": covariates(target, stage_map.get(ticker, "unknown")),
                "control": covariates(profiles[candidate], stage_map.get(candidate, "unknown")),
                "profileGeneratedAt": market.get("generatedAt"),
                "stageGeneratedAt": stages.get("generatedAt"),
                "status": "frozen-forward",
            })
    return matches, skipped


def render(rows: list[dict], skipped: list[dict]) -> str:
    lines = ["# Agent matched-control ledger", "",
             "> 每个新 Agent 正面判断只和同一盲测股票池中未被选中的公司配对。匹配变量是市值、发展阶段、判断日前60日动量和波动率。公司画像晚于判断日时绝不倒填。", "",
             f"已冻结 {len(rows)} 对；本次因时间或数据不足跳过 {len(skipped)} 项。", "",
             "| 判断日 | Agent 公司 | 动作 | 匹配对照 | 距离 | 市值（Agent / 对照） | 阶段（Agent / 对照） | 60日动量（Agent / 对照） |",
             "|---|---|---|---|---:|---:|---|---|"]
    for row in rows:
        t, c = row["target"], row["control"]
        cap = f"${t['marketCapM']:.0f}M / ${c['marketCapM']:.0f}M"
        momentum = f"{t['momentum60d']:+.1%} / {c['momentum60d']:+.1%}"
        lines.append(f"| {row['frozenAt']} | {row['targetTicker']} | {row['targetAction']} | {row['controlTicker']} | "
                     f"{row['distance']:.3f} | {cap} | {t['stage']} / {c['stage']} | {momentum} |")
    lines += ["", "匹配只降低明显的市值、阶段和动量偏差，并不能消除所有公司差异。至少 20 对且结果达到 120 个交易日后才比较 Agent 与对照。"]
    return "\n".join(lines) + "\n"


def main() -> None:
    existing = read_jsonl(LEDGER)
    new, skipped = match_new_calls(read_jsonl(BLIND_LEDGER), load(MARKET_PROFILES, {}), load(STAGES, {}), existing)
    if new:
        LEDGER.parent.mkdir(parents=True, exist_ok=True)
        with LEDGER.open("a", encoding="utf-8") as handle:
            for row in new:
                handle.write(json.dumps(row, ensure_ascii=False) + "\n")
    all_rows = existing + new
    REPORT.write_text(render(all_rows, skipped), encoding="utf-8")
    print(json.dumps({"generatedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                      "frozenPairs": len(all_rows), "newPairs": len(new), "skipped": len(skipped)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
