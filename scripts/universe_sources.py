"""Independent candidate sources for the AI-medicine market screen.

The main SEC phrase funnel starts from companies whose periodic filings match a
fairly strict pair of AI and medical terms.  That is useful for precision, but it
cannot discover a listed device sponsor that only appears in FDA data, or a new
issuer whose AI product is described only in an offering document.  This module
adds those two *discovery* routes without bypassing the downstream market-data
and candidate-filter gates.
"""
from __future__ import annotations

import re
from collections import defaultdict


NAME_DROP = {
    "inc", "corp", "corporation", "co", "ltd", "llc", "plc", "sa", "ag", "nv", "bv", "gmbh", "the",
    "company", "holdings", "group", "limited", "technologies", "technology", "medical", "systems", "health",
    "healthcare", "international", "usa",
}
HEALTH_SICS = {2833, 2834, 2835, 2836, 3826, 3841, 3842, 3843, 3844, 3845, 3851, 5047, 5122, 8071, 8731, 8733, 8734}
HEALTH_SICS.update(range(8000, 8100))


def is_health_sic(sics: list) -> bool:
    return any(str(code).isdigit() and int(code) in HEALTH_SICS for code in (sics or []))


def core_tokens(name: str) -> list[str]:
    words = re.sub(r"[^a-z0-9 ]", " ", (name or "").lower()).split()
    return [word for word in words if word not in NAME_DROP]


def listed_rows(raw: dict) -> list[dict]:
    """Normalise SEC company_tickers.json and remove duplicate share classes."""
    seen, rows = set(), []
    for item in raw.values():
        ticker = str(item.get("ticker") or "").upper()
        if not ticker or ticker in seen:
            continue
        seen.add(ticker)
        rows.append({
            "ticker": ticker,
            "company": item.get("title") or ticker,
            "cik": str(item.get("cik_str") or "").lstrip("0"),
            "tokens": core_tokens(item.get("title") or ""),
        })
    return rows


def strict_company_match(manufacturer: str, listed: list[dict], aliases: dict[str, list[str]] | None = None) -> dict | None:
    """Conservative listed-company match for an FDA manufacturer.

    One-word listed names only match one-word manufacturers.  This prevents
    matches such as Beta Bionics -> BETA Technologies across a large registry.
    Known parent/subsidiary aliases remain explicit and auditable.
    """
    lowered = (manufacturer or "").lower()
    for company in listed:
        if any(lowered.startswith(alias.lower()) for alias in (aliases or {}).get(company["ticker"], [])):
            return company
    tokens = core_tokens(manufacturer)
    matches = [
        company for company in listed
        if company["tokens"] and tokens[:len(company["tokens"])] == company["tokens"]
        and (len(company["tokens"]) >= 2 or len(tokens) == 1)
    ]
    return max(matches, key=lambda row: len(row["tokens"]), default=None)


def fda_candidates(devices: list[dict], listed: list[dict], aliases: dict[str, list[str]] | None = None) -> list[dict]:
    """Listed sponsors independently discovered from FDA's AI-device list."""
    grouped: dict[str, dict] = {}
    for device in devices:
        maker = device.get("manufacturer") or device.get("applicant") or ""
        company = strict_company_match(maker, listed, aliases)
        if not company:
            continue
        row = grouped.setdefault(company["ticker"], {
            **{key: company[key] for key in ("ticker", "company", "cik")},
            "source": "fda-ai-device-list", "devices": [],
        })
        row["devices"].append({
            "device": device.get("device"), "manufacturer": maker,
            "decisionDate": device.get("decisionDate"), "url": device.get("fdaUrl") or device.get("url"),
        })
    return sorted(grouped.values(), key=lambda row: (-len(row["devices"]), row["ticker"]))


