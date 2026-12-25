"""Wider candidate lists for the gate backtest (pre-registered 2026-12-25), graded with the frozen grading code.

The original snapshots (state/gate-backtest/<date>.json) take companies whose 10-K/10-Q match both a medical AI phrase
pair and first-person AI language, capped at 40 a date. This adds, per date, up to 40 companies not already there:
  A. the original rule's candidates left out by the 40 cap (most medical phrase pairs first);
  B. first-person AI language ("our machine learning", ...) from a company in a health-care SIC code
     (most first-person phrases, then most medical pairs);
  C. a medical AI phrase pair from a company in a health-care SIC code (most medical pairs).
Same window (10-K/10-Q filed in the 455 days before the date), same need for a CIK and ticker today. Saved to
state/gate-backtest/wide/<date>.json; the original files are never touched.

Grading uses gate_backtest_grade.grade unchanged, in rank order across dates (every date's first name, then every
date's second name, ...) so that wherever the model quota runs out, all years are covered evenly. Resumable.

    SEC_USER_AGENT="Name email" python3 -I scripts/gate_backtest_wide.py --build
    SEC_USER_AGENT="Name email" EXTRACT_BACKEND=claude python3 -I scripts/gate_backtest_wide.py --grade --parallel 2
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I drops PYTHONPATH

import ai_medicine_universe_screen as screen  # noqa: E402
import beneficiary_mapper as mapper  # noqa: E402
import gate_backtest as gb  # noqa: E402
import universe_sources as us  # noqa: E402

WIDE_DIR = gb.DIR / "wide"
CAP = 40
_raw = mapper.http_json


def fetch(url: str, agent: str, *args, **kwargs):
    """SEC full-text search answers 500 now and then; retry before giving up."""
    for i in range(6):
        try:
            return _raw(url, agent, *args, **kwargs)
        except Exception:
            if i == 5:
                raise
            time.sleep(5 * (i + 1))


def path(as_of: str) -> Path:
    return WIDE_DIR / f"{as_of}.json"


def hits(queries, start: date, end: date) -> dict[str, dict]:
    """{cik or name: row with the number of queries it matched}"""
    out: dict[str, dict] = {}
    for q in queries:
        for k, r in mapper.aggregate(screen.search_all(q, start, end, forms="10-K,10-Q", fetch=fetch)).items():
            row = out.setdefault(k, r)
            row["n"] = row.get("n", 0) + 1
    return out


def rank(medical: dict, owned: dict, existing: set[str], cap: int = CAP) -> list[dict]:
    ok = lambda r: bool(r.get("cik") and r.get("ticker"))
    health = lambda r: us.is_health_sic(r.get("sics"))
    taken = set(existing)
    out = []

    def add(rows, tier):
        for k, r in rows:
            if k in taken or str(r.get("cik")) in taken:
                continue
            taken.add(k)
            out.append({**r, "tier": tier, "medicalHits": medical.get(k, {}).get("n", 0), "ownedHits": owned.get(k, {}).get("n", 0)})

    a = sorted(((k, r) for k, r in medical.items() if k in owned and ok(r)), key=lambda kv: (-kv[1]["n"], kv[1]["ticker"]))
    b = sorted(((k, r) for k, r in owned.items() if ok(r) and health(r)),
               key=lambda kv: (-kv[1]["n"], -medical.get(kv[0], {}).get("n", 0), kv[1]["ticker"]))
    c = sorted(((k, r) for k, r in medical.items() if ok(r) and health(r)), key=lambda kv: (-kv[1]["n"], kv[1]["ticker"]))
    add(a, "A")
    add(b, "B")
    add(c, "C")
    return out[:cap]


def build(as_of: str) -> dict:
    end = date.fromisoformat(as_of)
    start = end - timedelta(days=455)
    medical, owned = hits([q for q, _ in screen.QUERIES], start, end), hits(screen.OWNERSHIP_QUERIES, start, end)
    existing = {str(c.get("cik")) for c in gb.load_snapshot(as_of)["companies"]} if gb.snapshot_path(as_of).exists() else set()
    companies = []
    for i, r in enumerate(rank(medical, owned, existing), 1):
        filings = gb.historical_filings(r["cik"], as_of, fetch)
        if not filings:
            continue
        companies.append({"ticker": r["ticker"], "cik": r["cik"], "company": r["name"], "filings": filings, "tier": r["tier"],
                          "rank": i, "medicalHits": r["medicalHits"], "ownedHits": r["ownedHits"], "gates": {}, "later_delisted": None})
    return {"as_of": as_of, "selection": "wide (pre-registered 2026-12-25): A cap overflow, B first-person AI + health SIC, "
            "C medical AI phrase + health SIC; up to 40 new a date", "companies": companies}


def todo(snaps: dict[str, dict]) -> list[tuple[str, dict]]:
    import gate_backtest_grade as gbg

    out = []
    for as_of, s in snaps.items():
        for c in s["companies"]:
            d = (c.get("gates") or {}).get("decision")
            if d in (None, "incomplete") or (d == "not-ai-medicine" and gbg.is_ai_medicine((c.get("gates") or {}).get("ai") or {})):
                out.append((as_of, c))
    return sorted(out, key=lambda x: (x[1]["rank"], x[0]))


def save(as_of: str, ticker: str, gates: dict) -> None:
    snap = json.loads(path(as_of).read_text(encoding="utf-8"))
    for c in snap["companies"]:
        if c["ticker"] == ticker:
            c["gates"] = gates
    path(as_of).write_text(json.dumps(snap, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def grade_all(model: str, parallel: int, stop_after: int) -> None:
    import claude_cli
    import gate_backtest_grade as gbg

    snaps = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted(WIDE_DIR.glob("*.json"))}
    queue = todo(snaps)
    print(f"{len(queue)} company-dates to grade across {len(snaps)} dates")
    fails = 0

    def one(item):
        as_of, c = item
        if fails >= stop_after:
            return as_of, c, None, "skipped after repeated model failures"
        try:
            return as_of, c, gbg.grade(c, model), ""
        except claude_cli.ClaudeCLIError as exc:
            return as_of, c, None, str(exc)[:120]
        except Exception as exc:   # SEC download or parsing trouble: skip this one, a rerun retries it
            return as_of, c, None, "data: " + f"{type(exc).__name__}: {exc}"[:110]

    with ThreadPoolExecutor(max_workers=parallel) as pool:
        for as_of, c, result, note in pool.map(one, queue):
            if result is None:
                if not note.startswith("data: "):
                    fails += 1            # only model failures count towards the quota stop
                print(f"  {as_of} {c['ticker']}: not graded ({note})", flush=True)
                continue
            fails = 0
            save(as_of, c["ticker"], result)   # main thread only
            print(f"  {as_of} #{c['rank']} {c['ticker']} ({c['tier']}): {result['decision']}", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--build", action="store_true")
    parser.add_argument("--grade", action="store_true")
    parser.add_argument("--as-of", choices=gb.ALL_DATES, action="append")
    parser.add_argument("--model", default="sonnet")
    parser.add_argument("--parallel", type=int, default=2)
    parser.add_argument("--stop-after", type=int, default=12, help="stop after this many model failures in a row (quota)")
    args = parser.parse_args()
    if "@" not in os.getenv("SEC_USER_AGENT", ""):
        sys.exit("Set SEC_USER_AGENT with your contact email (SEC fair-access policy).")
    if args.build:
        WIDE_DIR.mkdir(parents=True, exist_ok=True)
        for day in args.as_of or gb.ALL_DATES:
            if path(day).exists():
                continue
            try:
                snap = build(day)
            except Exception as exc:
                print(f"{day}: build failed ({str(exc)[:80]}); rerun to retry")
                continue
            path(day).write_text(json.dumps(snap, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            tiers = {t: sum(c["tier"] == t for c in snap["companies"]) for t in "ABC"}
            print(f"{day}: {len(snap['companies'])} new ({tiers})", flush=True)
    if args.grade:
        grade_all(args.model, args.parallel, args.stop_after)


if __name__ == "__main__":
    main()
