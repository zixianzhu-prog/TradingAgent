from datetime import date, datetime, timedelta, timezone

import opinion_benchmark as ob


CONFIG = {
    "publicOpinion": [{"id": "critic", "name": "Critic", "organization": "X", "role": "skeptic", "use": "counter"}],
    "capitalBehavior": [{"id": "ra", "name": "RA Capital", "aliases": ["RA Capital"]}]
}


def call(**changes):
    row = {"leaderId": "critic", "publishedAt": "2026-11-23T12:00:00+00:00",
           "discoveredAt": "2026-11-24T10:00:00+00:00", "ticker": "TEM", "stance": "negative",
           "confidence": 70, "sourceUrl": "https://example.com/view",
           "quote": "This is an exact source passage longer than twenty characters.",
           "thesis": "The claim is overstated.", "falsifiers": ["Revenue accelerates"]}
    row.update(changes)
    return row


def series(start_price, daily, days=300, start=date(2026, 11, 24)):
    out, price, day = {}, start_price, start
    while len(out) < days:
        if day.weekday() < 5:
            out[day.isoformat()] = price
            price *= 1 + daily
        day += timedelta(days=1)
    return out


def test_freeze_uses_discovery_or_freeze_not_old_publication():
    now = datetime(2026, 11, 24, 13, tzinfo=timezone.utc)
    rows, rejected = ob.freeze_calls([call()], CONFIG, [], now)
    assert not rejected and rows[0]["evaluationStart"] == "2026-11-24"
    assert rows[0]["citationStatus"] == "pending-verification"
    again, _ = ob.freeze_calls([call()], CONFIG, rows, now)
    assert again == []


def test_validation_rejects_missing_quote_and_future_discovery():
    now = datetime(2026, 11, 24, 13, tzinfo=timezone.utc)
    rows, rejected = ob.freeze_calls(
        [call(quote="short", discoveredAt="2026-11-25T10:00:00+00:00")], CONFIG, [], now
    )
    assert not rows
    assert any("quote" in error for error in rejected[0]["errors"])
    assert any("future" in error for error in rejected[0]["errors"])


def test_negative_call_scores_falling_stock_as_correct():
    now = datetime(2026, 11, 24, 13, tzinfo=timezone.utc)
    calls, _ = ob.freeze_calls([call()], CONFIG, [], now)
    scored = ob.score_calls(calls, {"XBI": series(100, 0), "TEM": series(10, -0.01)})
    row = next(item for item in scored if item["horizon"] == 20)
    assert row["directionCorrect"] is True and row["signedExcess"] > 0
    assert row["maxDrawdown"] < 0


def test_max_drawdown_uses_peak_inside_holding_window():
    prices = {"2026-01-01": 100, "2026-01-02": 120, "2026-01-03": 90, "2026-01-04": 95}
    assert ob.max_drawdown(prices, "2026-01-01", "2026-01-04") == -0.25


def test_selected_funds_are_context_not_generic_owners():
    ownership = {"filings": [
        {"reportingPerson": "RA Capital Management", "ticker": "IRD", "filed": "2026-11-16", "form": "SC 13G",
         "percent": 6.6, "initial": True, "intentClass": "passive", "url": "https://sec.gov/a"},
        {"reportingPerson": "Vanguard", "ticker": "TEM", "filed": "2026-11-16", "form": "SC 13G",
         "percent": 5.1, "initial": True, "intentClass": "passive", "url": "https://sec.gov/b"}
    ]}
    rows = ob.specialist_signals(ownership, CONFIG)
    assert len(rows) == 1 and rows[0]["fund"] == "RA Capital"


def test_explicit_specialist_label_is_not_limited_to_demo_five():
    ownership = {"filings": [{
        "reportingPerson": "EcoR1 Capital LLC", "specialistFund": "EcoR1 Capital", "ticker": "AAA",
        "filed": "2026-11-16", "form": "SC 13G", "percent": 8.1, "initial": True,
        "intentClass": "passive", "url": "https://sec.gov/e"
    }]}
    rows = ob.specialist_signals(ownership, CONFIG)
    assert len(rows) == 1 and rows[0]["fund"] == "EcoR1 Capital"


def test_selected_fund_13f_changes_are_joined_but_kept_separate():
    holdings = {"companies": {"IRD": [
        {"fund": "RA Capital Management", "filer": "RA CAPITAL MANAGEMENT LP", "period": "2026-09-30",
         "filed": "2026-11-16", "change": "new", "shares": 100, "sharesBefore": 0,
         "valueUsd": 500000, "url": "https://sec.gov/13f"},
        {"fund": "Vanguard", "filer": "VANGUARD GROUP", "period": "2026-09-30", "change": "added",
         "shares": 1000, "sharesBefore": 900, "valueUsd": 5000000, "url": "https://sec.gov/v"},
    ]}}
    rows = ob.specialist_13f_signals(holdings, CONFIG)
    assert len(rows) == 1
    assert rows[0]["fund"] == "RA Capital" and rows[0]["change"] == "new"


def test_curated_13f_universe_is_not_limited_to_demo_five():
    holdings = {"companies": {"AAA": [{
        "fund": "EcoR1 Capital", "filer": "ECOR1 CAPITAL LLC", "period": "2026-09-30",
        "filed": "2026-11-16", "change": "new", "shares": 10, "sharesBefore": 0,
        "valueUsd": 1000, "url": "https://sec.gov/e"
    }]}}
    rows = ob.specialist_13f_signals(holdings, CONFIG)
    assert len(rows) == 1 and rows[0]["fund"] == "EcoR1 Capital"