def recent_listing_candidates(query_hits: list[tuple[str, list[dict]]], aggregate, listed: list[dict] | None = None) -> list[dict]:
    """Aggregate AI ownership phrases found specifically in recent listing documents.

    ``query_hits`` contains (query, raw SEC EFTS hits).  The caller controls the
    24-month date window and forms (S-1/F-1/424B4 and de-SPAC 8-K).  These rows
    are discovery candidates only; downstream evidence review still decides
    whether AI is a core medical product.
    """
    grouped: dict[str, dict] = {}
    for query, hits in query_hits:
        listing_hits = []
        for hit in hits:
            source = hit.get("_source", {})
            form = source.get("form") or (source.get("root_forms") or [""])[0]
            items = set(source.get("items") or [])
            # A generic 8-K is not evidence of a recent listing.  Items 2.01
            # (completed acquisition) and 5.06 (change in shell status) are the
            # de-SPAC path requested by the research design.
            if form != "8-K" or items & {"2.01", "5.06"}:
                listing_hits.append(hit)
        # A registration statement carries no ticker; a company that has since listed is found by its CIK
        # (Carlsmed's S-1 has none, it trades as CARL). Without this every IPO dropped out here.
        by_cik = {r["cik"]: r["ticker"] for r in listed or []}
        for _, company in aggregate(listing_hits).items():
            ticker = company.get("ticker") or by_cik.get(str(company.get("cik") or "").lstrip("0"))
            if not ticker:
                continue
            row = grouped.setdefault(ticker, {
                "ticker": ticker, "company": company.get("name") or ticker, "cik": company.get("cik"),
                "sics": set(), "queries": set(), "filings": {}, "source": "recent-ai-health-listing",
            })
            row["sics"].update(company.get("sics") or [])
            row["queries"].add(query)
            row["filings"].update(company.get("filings") or {})
    out = []
    for row in grouped.values():
        out.append({**row, "sics": sorted(row["sics"]), "queries": sorted(row["queries"]),
                    "filings": list(row["filings"].values())})
    return sorted(out, key=lambda row: (-len(row["queries"]), row["ticker"]))


def merge_source_candidates(fda: list[dict], listings: list[dict]) -> list[dict]:
    """Merge source provenance without treating either source as an investment pass."""
    merged: dict[str, dict] = {}
    for source_rows in (fda, listings):
        for row in source_rows:
            current = merged.setdefault(row["ticker"], {
                "ticker": row["ticker"], "company": row["company"], "cik": row.get("cik"),
                "sources": [], "devices": [], "queries": [], "filings": [], "sics": [],
            })
            current["sources"].append(row["source"])
            for key in ("devices", "queries", "filings", "sics"):
                current[key].extend(row.get(key) or [])
    for row in merged.values():
        row["sources"] = sorted(set(row["sources"]))
        row["queries"] = sorted(set(row["queries"]))
        row["sics"] = sorted(set(row["sics"]))
    return sorted(merged.values(), key=lambda row: row["ticker"])


def source_funnel(candidates: list[dict], screened: list[dict]) -> dict:
    """Explain what each independent source added and where candidates stopped."""
    by_ticker = {row["ticker"]: row for row in screened}
    result: dict[str, dict] = defaultdict(lambda: {"discovered": [], "investable": [], "blocked": []})
    for candidate in candidates:
        screened_row = by_ticker.get(candidate["ticker"])
        for source in candidate["sources"]:
            result[source]["discovered"].append(candidate["ticker"])
            if screened_row and screened_row.get("investable"):
                result[source]["investable"].append(candidate["ticker"])
            else:
                reason = "not in merged screen"
                if screened_row:
                    if not screened_row.get("marketCapM"):
                        reason = "missing market cap or price history"
                    elif screened_row["marketCapM"] < 50:
                        reason = "market cap below $50M"
                    elif screened_row["marketCapM"] < 300 and screened_row.get("adv20UsdM") is not None and screened_row["adv20UsdM"] < 0.5:
                        reason = "20-day average dollar volume below $500K"
                    elif screened_row["marketCapM"] >= 300 and (screened_row.get("advUsdM") or 0) < 2:
                        reason = "average dollar volume below $2M"
                elif not candidate.get("devices") and not is_health_sic(candidate.get("sics") or []):
                    reason = "listing is outside healthcare SIC codes"
                result[source]["blocked"].append({"ticker": candidate["ticker"], "reason": reason})
    return dict(result)
