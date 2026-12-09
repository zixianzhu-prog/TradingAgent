import valuation_crosscheck as vc


def test_implied_growth_inverts_the_limit():
    # limit at 10% growth, 8x, 100M revenue, 10M shares, no debt, no dilution
    rev5 = 100 * 1.10 ** 5
    limit = vc.limit_at(8.0, rev5, 0.0, 1.0, 10.0, 5)
    g = vc.implied_growth(limit, 10.0, 0.0, 1.0, 8.0, 100.0, 5)
    assert abs(g - 0.10) < 1e-9
    assert vc.implied_growth(limit * 0.5, 10.0, 0.0, 1.0, 8.0, 100.0, 5) < 0.10     # a lower price needs less growth
    assert vc.limit_at(4.0, rev5, 0.0, 1.0, 10.0, 5) == limit / 2
