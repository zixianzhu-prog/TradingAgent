import exit_rule_backtest as er


def series(vals, start=1):
    return {f"2024-{(i // 28) + 1:02d}-{(i % 28) + 1:02d}": v for i, v in enumerate(vals, start=0)}


def test_h1_sells_after_five_days_above_limit():
    s = series([10] * 3 + [13] * 130)
    x = series([100] * 133)
    out = er.replay(s, x, "2023-12-31", 12, [], True, False)
    assert out["why"] == "above limit" and out["sessions"] == 7
    assert er.replay(s, x, "2023-12-31", 12, [], False, False)["why"] == "held"


def test_h2_sells_after_risk_filing():
    s = series([10] * 60 + [5] * 80)
    x = series([100] * 140)
    days = sorted(s)
    out = er.replay(s, x, "2023-12-31", None, [days[30]], False, True)
    assert out["why"] == "risk" and out["excess"] == 0.0


def test_paired_p_detects_consistent_improvement():
    assert er.paired_p([0.1] * 20, [0.0] * 20) < 0.01
    assert er.paired_p([0.1, -0.1] * 10, [0.0] * 20) > 0.5
