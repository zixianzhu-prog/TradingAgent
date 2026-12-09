import sizing_backtest as sb


def test_ticket_weights_halve_on_bad_day_and_cap_small_caps():
    rows = [{"worstDay": -0.05, "marketCapM": 5000, "vol": 0.5}, {"worstDay": -0.25, "marketCapM": 5000, "vol": 0.5},
            {"worstDay": -0.05, "marketCapM": 400, "vol": 1.0}]
    w = sb.weights(rows)
    assert w["现在的仓位规则"] == [0.01, 0.005, 0.005]
    assert w["按波动率反比"] == [2.0, 2.0, 1.0] and w["等权"] == [1.0, 1.0, 1.0]


def test_risk_inputs_need_enough_history():
    series = {f"2020-01-{d:02d}": 100.0 for d in range(1, 30)}
    assert sb.risk_inputs(series, "2020-02-01") == (None, None)
