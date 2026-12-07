import ticket_verification as v


def test_comparison_thresholds_and_zero():
    a = {'value': 100}
    assert v.compare(a, {'value': 101}, .01)['status'] == '通过'
    assert v.compare(a, {'value': 101.1}, .01)['status'] == '不通过'
    assert v.compare({'value': 0}, {'value': 1}, .05)['status'] == '无法核对'


def test_selection_dates_and_no_sec():
    class Fake:
        def yahoo(self, ticker): return ({'2026-01-01': 100, '2026-01-02': 105}, 1000)
        def stooq(self, ticker): return {'2026-01-01': 102}
        def sec(self, cik, agent): raise AssertionError('SEC must be skipped')
    tickets = [{'ticker': 'A', 'action': 'buy', 'price': 100, 'limitPrice': 100},
               {'ticker': 'B', 'action': 'wait', 'price': 119, 'limitPrice': 100},
               {'ticker': 'C', 'action': 'wait', 'price': 121, 'limitPrice': 100}]
    rows = v.verify(tickets, {}, {}, {'A': 1}, Fake())
    assert [r['ticker'] for r in rows] == ['A', 'B']
    assert rows[0]['checks']['收盘价']['status'] == '不通过'
    assert rows[0]['checks']['收盘价']['sourceA']['date'] == '2026-01-01'
    assert rows[0]['checks']['流通股数']['status'] == '无法核对'


def test_scenario_recalculates_from_assumptions():
    case = {'revenue_cagr': 0, 'terminal_multiple': 2, 'annual_share_dilution': 0}
    fin = {'shares': 10_000_000, 'scenario_model': {'horizon_years': 1, 'metric': 'sales', 'revenue_basis_m': 100, 'net_debt_assumption_m': 0, 'cases': {'base': case, 'bear': case}, 'safety_margin_policy': {'base_min_return': .25, 'bear_min_return': 0}}}
    assert v.model_limit(fin, None)[0] == 16


def test_sec_injection_and_cash():
    class Fake:
        def yahoo(self, ticker): return ({'2026-01-01': 10}, 110)
        def stooq(self, ticker): return {'2026-01-01': 10}
        def sec(self, cik, agent):
            assert agent == 'test-agent'
            return {'facts': {'dei': {'EntityCommonStockSharesOutstanding': {'units': {'shares': [{'val': 100, 'end': '2026-01-01', 'filed': '2026-01-02'}]}}}}}
    rows = v.verify([{'ticker': 'A', 'action': 'starter', 'limitPrice': 1}], {}, {}, {'A': 1}, Fake(), 'test-agent')
    assert rows[0]['checks']['流通股数']['status'] == '不通过'


def test_net_cash_uses_stored_debt():
    rn = {'cashM': 100, 'sharesM': 10, 'orderRange': {'method': 'net cash', 'debtM': 20}}
    assert v.model_limit(None, rn)[0] == 8
