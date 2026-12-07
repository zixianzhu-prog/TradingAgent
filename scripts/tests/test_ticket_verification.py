import ticket_verification as v


def test_comparison_thresholds_and_zero():
    a = {'value': 100}
    assert v.compare(a, {'value': 101}, .01)['status'] == '通过'
    assert v.compare(a, {'value': 101.1}, .01)['status'] == '不通过'
    assert v.compare({'value': 0}, {'value': 1}, .05)['status'] == '无法核对'


def test_selection_dates_and_no_sec():
    class Fake:
        def yahoo(self, ticker): return ({'2026-01-01': 100, '2026-01-02': 105}, 1000)
        def nasdaq(self, ticker): return {'2026-01-01': 102}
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
        def nasdaq(self, ticker): return {'2026-01-01': 10}
        def sec(self, cik, agent):
            assert agent == 'test-agent'
            return {'facts': {'dei': {'EntityCommonStockSharesOutstanding': {'units': {'shares': [{'val': 100, 'end': '2026-01-01', 'filed': '2026-01-02'}]}}}}}
    rows = v.verify([{'ticker': 'A', 'action': 'starter', 'limitPrice': 1}], {}, {}, {'A': 1}, Fake(), 'test-agent')
    assert rows[0]['checks']['流通股数']['status'] == '不通过'


def test_net_cash_uses_stored_debt():
    rn = {'cashM': 100, 'sharesM': 10, 'orderRange': {'method': 'net cash', 'debtM': 20}}
    assert v.model_limit(None, rn)[0] == 8


def fact(value, end='2026-09-30', start=None, form='10-Q'):
    row = {'val': value, 'end': end, 'filed': '2026-11-01', 'form': form}
    if start: row['start'] = start
    return row


def test_cash_components_and_equity():
    def tag(v): return {'units': {'USD': [fact(v * 1e6)]}}
    facts = {'facts': {'us-gaap': {'CashAndCashEquivalentsAtCarryingValue': tag(590.5), 'RestrictedCashCurrent': tag(4.8)}, 'custom': {'MarketableEquitySecuritiesCurrent': tag(46.9), 'MarketableEquitySecuritiesNoncurrent': tag(212.3)}}}
    total, end, parts, equity = v.sec_cash(facts)
    assert abs(total - 854.5) < .01 and end == '2026-09-30'
    assert len(parts) == 4 and abs(equity - 259.2) < .01


def test_share_fallbacks():
    for tag in ('CommonStockSharesOutstanding', 'WeightedAverageNumberOfSharesOutstandingBasic'):
        item = fact(123, start='2026-07-01' if tag.startswith('Weighted') else None)
        value, _, name = v.sec_shares({'facts': {'us-gaap': {tag: {'units': {'shares': [item]}}}}})
        assert value == 123 and tag in name


def test_revenue_forward_and_foreign():
    values = [fact(100e6, '2025-12-31', '2025-01-01', '10-K'), fact(30e6, '2026-03-31', '2026-01-01'), fact(25e6, '2025-03-31', '2025-01-01')]
    facts = {'facts': {'us-gaap': {'Revenues': {'units': {'USD': values}}}}}
    assert v.revenue_check(facts, 110, 'model')['status'] == '通过'
    assert '前瞻' in v.revenue_check(facts, 110, 'model')['note']
    assert v.revenue_check(facts, 90, 'model')['status'] == '不通过'
    assert v.revenue_check(facts, 133, 'model')['status'] == '不通过'
    foreign = {'facts': {'us-gaap': {'Revenues': {'units': {'USD': [fact(100e6, '2025-12-31', '2025-01-01', '20-F')]}}}}}
    result = v.revenue_check(foreign, 200, 'model')
    assert result['status'] == '无法核对' and '2025-12-31' in result['note']


def test_nasdaq_parser_and_agent(monkeypatch):
    def request(url, agent):
        assert 'api.nasdaq.com' in url and agent == v.WEB_AGENT
        return '{"data":{"tradesTable":{"rows":[{"date":"12/01/2026","close":"$12.34"}]}}}'
    monkeypatch.setattr(v, 'request', request)
    assert v.Providers().nasdaq('TEM') == {'2026-12-01': 12.34}


def test_compare_guards_dates_staleness_and_units():
    import ticket_verification as tv
    from datetime import date, timedelta
    tv.TODAY = date.today()
    recent = (date.today() - timedelta(days=60)).isoformat()
    older = (date.today() - timedelta(days=250)).isoformat()
    assert tv.compare({'value': 100, 'date': older}, {'value': 130, 'date': recent}, .05)['status'] == '无法核对'
    assert tv.compare({'value': 100, 'date': older}, {'value': 130}, .05)['status'] == '无法核对'
    assert tv.compare({'value': 181311, 'date': recent}, {'value': 194917240}, .05)['status'] == '无法核对'
    assert tv.compare({'value': 100, 'date': recent}, {'value': 120, 'date': recent}, .05)['status'] == '不通过'
    tv.TODAY = None


def test_revenue_equal_to_quarter_annualized_passes(monkeypatch):
    import ticket_verification as tv
    monkeypatch.setattr(tv, 'ttm_revenue', lambda facts: (425.8, '2026-09-30'))
    monkeypatch.setattr(tv.scs, 'revenue_profile', lambda facts: {'quarterM': 94.9, 'quarterEnd': '2026-09-30', 'fiscalYearEnd': None})
    r = tv.revenue_check({'facts': {}}, 379.6, 'model')
    assert r['status'] == '通过' and '最近一季' in r['note']
