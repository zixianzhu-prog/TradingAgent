import rnpv_monte_carlo as mc


def test_simulation_is_deterministic_and_ordered():
    c = {"ticker": "AAA", "phase": 2, "cashM": 50.0, "sharesM": 10.0, "burnPerYearM": 10.0, "price": 4.0,
         "peakSalesM": {"bear": 100.0, "base": 400.0, "bull": 900.0}, "economics": {"type": "self-commercialized"}}
    a = mc.simulate(c, 0.067, draws=500)
    b = mc.simulate(c, 0.067, draws=500)
    assert a == b and a["p10"] <= a["p50"] <= a["p90"]
    assert a["oddsRange"] == [0.067, round(mc.rv.approval_odds(2), 3)]
    higher = mc.simulate(dict(c, price=0.01), None, draws=500)
    assert higher["probAbovePrice"] == 1.0
    assert mc.simulate(dict(c, phase=None), None) is None
