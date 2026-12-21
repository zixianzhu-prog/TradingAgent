import distress_watch as dw


def test_runway_counts_securities_tagged_outside_short_term():
    facts = {"facts": {"us-gaap": {
        "NetCashProvidedByUsedInOperatingActivities": {"units": {"USD": [{"start": "2026-01-01", "end": "2026-09-30", "val": -240e6, "filed": "2026-11-01"}]}},
        "CashAndCashEquivalentsAtCarryingValue": {"units": {"USD": [{"end": "2026-09-30", "val": 36e6, "filed": "2026-11-01"}]}},
        "DebtSecuritiesAvailableForSaleExcludingAccruedInterestCurrent": {"units": {"USD": [{"end": "2026-09-30", "val": 600e6, "filed": "2026-11-01"}]}}}}}
    out = dw.check(facts, "2026-12-18", False)
    assert out["runwayMonths"] > 12 and "runway < 12 months" not in out["flags"]


def test_flags_and_range():
    assert dw.check({}, "2026-12-18", True)["flags"] == ["going concern"]
    assert dw.in_range({"price": 9, "limitPrice": 10}) is True
    assert dw.in_range({"price": 11, "limitPrice": 10}) is False
    assert dw.in_range({"price": 11}) is None


def test_invalidation_flags_distress_sale():
    from datetime import date
    import invalidation_monitor as im
    row = {"ticker": "X", "checks": [], "status": "未触发"}
    out = im.extra_checks(row, date(2026, 12, 20), recalls={}, mgmt=[], distress={"X": {"ticker": "X", "flags": ["revenue falling"]}})
    assert out["status"] == "需人工" and any(c["type"] == "濒危卖出" for c in out["checks"])


def test_pipeline_driven_only_for_drug_companies_with_falling_or_tiny_revenue():
    q = lambda e, v: {"start": e[:5] + "01-01" if False else None}
    facts = {"facts": {"us-gaap": {"Revenues": {"units": {"USD": [
        {"start": "2024-07-01", "end": "2024-09-30", "val": 100e6, "filed": "2024-11-01"},
        {"start": "2025-07-01", "end": "2025-09-30", "val": 40e6, "filed": "2025-11-01"}]}}}}}
    assert dw.pipeline_driven("Drug discovery", facts, "2025-12-31")
    assert not dw.pipeline_driven("Diagnostics", facts, "2025-12-31")
    assert dw.pipeline_driven("Drug developer", {}, "2025-12-31")
