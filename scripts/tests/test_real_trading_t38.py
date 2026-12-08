import json
from datetime import date
import pytest
from approve_order import expiry
from order_sheet import render
from pretrade_check import check
from record_fill import append_fill, read_fills
from real_portfolio import build

DAY = date(2026, 12, 7)
TICKET = {'ticker':'TEM','action':'buy','limitPrice':100,'safetyFloor':50,'positionPct':.01,'positionUsd':1000,'sector':'health','nextEarnings':'2026-12-09'}
PAYLOAD = {'generatedAt': '2026-12-07T00:00:00Z', 'tickets':[TICKET]}
APPROVAL = {'ticker':'TEM','action':'buy','limitPrice':100,'positionPct':.01,'positionUsd':1000,'orderDate':'2026-12-07','decision':'approve','timestamp':'2026-12-07T12:00:00+00:00','by':'Peter'}
MONITOR = {'asOf':'2026-12-07','tickets':[{'ticker':'TEM','checks':[{'type':'全年指引','status':'未触发'}]}]}
ACCOUNT = {'accountUsd':100000,'singleStockMaxPct':.05,'totalPositionMaxPct':.5,'sectorMaxPct':.25,'dailyNewPositionMaxPct':.05}
QUOTES = {'yfinance':{'price':90,'previousClose':90},'nasdaq':{'price':90,'previousClose':90}}


def run(**overrides):
    args = dict(ticket=TICKET, payload=PAYLOAD, approvals=[APPROVAL], monitor=MONITOR, account=ACCOUNT, fills=[], quotes=QUOTES, holding_prices={}, today=DAY)
    args.update(overrides)
    return check(**args)


def test_order_sheet_account():
    assert '股数：20' in render(PAYLOAD, [], today=DAY, account={'accountUsd':200000})
    assert '股数：10' in render(PAYLOAD, [], today=DAY)


def test_append_only_and_fifo(tmp_path):
    path = tmp_path/'fills.jsonl'
    append_fill('TEM','buy',10,10,'2026-12-07','Peter',path, 'health')
    before = path.read_text()
    append_fill('TEM','buy',10,20,'2026-12-07','Peter',path, 'health')
    append_fill('TEM','sell',15,30,'2026-12-08','Peter',path)
    assert path.read_text().startswith(before)
    result = build(read_fills(path), {'TEM':25},100000)
    assert result['realizedPnl'] == 250
    assert result['holdings'][0]['cost'] == 100
    assert result['holdings'][0]['unrealizedPnl'] == 25
    with pytest.raises(ValueError): append_fill('TEM','sell',6,30,'2026-12-08','Peter',path)


def test_comparisons():
    fills = [{'ticker':'TEM','side':'buy','shares':1,'price':10,'date':'2026-12-07'}]
    result = build(fills, {'TEM':20},100, [{'date':'2026-12-07','close':100},{'date':'2026-12-08','close':110}], {'approved':{'daily':[{'date':'2026-12-07','nav':1},{'date':'2026-12-08','nav':1.2}]}})
    assert result['return'] == .1
    assert result['xbiReturn'] == pytest.approx(.1)
    assert result['approvedPaperReturn'] == pytest.approx(.2)


def test_pretrade_success_warnings_and_approval():
    result = run()
    assert result['decision'] == '可以下单' and any('财报' in x for x in result['warnings'])
    assert run(approvals=[])['decision'] == '不要下单'
    assert run(today=date(2026,12,16))['decision'] == '不要下单'
    assert run(monitor={})['decision'] == '不要下单'


def test_quotes_floor_volatility_and_invalidation():
    assert run(quotes={})['decision'] == '不要下单'
    assert run(quotes={k:{'price':101,'previousClose':100} for k in QUOTES})['decision'] == '不要下单'
    assert run(quotes={k:{'price':90,'previousClose':100} for k in QUOTES})['decision'] == '不要下单'
    result = run(quotes={k:{'price':49,'previousClose':49} for k in QUOTES})
    assert result['decision'] == '不要下单' and any('试探仓' in x for x in result['warnings'])
    mon = {'asOf':'2026-12-07','tickets':[{'ticker':'TEM','checks':[{'type':'全年指引','status':'触发'}]}]}
    assert run(monitor=mon)['decision'] == '不要下单'


@pytest.mark.parametrize('key', ['singleStockMaxPct','totalPositionMaxPct','sectorMaxPct','dailyNewPositionMaxPct'])
def test_caps(key):
    account = dict(ACCOUNT, **{key:.001})
    assert run(account=account)['decision'] == '不要下单'


def test_same_period_real_return():
    from real_portfolio import comparable_return
    fills = [{'ticker':'TEM','side':'buy','shares':10,'price':10,'date':'2026-12-07'}]
    history = {'TEM':[{'date':'2026-12-07','close':10},{'date':'2026-12-08','close':12}]}
    assert comparable_return(fills, history, 1000, '2026-12-07', '2026-12-08') == pytest.approx(.02)
    assert comparable_return(fills, {}, 1000, '2026-12-07', '2026-12-08') is None



def test_default_sector_from_candidate_filter(tmp_path):
    import json, record_fill
    (tmp_path / 'state').mkdir()
    (tmp_path / 'state/candidate-filter.json').write_text(json.dumps({'companies': {'TEM': {'ticker': 'TEM', 'segment': 'Diagnostics'}}}))
    assert record_fill.default_sector('tem', tmp_path) == 'Diagnostics'
    assert record_fill.default_sector('XYZ', tmp_path) is None


def test_holding_action_rules():
    import real_portfolio as rp
    h = {'ticker': 'AAA', 'close': 10.0, 'marketValue': 300.0}
    t = {'action': 'buy', 'positionPct': 0.01, 'limitPrice': 12.0, 'safetyFloor': 8.0, 'trimAbove': 30.0}
    assert rp.holding_action(h, None, None, 100000).startswith('卖出')
    assert rp.holding_action(h, t, {'checks': [{'type': '全年指引', 'status': '触发'}]}, 100000).startswith('认错复核')
    assert rp.holding_action(dict(h, close=31.0), t, None, 100000).startswith('考虑减仓')
    assert rp.holding_action(h, dict(t, action='wait'), None, 100000, streak=2).startswith('持有，不加仓')
    assert rp.holding_action(h, dict(t, action='wait'), None, 100000, streak=6).startswith('卖出')
    assert rp.holding_action(dict(h, close=7.0), t, None, 100000).startswith('持有，不加仓（跌破')
    assert rp.holding_action(h, t, None, 100000).startswith('可加仓')
    assert rp.holding_action(dict(h, marketValue=900.0), t, None, 100000) == '持有'
    ledger = [{'date': '2026-12-0%d' % d, 'ticker': 'AAA', 'action': a} for d, a in ((1, 'buy'), (2, 'wait'), (3, 'wait'))]
    assert rp.wait_streak(ledger, 'AAA') == 2


def test_wait_past_grace_beats_trim_and_gap_days_end_the_hold():
    import real_portfolio as rp
    t = {'action': 'wait', 'positionPct': 0.01, 'limitPrice': 12.0, 'trimAbove': 100.0}
    assert rp.holding_action({'close': 120.0, 'marketValue': 1.0}, t, {}, 100000, 6).startswith('卖出')
    ledger = [{'date': '2026-12-01', 'ticker': 'A', 'action': 'buy'}, {'date': '2026-12-02', 'ticker': 'B', 'action': 'buy'},
              {'date': '2026-12-03', 'ticker': 'A', 'action': 'wait'}]
    assert rp.wait_streak(ledger, 'A') > rp.WAIT_GRACE
