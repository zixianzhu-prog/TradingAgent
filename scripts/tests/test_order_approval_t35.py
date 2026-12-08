import json
from datetime import date, datetime, timezone
from approve_order import append_decision, decision_for, expiry, read_approvals
from order_sheet import render
from paper_portfolio import build


def ticket(ticker='AAA'):
    return {'ticker': ticker, 'action': 'buy', 'limitPrice': 10, 'positionPct': .1, 'positionUsd': 10000, 'price': 9, 'priceDate': '2026-12-07', 'adv20Usd': 100000, 'nextEarnings': '2026-12-09'}


def test_append_and_expiry(tmp_path):
    path = tmp_path / 'approvals'
    p = {'generatedAt': '2026-12-07T20:00:00Z', 'tickets': [ticket()]}
    now = datetime(2026, 12, 7, 21, tzinfo=timezone.utc)
    append_decision(p, 'AAA', 'approve', 'Peter', '', path, now)
    first = path.read_bytes()
    append_decision(p, 'AAA', 'defer', 'Peter', '', path, now)
    assert path.read_bytes().startswith(first)
    assert len(read_approvals(path)) == 2
    assert expiry('2026-12-07') == date(2026, 12, 14)
    assert decision_for(read_approvals(path)[:1], ticket(), '2026-12-07', date(2026, 12, 15)) is None


def test_sheet_checks():
    p = {'generatedAt': '2026-12-07', 'tickets': [ticket()]}
    result = render(p, [], date(2026, 12, 7))
    assert '股数：1000' in result and '超过 5%' in result and '5 个交易日内有财报' in result


def test_approved_and_costs():
    a = ticket(); b = ticket('BBB')
    rows = [dict(a, date='2026-12-07'), dict(b, date='2026-12-07')]
    approvals = [dict(a, orderDate='2026-12-07', timestamp='2026-12-07T21:00:00+00:00', decision='approve', by='Peter')]
    prices = {t: [{'date': '2026-12-08', 'open': 10, 'close': 10}] for t in ['AAA', 'BBB', 'XBI']}
    result = build(rows, prices, approvals=approvals)
    trades = result['approved']['trades']
    assert {t['ticker'] for t in trades} == {'AAA'}
    assert abs(trades[0]['price'] - 10.0) < 1e-9   # open at the 10 limit: slippage cannot push a limit order above it
    assert trades[0]['commission'] == .00001
    assert result['approved']['cumulativeReturn'] < 0


def test_sheet_precision_earnings_and_small_turnover():
    from datetime import date
    payload = {'generatedAt': '2026-12-07', 'tickets': [{'ticker': 'A', 'action': 'buy', 'price': 10.123, 'limitPrice': 10.5, 'positionUsd': 105, 'adv20Usd': 2000000, 'nextEarnings': '2026-12-09'}]}
    result = render(payload, [], date(2026, 12, 7))
    assert '10.50 美元' in result and '10.12' in result
    assert '<0.01%' in result and '5 个交易日内有财报' in result


def test_volatility_reference_line():
    from order_sheet import vol_line
    acct = {'accountUsd': 100000}
    assert '可考虑减量' in vol_line({'vol60': 0.8}, 1000, 50, acct)       # cap 625 < 1000
    assert '范围内' in vol_line({'vol60': 0.3}, 1000, 50, acct)           # cap 1667
    assert '数据不足' in vol_line({}, 1000, 50, acct)
