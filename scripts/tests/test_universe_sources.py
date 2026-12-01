import universe_sources as sources


def test_fda_match_is_conservative_and_aliases_are_explicit():
    listed = sources.listed_rows({
        "0": {"ticker": "BBNX", "title": "Beta Bionics, Inc.", "cik_str": 1},
        "1": {"ticker": "BETA", "title": "BETA Technologies, Inc.", "cik_str": 2},
        "2": {"ticker": "GEHC", "title": "GE HealthCare Technologies Inc.", "cik_str": 3},
    })
    rows = sources.fda_candidates([
        {"manufacturer": "Beta Bionics, Inc.", "device": "Pump", "decisionDate": "d", "fdaUrl": "u"},
        {"manufacturer": "GE Medical Systems", "device": "Scanner", "decisionDate": "d", "fdaUrl": "u"},
    ], listed, {"GEHC": ["GE Medical Systems"]})
    assert [row["ticker"] for row in rows] == ["BBNX", "GEHC"]


def test_recent_listing_source_keeps_queries_and_filings():
    raw = {"_source": {"form": "S-1", "items": []}}
    company = {"ticker": "NEW", "name": "New Health", "cik": "7", "sics": ["3841"],
               "filings": {"a": {"form": "S-1", "filed": "2026-01-01", "url": "u"}}}
    rows = sources.recent_listing_candidates([('"our artificial intelligence"', [raw])],
                                              lambda hits: {"7": company} if hits else {})
    assert rows[0]["ticker"] == "NEW"
    assert rows[0]["queries"] == ['"our artificial intelligence"']
    assert rows[0]["filings"][0]["form"] == "S-1"


def test_generic_8k_is_not_treated_as_recent_listing_but_despac_is():
    generic = {"_source": {"form": "8-K", "items": ["8.01"]}}
    despac = {"_source": {"form": "8-K", "items": ["2.01", "5.06"]}}
    company = {"ticker": "NEW", "name": "New Health", "cik": "7", "sics": [], "filings": {}}
    aggregate = lambda hits: {"7": company} if hits else {}
    assert sources.recent_listing_candidates([("q", [generic])], aggregate) == []
    assert sources.recent_listing_candidates([("q", [despac])], aggregate)[0]["ticker"] == "NEW"


def test_listing_without_ticker_is_resolved_by_cik():
    import universe_sources as us
    hits = [{"_source": {"form": "S-1", "items": []}}]
    aggregate = lambda h: {"0001794546": {"cik": "0001794546", "name": "CARLSMED, INC.", "ticker": None, "sics": ["3841"], "filings": {}}}
    rows = us.recent_listing_candidates([('"our AI-enabled"', hits)], aggregate, [{"cik": "1794546", "ticker": "CARL"}])
    assert [r["ticker"] for r in rows] == ["CARL"]
    assert us.recent_listing_candidates([('"our AI-enabled"', hits)], aggregate) == []   # no map: still dropped, as before
