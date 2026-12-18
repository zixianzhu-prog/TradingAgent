import fund_match_cards as mc


def test_entry_route_from_filings_in_the_quarter(monkeypatch):
    subs = {"filings": {"recent": {"form": ["424B4", "8-K", "424B5", "10-Q"],
                                   "filingDate": ["2024-10-10", "2025-08-01", "2025-02-01", "2025-08-05"],
                                   "items": ["", "3.02,9.01", "", ""], "accessionNumber": ["a", "b", "c", "d"]}, "files": []}}
    monkeypatch.setattr(mc.f13, "get_json", lambda url, agent: subs)
    assert mc.entry_route(1, "2024-12-31", "x", {})["routes"] == ["IPO"]
    assert mc.entry_route(1, "2025-09-30", "x", {})["routes"] == ["private placement (8-K 3.02)"]
    assert mc.entry_route(1, "2025-03-31", "x", {})["routes"] == ["registered offering"]
    assert mc.entry_route(1, "2025-06-30", "x", {})["routes"] == ["open market (inferred)"]


def test_close_at_requires_recent_price():
    s = {"2025-06-27": 10.0}
    assert mc.close_at(s, "2025-06-30") == 10.0 and mc.close_at(s, "2025-07-30") is None


def test_fast_signals_filters_and_identifies_top_fund():
    from datetime import date
    from fund_match_cards import fast_signals
    rows = [{"ticker": "ABC", "form": "SCHEDULE 13G/A", "filed": "2026-12-01", "reportingPerson": "RA Capital Management LLC", "url": "https://sec.gov/a"},
            {"ticker": "ABC", "form": "SC 13D", "filed": "2025-01-01", "specialistFund": "Other"}]
    result = fast_signals("ABC", rows, set(), date(2026, 12, 17))
    assert len(result) == 1 and result[0]["top5"] and result[0]["notIn13F"]
