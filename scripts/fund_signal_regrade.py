"""Historical Serenity re-grade for fund signals that have no frozen rating (Codex T25 found 50).

The frozen daily ledger starts 2026-11-02, so earlier fund signals had nothing to pair with, and today's rating must not
be back-filled (it would use later filings). Instead each such signal is graded the way the gate backtest grades a past
date (gate_backtest_grade.grade): only the 10-K and 10-Q filed on or before the signal's visible date, the model extracts
quoted facts, code grades them by the rubric. fund_vs_serenity.py reports these as a separate pairing type
("regrade"): a reconstruction, not a rating anyone saw at the time, and never mixed into the contemporaneous group.

    SEC_USER_AGENT="Name email" EXTRACT_BACKEND=codex PYTHONPATH=scripts python3 scripts/fund_signal_regrade.py
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fund_vs_serenity as fvs  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "state/fund-signal-regrades.json"
GRADED = ("research-ready", "watch", "reject", "not-ai-medicine")


def key(ticker: str, day: str) -> str:
    return f"{ticker.upper()}|{day}"


def load() -> dict:
    return json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}


def unmatched(opinion: dict, frozen: list[dict], registry: dict) -> list[tuple[str, str]]:
    index = fvs.registry_index(registry)
    out = set()
    for signal in fvs.normalize_signals(opinion):
        if fvs.matched_assessment(signal, {"companies": frozen}, index)[0] is None:
            out.add((signal["ticker"].upper(), signal["visibleDate"]))
    return sorted(out)


def as_assessments(regrades: dict) -> list[dict]:
    # Only a finished grade of an AI-medicine company is a Serenity view; not-ai-medicine and incomplete are not paired.
    rows = []
    for k, r in regrades.items():
        if r.get("decision") in ("research-ready", "watch", "reject"):
            ticker, day = k.split("|")
            rows.append({"ticker": ticker, "as_of": day, "serenity_decision": r["decision"], "source": "historical regrade"})
    return rows


def main() -> None:
    import gate_backtest as gb
    import gate_backtest_grade as gbg
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--model", default="sonnet")
    parser.add_argument("--parallel", type=int, default=3)
    parser.add_argument("--limit", type=int)
    args = parser.parse_args()
    if not os.getenv("SEC_USER_AGENT"):
        raise SystemExit("SEC_USER_AGENT is required; nothing was run.")
    registry = fvs.load(ROOT / "state/sec-company-tickers.json", {})
    ciks = {str(r["ticker"]).upper(): str(r["cik_str"]) for r in (registry.values() if isinstance(registry, dict) else registry)}
    names = {str(r["ticker"]).upper(): r.get("title", "") for r in (registry.values() if isinstance(registry, dict) else registry)}
    todo = [p for p in unmatched(fvs.load(fvs.OPINIONS, {}), fvs.frozen_ratings(), registry)
            if load().get(key(*p), {}).get("decision") not in GRADED]
    todo = todo[:args.limit] if args.limit else todo
    print(f"{len(todo)} signals to re-grade", flush=True)

    def one(pair):
        ticker, day = pair
        if ticker not in ciks:
            return pair, {"decision": "incomplete", "reason": "no CIK in the SEC ticker table"}
        filings = gb.historical_filings(ciks[ticker], day)
        if not filings:
            return pair, {"decision": "incomplete", "reason": "no 10-K or 10-Q on or before the signal date (foreign filer or new listing)"}
        result = gbg.grade({"ticker": ticker, "company": names.get(ticker, ticker), "filings": filings}, args.model)
        return pair, {**result, "filings": filings}

    with ThreadPoolExecutor(max_workers=args.parallel) as pool:
        for (ticker, day), result in pool.map(one, todo):
            data = load()
            data[key(ticker, day)] = result
            OUT.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print(ticker, day, result.get("decision"), flush=True)


if __name__ == "__main__":
    main()
