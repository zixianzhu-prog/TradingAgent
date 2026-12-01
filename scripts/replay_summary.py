"""Aggregate historical replay cases without filling missing history by hand."""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

from replay_case import CASE_SPECS, HORIZONS, planned_case_status

ROOT = Path(__file__).resolve().parents[1]


def _basket_row(basket: dict, horizon: int) -> dict:
    row = basket.get(str(horizon), basket.get(horizon, {})) if basket else {}
    average, benchmark = row.get("mean"), row.get("benchmark")
    return {"n": row.get("n", 0), "basketReturn": average, "benchmarkReturn": benchmark,
            "excessReturn": average - benchmark if average is not None and benchmark is not None else None}


def summarise_payload(payload: dict, kind: str = "historical") -> dict:
    detection = payload.get("detection")
    has_history = bool(payload.get("dailySignals"))
    basket = payload.get("basket")
    status = "completed" if basket else ("silent" if has_history and not detection else "incomplete")
    horizons = {str(horizon): _basket_row(basket, horizon) for horizon in HORIZONS}
    long_excess = next((horizons[str(h)]["excessReturn"] for h in (365, 180, 90, 30)
                        if horizons[str(h)]["excessReturn"] is not None), None)
    if status == "silent":
        truth = payload.get("groundTruth") or {}
        verdict = "missed-detection" if truth.get("articlesInWindow", 0) > 0 else "no-confirmed-signal"
    elif status != "completed":
        verdict = "not-scorable"
    elif kind == "false_alarm":
        verdict = "false-positive" if long_excess is not None and long_excess < 0 else "not-a-false-positive"
    else:
        verdict = "hit" if long_excess is not None and long_excess > 0 else "miss"
    pricing = payload.get("pricing") or {}
    return {
        "case": payload.get("case"), "kind": kind, "status": status, "verdict": verdict,
        "detectionDate": detection.get("confirmed") if detection else None,
        # pricing.asOf is the date on which the reaction check was made, not an
        # inferred first-reaction date.  Keep the latter unknown unless sourced.
        "marketReactionDate": payload.get("marketReactionDate"), "pricingCheckedAsOf": pricing.get("asOf"),
        "topic": detection.get("topic") if detection else None,
        "tickers": [row.get("ticker") for row in payload.get("mapping", {}).get("candidates", []) if row.get("ticker")],
        "horizons": horizons,
    }


def build(replay_dir: Path) -> dict:
    rows, seen = [], set()
    for path in sorted(replay_dir.glob("*.json")):
        if path.name == "replay-summary.json":
            continue
        payload = json.loads(path.read_text(encoding="utf-8"))
        case = payload.get("case") or path.stem
        kind = CASE_SPECS.get(case, {}).get("kind", "historical")
        rows.append(summarise_payload(payload, kind))
        seen.add(case)
    missing = []
    for case in CASE_SPECS:
        if case not in seen:
            missing.append(planned_case_status(case))
    return {"generatedAt": datetime.now(timezone.utc).isoformat(), "method": {
        "lookAhead": "Each replay sees only documents published on or before that day.",
        "confirmation": "A topic must fire on at least two days within one week.",
        "portfolio": "Buy the full equal-weight mapped basket on the first session after confirmation.",
        "benchmark": "Compare 30/90/180/365-day returns with the configured healthcare benchmark.",
    }, "completedOrSilent": rows, "plannedMissingData": missing,
            "counts": {"completed": sum(row["status"] == "completed" for row in rows),
                       "silent": sum(row["status"] == "silent" for row in rows),
                       "plannedMissing": len(missing)}}


def pct(value) -> str:
    return "—" if value is None else f"{value:+.1%}"


def write_markdown(payload: dict, path: Path) -> None:
    lines = ["# 历史时间回放汇总", "", "> 不使用事后信息补写检出日期。没有历史语料的案例明确标为缺数据，不计入命中率。", "",
             "## 已运行案例", "", "| 案例 | 状态 | 检出日 | 市场反应日 | 30日超额 | 90日超额 | 180日超额 | 365日超额 | 判断 |",
             "| --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- |"]
    for row in payload["completedOrSilent"]:
        excess = [pct(row["horizons"][str(h)]["excessReturn"]) for h in HORIZONS]
        lines.append(f"| {row['case']} | {row['status']} | {row['detectionDate'] or '—'} | {row['marketReactionDate'] or '未取得可靠日期'} | "
                     f"{' | '.join(excess)} | {row['verdict']} |")
    lines += ["", "## 已定义但缺历史数据的案例", ""]
    for row in payload["plannedMissingData"]:
        lines += [f"### {row['case']}（{'趋势' if row['kind'] == 'trend' else '假警报'}）", "",
                  f"- 窗口：{row['start']} 至 {row['end']}；期望主题：{row['expect']}",
                  f"- 缺少：{', '.join(row['missingSources'])}",
                  "- 处理：在补齐带发布日期的语料以前，不生成检测日、候选公司或收益。", ""]
    lines += ["## 数据源建议", "", "- 科研趋势：PubMed E-utilities、bioRxiv/medRxiv 历史 API。",
              "- 新闻热度与假警报：GDELT 历史新闻、WHO/CDC 历史公告；必须保存原始发布日期。",
              "- 公司映射：SEC 当时可见的 S-1、10-K、10-Q、8-K；不得使用后来提交的文件。",
              "- 市场反应：拆分前复权历史 OHLCV，并保留退市股票以控制幸存者偏差。"]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Summarise time-machine replay cases")
    parser.add_argument("--replay-dir", default=str(ROOT / "state/replay"))
    parser.add_argument("--json-output", default=str(ROOT / "state/replay-summary.json"))
    parser.add_argument("--markdown-output", default=str(ROOT / "outputs/replay-summary.md"))
    args = parser.parse_args()
    payload = build(Path(args.replay_dir))
    Path(args.json_output).write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    write_markdown(payload, Path(args.markdown_output))
    print(json.dumps(payload["counts"]))


if __name__ == "__main__":
    main()
