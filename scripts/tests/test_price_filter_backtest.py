import price_filter_backtest as pf


def test_sentence_hit_needs_both_phrases_in_one_sentence():
    assert pf.sentence_hit("These conditions raise substantial doubt about our ability to continue as a going concern.")
    assert not pf.sentence_hit("There is substantial doubt. Our going concern basis is used.")


def facts(ocf, start, end, cash_end="2023-12-31"):
    return {"facts": {"us-gaap": {
        "NetCashProvidedByUsedInOperatingActivities": {"units": {"USD": [{"start": start, "end": end, "val": ocf, "filed": "2024-02-01"}]}},
        "CashAndCashEquivalentsAtCarryingValue": {"units": {"USD": [{"end": cash_end, "val": 60e6, "filed": "2024-02-01"}]}}}}}


def test_runway_months_from_latest_outflow():
    f = facts(-120e6, "2023-01-01", "2023-12-31")
    nd = pf.gp.net_debt(f, "2024-03-31")
    assert round(pf.runway_months(f, "2024-03-31", nd)) == 6
    f2 = facts(50e6, "2023-01-01", "2023-12-31")
    assert pf.runway_months(f2, "2024-03-31", pf.gp.net_debt(f2, "2024-03-31")) is None


def test_momentum_falling_needs_both_conditions():
    days = [f"2023-{m:02d}-{d:02d}" for m in range(1, 13) for d in range(1, 29)][:260]
    falling = {d: 100 - i * 0.3 for i, d in enumerate(days)}
    flat = {d: 100.0 for d in days}
    assert pf.momentum(falling, flat, days[-1])["falling"]
    assert not pf.momentum(flat, flat, days[-1])["falling"]


def test_flags_far_below_limit_and_departure():
    row = {"gap": -0.8}
    out = pf.flags(row, {}, False, None, True, "2024-03-31")
    assert "far below limit" in out and "high-risk departure" in out
    assert pf.departures([{"ticker": "X", "filed": "2024-01-10", "score": 3}], "X", "2024-03-31")
    assert not pf.departures([{"ticker": "X", "filed": "2023-01-10", "score": 3}], "X", "2024-03-31")
