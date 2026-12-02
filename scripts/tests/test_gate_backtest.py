import json
import pytest
import gate_backtest as g


def test_historical_filings_includes_archives_and_excludes_future():
    def fetch(url, agent):
        if 'CIK' in url:
            return {'filings': {'recent': {'form': ['10-K', '10-Q'], 'filingDate': ['2024-01-01', '2023-06-01'], 'accessionNumber': ['1', '2'], 'primaryDocument': ['a', 'b']}, 'files': [{'name': 'old.json', 'filingFrom': '2020-01-01'}]}}
        return {'form': ['10-K', '10-Q'], 'filingDate': ['2022-03-01', '2022-04-01'], 'accessionNumber': ['3', '4'], 'primaryDocument': ['c', 'd']}
    rows = g.historical_filings('123', '2022-06-30', fetch)
    assert [(r['form'], r['filed']) for r in rows] == [('10-K', '2022-03-01'), ('10-Q', '2022-04-01')]
    assert rows[0]['url'].endswith('/123/3/c')


def test_save_gates_preserves_other_companies(tmp_path, monkeypatch):
    monkeypatch.setattr(g, 'DIR', tmp_path)
    p = g.snapshot_path('2022-06-30')
    p.write_text(json.dumps({'companies': [{'ticker': 'ABC'}, {'ticker': 'XYZ'}]}))
    g.save_gates('2022-06-30', 'abc', {'decision': 'watch'})
    assert g.load_snapshot('2022-06-30')['companies'] == [{'ticker': 'ABC', 'gates': {'decision': 'watch'}}, {'ticker': 'XYZ'}]
    with pytest.raises(ValueError): g.save_gates('2022-06-30', 'NO', {})


def test_evaluation_delisting_and_small_sample():
    snapshot = {'as_of': '2021-06-30', 'companies': [{'ticker': 'A', 'gates': {'decision': 'research-ready'}, 'later_delisted': True}, {'ticker': 'B', 'gates': {'decision': 'watch'}, 'later_delisted': None}]}
    prices = {'XBI': {'2021-06-30': 100, '2022-06-30': 90}, 'A': {'2021-06-30': 10, '2022-02-01': 4}, 'B': {'2021-06-30': 5, '2022-02-01': 2}}
    result = g.evaluate(snapshot, prices)['1']
    assert result['research-ready']['samples'][0]['excess'] == pytest.approx(-0.5)
    assert result['research-ready']['samples'][0]['delisted']
    assert result['research-ready']['status'] == '样本不足'
    assert 'hit_rate' not in result['research-ready']
    assert result['watch']['sample_size'] == 0
