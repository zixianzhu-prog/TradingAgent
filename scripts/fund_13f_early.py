"""Specialist-fund 13F new positions before 2018, for the early gate-backtest dates (pre-registered 2026-12-25).

Same funds, same new-position rule and same scoring as fund_13f_history.py, collected from 2015 into separate state
files, so the published fund records (2018 onward) do not change. Only events made public before the first event in
state/fund-13f-history.json are kept. Output: state/fund-13f-early.json ({"events": [...]}).

    SEC_USER_AGENT="Name email" python3 -I scripts/fund_13f_early.py
"""
from __future__ import annotations

import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I drops PYTHONPATH

import fund_13f_history as fh  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "state/fund-13f-early.json"
EARLY_START = "2015-04-01"   # 13F filings from here: the 2015-Q1 book is the "before" for the first new positions

fh.START = EARLY_START
fh.HOLDINGS = ROOT / "state/fund-13f-early-holdings.json"
fh.PRICES = ROOT / "state/fund-13f-early-prices.json"


def main() -> None:
    agent = os.getenv("SEC_USER_AGENT", "")
    if "@" not in agent:
        sys.exit("Set SEC_USER_AGENT with your contact email (SEC fair-access policy).")
    later = json.loads(fh.STATE.read_text(encoding="utf-8"))["events"]
    cutoff = min(e["visible"] for e in later)
    stored = fh.collect(agent)
    for d in stored["funds"].values():   # only the early books are needed here
        d["quarters"] = {p: q for p, q in d["quarters"].items() if p < "2018-07-01"}
    events = [e for e in fh.initiations(stored) if e["visible"] < cutoff]
    tickers = fh.resolve(stored, agent, {e["key"] for e in events})
    for e in events:
        e["ticker"] = tickers.get(e["key"])
    px = fh.prices(sorted({e["ticker"] for e in events if e["ticker"]}))
    fh.score(events, px)
    out = {"generatedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"), "start": EARLY_START, "before": cutoff,
           "events": [{k: e.get(k) for k in ("fund", "ticker", "issuer", "period", "visible", "weight", "url", "outcomes")} for e in events]}
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    priced = sum(1 for e in events if not (e["outcomes"]["120"] or {}).get("missing"))
    print(json.dumps({"events": len(events), "mapped": sum(1 for e in events if e["ticker"]), "priced": priced, "before": cutoff}))


if __name__ == "__main__":
    main()
