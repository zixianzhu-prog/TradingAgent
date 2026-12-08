from datetime import date
import invalidation_monitor as monitor
import order_tickets

TODAY = date(2026, 12, 7)

def test_checks_and_manual_items():
    ticket = {'ticker': 'ABC', 'action': 'buy', 'price': 9, 'safetyFloor': 10, 'invalidation': ['Revenue growth falls below 15%', 'CEO loses confidence'], 'flipPoints': []}
    filings = [{'title': '8-K (5.02)', 'items': '5.02', 'date': '2026-12-01', 'url': 'https://www.sec.gov/example'}]
    financial = {'quarterYoY': .1, 'quarterEnd': '2026-09-30', 'filings': [{'form': '10-Q', 'url': 'https://www.sec.gov/q'}]}
    g = order_tickets.guidance_from_text('The company lowered full-year guidance for revenue.')
    result = monitor.check_ticket(ticket, filings, 'ok', {**g, 'url': 'https://www.sec.gov/ex'}, [{'listed': {'ticker': 'ABC'}, 'source': 'https://fda.gov', 'issued': '2025-01-01'}], True, financial, TODAY)
    assert result['status'] == '触发'
    assert {c['type'] for c in result['checks'] if c['status'] == '触发'} == {'安全底线', '全年指引', 'FDA 拒批信', '收入增速'}
    assert next(c for c in result['checks'] if c['type'] == '高管离职')['status'] == '需人工'
    assert any(c['detail'] == 'CEO loses confidence' for c in result['checks'])

def test_missing_sources_and_no_false_growth_match():
    ticket = {'ticker': 'ABC', 'action': 'starter', 'price': 11, 'safetyFloor': 10, 'invalidation': ['Software revenue growth falls below 15%'], 'flipPoints': []}
    data = monitor.build({'tickets': [ticket, {'ticker': 'X', 'action': 'wait'}]}, {}, {}, TODAY, lambda t, d: ([], 'unavailable'), lambda f: None)
    checks = data['tickets'][0]['checks']
    assert len(data['tickets']) == 1
    assert next(c for c in checks if c['type'] == '安全底线')['status'] == '未触发'
    # FDA recall and departure checks read local state files (scripts/fda_recalls.py, management_changes.py), not the fetchers here
    assert all(c['status'] == '需人工' for c in checks[1:] if c['type'] not in ('FDA 召回', '高管离任背景'))
