"""Company-specific comparable groups for companies whose AI-medicine peers are the wrong yardstick.

The scenario model's base exit multiple is the median price/sales of our AI-medicine universe. For a device maker
that is a software-and-diagnostics yardstick: Carlsmed (CARL) makes personalized spine implants, and its natural
comparables are spine and orthopedic implant makers. The user's rule (2026-12-01): keep the shared multiples, state
the risk, and give a device company its own comparable group once it nears the order range. This script fetches each
group's price/sales (market cap / trailing-12-month revenue, Yahoo Finance via yfinance) and writes a dated snapshot
that calibrate_multiples.py reads. No model is used.

    ai-fund-lab/.venv/bin/python scripts/peer_multiples.py
"""
from __future__ import annotations

import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "trend-agent/own-peer-multiples.json"
# ticker -> (comparable tickers, why these are the comparables)
GROUPS = {
    "CARL": (["GMED", "SIBN", "SYK", "ZBH", "ATEC"], "spine and orthopedic implant makers"),
    # iRhythm (Zio patch, ambulatory ECG monitoring billed per study): wearable monitoring and cardiac device makers.
    # Boston Scientific owns Preventice, a direct competitor in ambulatory cardiac monitoring. Added 2026-12-10 when IRTC
    # entered its order range.
    "IRTC": (["DXCM", "PODD", "TNDM", "MASI", "BSX"], "wearable monitoring and cardiac device makers"),
}


def fetch(tickers: list[str]) -> dict[str, dict]:
    import yfinance as yf

    out = {}
    for t in tickers:
        try:
            info = yf.Ticker(t).info
        except Exception as exc:  # one failed quote must not drop the group
            print(f"  {t}: {exc}")
            continue
        cap, rev = info.get("marketCap"), info.get("totalRevenue")
        if cap and rev and rev > 0:
            out[t] = {"marketCapM": round(cap / 1e6, 1), "ttmRevenueM": round(rev / 1e6, 1), "ps": round(cap / rev, 2)}
    return out


def build(fetcher=fetch) -> dict:
    groups = {}
    for company, (peers, why) in GROUPS.items():
        rows = fetcher(peers)
        groups[company] = {"why": why, "peers": rows}
    return {"asOf": date.today().isoformat(), "source": "Yahoo Finance via yfinance: market cap / trailing-12-month revenue",
            "groups": groups}


def main() -> None:
    payload = build()
    if not any(g["peers"] for g in payload["groups"].values()):
        raise SystemExit("No peer quotes fetched; keeping the stored snapshot")
    OUTPUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({c: {t: r["ps"] for t, r in g["peers"].items()} for c, g in payload["groups"].items()}))


if __name__ == "__main__":
    main()
