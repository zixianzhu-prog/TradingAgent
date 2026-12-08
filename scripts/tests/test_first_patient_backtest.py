import first_patient_backtest as fp


def test_phase_nearest_and_unknown():
    assert fp.phase_for(["Phase 3 was completed. In the Phase 1/2 trial the first patient was dosed."]) == "1/2"
    assert fp.phase_for(["The first subject was dosed in a Phase III study."]) == "3"
    assert fp.phase_for(["The first patient was dosed."]) == "unknown"
    assert fp.matched_sentences("<p>The first patient was dosed in Phase 2.</p><p>Other news.</p>") == ["The first patient was dosed in Phase 2."]


def test_market_cap_as_of_and_groups():
    facts = {"facts": {"dei": {"EntityCommonStockSharesOutstanding": {"units": {"shares": [
        {"end": "2021-01-01", "filed": "2021-02-01", "val": 100000000},
        {"end": "2021-03-01", "filed": "2021-04-01", "val": 999999999}]}}}}}
    cap = fp.market_cap(facts, "2021-03-10", {"2021-03-09": 5, "2021-03-10": 8})
    assert cap == 500000000
    assert [fp.cap_group(x) for x in (299999999, 300000000, 1000000000, 1000000001, None)] == ["<3亿", "3–10亿", "3–10亿", ">10亿", "unknown"]
    assert fp.market_cap({}, "2021-03-10", {}) is None
    assert '样本不足' in '\n'.join(fp.group_table([{"phase": "1", "252": .1}], "phase", ["1"]))


def test_filing_reads_primary_and_exhibit_and_caches_only_matches():
    base = 'https://www.sec.gov/Archives/edgar/data/1/0001/'
    rows = ''.join(f'<tr><td>1</td><td>doc</td><td><a href="{base}{name}">{name}</a></td><td>{kind}</td></tr>' for name, kind in [('main.htm', '8-K'), ('ex.htm', 'EX-99.1')])
    data = {base+'index.json': {'directory': {'item': [{'name': 'main.htm'}, {'name': 'ex.htm'}]}}, base+'00-01-index.html': rows, base+'main.htm': 'Nothing here.', base+'ex.htm': 'The first patient was dosed in Phase 2.'}
    def fetch(url, agent, json_response=False):
        return data[url]
    cache = {}
    result = fp.confirm([{'id': '00-01:ex.htm', 'cik': 1, 'ticker': 'ABC', 'filed': '2021-01-01'}], 'test', cache, fetch)
    assert result[0]['phase'] == '2'
    assert len(next(iter(cache.values()))['documents']) == 1
