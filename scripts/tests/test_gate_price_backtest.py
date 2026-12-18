import gate_price_backtest as gp


def fact(start, end, val, filed, form="10-Q"):
    return {"start": start, "end": end, "val": val, "filed": filed, "form": form, "accn": filed}


def facts(revenue, shares=None, weighted=None, cash=None, debt=None):
    g = {"Revenues": {"units": {"USD": revenue}}}
    if weighted:
        g["WeightedAverageNumberOfSharesOutstandingBasic"] = {"units": {"shares": weighted}}
    if cash:
        g["CashAndCashEquivalentsAtCarryingValue"] = {"units": {"USD": cash}}
    if debt:
        g["LongTermDebt"] = {"units": {"USD": debt}}
    out = {"facts": {"us-gaap": g}}
    if shares:
        out["facts"]["dei"] = {"EntityCommonStockSharesOutstanding": {"units": {"shares": shares}}}
    return out


def test_q4_is_year_less_nine_months_and_later_filings_are_ignored():
    rev = [fact("2021-01-01", "2021-12-31", 400, "2022-02-20", "10-K"), fact("2022-01-01", "2022-12-31", 500, "2023-02-20", "10-K"),
           fact("2022-01-01", "2022-09-30", 360, "2022-11-05"), fact("2021-10-01", "2021-12-31", 100, "2022-02-20", "10-K"),
           fact("2023-01-01", "2023-03-31", 999, "2023-07-15")]
    b = gp.revenue_basis(facts(rev), "2023-06-30")
    assert b["basisPeriod"] == "2022-12-31" and b["basis"] == 140 * 4
    assert round(b["quarterYoy"], 2) == 0.40 and round(b["fiscalYoy"], 2) == 0.25 and b["start"] == b["fiscalYoy"]


def test_weighted_shares_when_no_cover_total():
    w = [fact("2022-01-01", "2022-03-31", 10, "2022-05-01"), fact("2022-04-01", "2022-06-30", 12, "2022-08-01")]
    assert gp.cover_shares(facts([], weighted=w), "2022-07-01") == [("2022-05-01", 10)]


def test_dilution_adjusts_old_shares_for_splits():
    shares = [("2020-01-01", 100.0), ("2022-01-01", 60.0)]
    rate, _ = gp.dilution(shares, {"2021-06-01": 0.5})  # 1-for-2 reverse split: 100 -> 50, then 50 -> 60 in two years
    assert 0.09 < rate < 0.10
    assert gp.dilution([("2020-01-01", 100.0), ("2022-01-01", 400.0)], {})[0] == 0.25  # capped
    assert gp.dilution([("2022-01-01", 50.0)], {})[0] == 0.03


def test_limit_check_net_cash_and_scenario():
    assert gp.limit_check({"basis": 5e6, "start": 0.1}, {"netDebt": -100e6}, 80e6, 8, 0.03)["inRange"] is True
    assert gp.limit_check(None, {"netDebt": -100e6}, 120e6, 8, 0.03)["inRange"] is False
    cheap = gp.limit_check({"basis": 100e6, "start": 0.2}, {"netDebt": 0}, 200e6, 8, 0.0)
    rich = gp.limit_check({"basis": 100e6, "start": 0.2}, {"netDebt": 0}, 5e9, 8, 0.0)
    assert cheap["inRange"] is True and rich["inRange"] is False and cheap["upperEquity"] == rich["upperEquity"]
    assert gp.limit_check({"basis": 100e6, "start": None}, None, 1e9, 8, 0.0)["status"] == "no-growth"


def test_cheapest_third_per_date():
    rows = [{"visible": d, "method": "scenario", "revenueBasis": 100, "marketCap": cap, "ticker": f"{d}{cap}"}
            for d in ("2020-06-30", "2021-06-30") for cap in (100, 200, 300, 400, 500, 600)]
    rows.append({"visible": "2020-06-30", "method": "net cash", "revenueBasis": 1, "marketCap": 1, "ticker": "CASH"})
    picked = gp.cheapest_third(rows)
    assert sorted((r["visible"], r["marketCap"]) for r in picked) == [("2020-06-30", 100), ("2020-06-30", 200), ("2021-06-30", 100), ("2021-06-30", 200)]


def test_peer_multiple_uses_only_values_known_on_the_date():
    m = {"2019": {"median": 4.1}, "2020": {"median": 8.4}}
    assert gp.peer_multiple(m, "2020-03-31") == 4.1   # June 2020 not yet known
    assert gp.peer_multiple(m, "2020-06-30") == 8.4
    assert gp.peer_multiple(m, "2019-03-31") == 4.1   # no earlier year: the earliest
    assert gp.peer_multiple(m, "2025-12-31") == 8.4


def test_v2_industry_and_one_off_quarter():
    assert gp.industry_v2(6324) == "Healthcare Support Services"
    assert gp.industry_v2(8071) == "Healthcare Products" and gp.industry_v2(8062) == "Hospitals/Healthcare Facilities"
    assert gp.industry_v2(2836) == "Drugs (Biotechnology)" and gp.industry_v2(7372) == "Heathcare Information and Technology"
    basis = {"basis": 400, "ttm": 160, "spike": True, "fiscalYoy": 0.1, "start": 1.5}
    b2, base, bear, ind = gp.v2_inputs(basis, 6324, 8.0)
    assert b2["basis"] == 160 and b2["start"] == 0.1 and ind == "Healthcare Support Services"
    assert base == 0.37 and abs(bear - 0.2775) < 1e-9
    b2, base, bear, _ = gp.v2_inputs({**basis, "spike": False}, 7372, 8.0)
    assert b2["basis"] == 400 and base == 8.0 and bear == 4.7


def test_spike_flag_on_one_off_quarter():
    q = [("2022-01-01", "2022-03-31", 10), ("2022-04-01", "2022-06-30", 11), ("2022-07-01", "2022-09-30", 12), ("2022-10-01", "2022-12-31", 90)]
    rev = [fact(s, e, v, "2023-02-10") for s, e, v in q]
    b = gp.revenue_basis(facts(rev), "2023-03-01")
    assert b["spike"] is True and b["ttm"] == 123 and b["basis"] == 360


def test_net_debt_v3_counts_securities_outside_short_term():
    import gate_price_backtest as g
    facts = {"facts": {"us-gaap": {
        "CashAndCashEquivalentsAtCarryingValue": {"units": {"USD": [{"end": "2024-12-31", "val": 30e6, "filed": "2025-02-01"}]}},
        "AvailableForSaleSecuritiesDebtSecurities": {"units": {"USD": [{"end": "2024-12-31", "val": 200e6, "filed": "2025-02-01"}]}}}}}
    assert g.net_debt(facts, "2025-03-31")["netDebt"] == -30e6
    assert g.net_debt_v3(facts, "2025-03-31")["netDebt"] == -230e6
