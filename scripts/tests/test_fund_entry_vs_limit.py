from fund_entry_vs_limit import build, choose_limit


def test_history_and_fallback():
    picks = [dict(ticker='A', visible=d, status='ok', upperEquity=100, marketCap=200, priceDate=d) for d in ('2020-01-01', '2020-04-01')]
    assert choose_limit('A', '2020-03-31', picks, {'A': {'2020-01-01': 10}}, {'A': 8}) == (5, '2020-01-01', '历史限价（v1）')
    assert choose_limit('B', '2020-03-31', picks, {}, {'B': 8}) == (8, None, '用今天的限价，仅参考')


def test_ratio_and_groups():
    cards = [{'ticker': 'A', 'funds': [{'fund': 'F', 'entryPeriod': '2020-03-31', 'entryPrice': 12, 'sinceEntryVsXbi': .2}]}]
    data = build(cards, [], {}, [{'ticker': 'A', 'limitPrice': 10}])
    assert data['rows'][0]['ratio'] == 1.2
    assert data['groups']['高于限价']['medianExcess'] == .2
