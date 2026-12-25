import build_financial_scenarios as bfs
import calibrate_growth as cg


def _facts(quarters):
    rows = [{"start": s, "end": e, "val": v, "filed": "2026-11-05", "form": "10-Q"} for s, e, v in quarters]
    return {"facts": {"us-gaap": {"Revenues": {"units": {"USD": rows}}}}}


def test_trailing_revenue_sums_four_quarters():
    q = [("2025-10-01", "2025-12-31", 10e6), ("2026-01-01", "2026-03-31", 20e6),
         ("2026-04-01", "2026-06-30", 30e6), ("2026-07-01", "2026-09-30", 40e6)]
    out = cg.trailing_revenue(_facts(q), {})
    assert out == {"ttm_revenue_m": 100.0, "ttm_period_end": "2026-09-30"}


def test_trailing_revenue_missing_is_empty():
    assert cg.trailing_revenue({}, {}) == {}


def test_scenario_uses_ttm_before_guidance():
    row = {"ticker": "X", "price": 10, "shares": 100_000_000, "quarterly_revenue_m": 40,
           "full_year_revenue_guide_m": 180, "net_debt_m": 0, "cash_and_securities_m": 50,
           "quarterly_operating_cash_flow_m": 1,
           "data_freshness": "current", "revenue_growth_pct": 10}
    out = bfs.analyze(row, growth={"ttm_revenue_m": 100.0, "ttm_period_end": "2026-09-30"})
    assert out["annualized_revenue_basis_m"] == 100.0
    assert "TTM" in out["revenue_basis_type"]
    assert bfs.analyze(row)["annualized_revenue_basis_m"] == 180
