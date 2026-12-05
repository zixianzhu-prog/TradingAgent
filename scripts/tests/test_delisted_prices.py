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


def test_acquisition_documents_and_otc():
    filings = [
        {'form': '25', 'date': '2024-03-10', 'items': '', 'url': 'delist'},
        {'form': '8-K', 'date': '2024-03-01', 'items': '2.01', 'url': 'completion'},
        {'form': 'DEFM14A', 'date': '2024-02-01', 'items': '', 'url': 'proxy'},
    ]
    docs = {'completion': 'The merger was completed.',
            'proxy': 'Each holder receives $12.50 per share in cash.'}
    result = dp.classify(filings, docs.__getitem__)
    assert (result['kind'], result['price'], result['date'], result['source']) == ('acquired', 12.5, '2024-03-01', 'proxy')
    assert docs['proxy'] in result['note']
    docs['proxy'] = 'Each holder receives $12.50 per share in cash and shares of Parent stock.'
    result = dp.classify(filings, docs.__getitem__)
    assert result['kind'] == 'acquired' and result['price'] is None and '未折算' in result['note']
    docs['completion'] = 'The company moved its trading to the OTC market.'
    assert dp.classify(filings, docs.__getitem__)['kind'] == 'delisted'
    assert dp.validate_date({'date': '2016-01-01', 'source': 'x'}, '2021-06-30')['kind'] == 'unknown'
