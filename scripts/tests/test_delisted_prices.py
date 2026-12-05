import json
import delisted_prices as dp


def test_sec_outcomes():
    def run(form, items, body=''):
        block = {'form': [form], 'filingDate': ['2024-03-01'], 'items': [items],
                 'accessionNumber': ['0000000001-24-000001'], 'primaryDocument': ['doc.htm']}
        def fetch(url, agent):
            if 'submissions/' in url:
                return json.dumps({'filings': {'recent': block}})
            return body
        return dp.outcome('1', 'test', fetch)
    acquired = run('8-K', '2.01', 'The merger was completed for $12.50 per share in cash.')
    assert acquired['kind'] == 'acquired' and acquired['price'] == 12.5
    bankrupt = run('8-K', '1.03')
    assert bankrupt['kind'] == 'bankrupt' and bankrupt['price'] == 0
    delisted = run('25', '')
    assert delisted['kind'] == 'delisted' and delisted['price'] is None
    assert run('8-K', '2.01', 'The merger will be completed for $12.50 per share in cash.')['kind'] == 'unknown'


def test_missing_baseline():
    snapshots = [{'as_of': '2022-06-30', 'companies': [{'ticker': 'A', 'cik': '1'}, {'ticker': 'B', 'cik': '2'}]}]
    assert dp.missing_companies(snapshots, {'A': {'2022-06-29': 10}}) == {'B': '2'}
