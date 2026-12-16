import fund_13f_clone as fc


def test_simulate_rebalances_and_carries_stale_prices():
    cal = ["2020-01-01", "2020-01-02", "2020-01-03", "2020-01-04"]
    px = {"A": {"2020-01-01": 10.0, "2020-01-02": 20.0},              # stops trading after day 2
          "B": {d: 10.0 for d in cal}}
    p = fc.Prices(px)
    sim = fc.simulate([("2020-01-01", {"A": 1.0, "B": 1.0}), ("2020-01-03", {"B": 1.0})], p, cal)
    assert sim["nav"]["2020-01-02"] == 1.5 and sim["nav"]["2020-01-03"] == 1.5 and sim["nav"]["2020-01-04"] == 1.5
    assert round(sim["contrib"]["A"], 6) == 0.5


def test_metrics_drawdown_and_concentration():
    nav = {"2020-01-01": 1.0, "2021-01-01": 2.0, "2022-01-01": 1.0, "2023-01-01": 1.5}
    xbi = {d: 100.0 for d in nav}
    m = fc.metrics(nav, xbi)
    assert m["maxDrawdown"] == -0.5 and m["total"] == 0.5 and m["xbiCagr"] == 0.0
    c = fc.concentration({f"S{i}": v for i, v in enumerate([5, 1, 1, 1, 1, 1, 1, 1, 1, -3])})
    assert c["topShare"] == round(5 / 13, 3)


def test_composite_is_mean_of_daily_returns():
    cal = ["d1", "d2"]
    out = fc.composite([{"d1": 1.0, "d2": 1.2}, {"d1": 1.0, "d2": 0.9}], cal)
    assert round(out["d2"], 6) == 1.05
