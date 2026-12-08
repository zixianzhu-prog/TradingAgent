from new_company_funding import build, render


def test_matching_and_deduplication():
    works = {'works': [{'title': 'Paper', 'doi': 'https://example.org/paper', 'authors': [{'name': 'Jane Doe'}], 'themeRelevance': ['gene editing', 'gene']}]}
    filings = {'filings': [
        {'company': 'Gene Editing Inc', 'cik': '1', 'sold': 100, 'url': 'https://example.org/1', 'relatedPersons': [{'name': 'Jane Q. Doe', 'relationships': ['Director']}]},
        {'company': 'Gene Editing Inc', 'cik': '1', 'sold': 80, 'url': 'https://example.org/2'},
        {'company': 'AI Health', 'cik': '2', 'sold': 50, 'url': 'https://example.org/3'},
        {'company': 'Gene company', 'cik': '3', 'sold': 10, 'url': 'https://example.org/4'},
        {'company': 'AI listed', 'ticker': 'A', 'sold': 1000},
    ]}
    result = build(filings, works)
    assert result['summary']['frontierCompanies'] == 1
    assert result['summary']['frontierSold'] == 100
    assert result['summary']['aiNameOnlyCompanies'] == 1
    assert {m['type'] for m in result['companies'][0]['matches']} == {'author', 'technology'}
    assert '需人工确认' in render(result)
    assert 'Paper' in render(result)


def test_names_require_full_first_and_last_and_no_full_middle_guess():
    from new_company_funding import name_parts
    assert name_parts('Jane Q. Doe') == name_parts('jane doe')
    assert name_parts('J. Doe') is None
    assert name_parts('Jane Mary Doe') != name_parts('Jane Doe')


def test_tracked_core_person_in_a_new_form_d():
    import new_company_funding as ncf
    radar = {'filings': [{'company': 'Newco Bio, Inc.', 'cik': '9', 'url': 'u', 'sold': 10, 'offering': 20, 'firstSale': None,
                          'relatedPersons': [{'name': 'Eric Lefkofsky', 'relationships': ['Director']}]}]}
    people = {'companies': {'TEM': {'company': 'Tempus AI', 'people': [{'name': 'Eric P Lefkofsky', 'title': 'CEO', 'founder': True}]}}}
    data = ncf.build(radar, {'works': []}, people)
    m = data['companies'][0]['matches'][0]
    assert m['type'] == 'tracked_person' and m['ticker'] == 'TEM' and m['candidate']
    assert data['summary']['trackedPeopleCompanies'] == 1 and '核心人物' in ncf.render(data)
    assert ncf.build(radar, {'works': []}, {'companies': {}})['companies'] == []


def test_openalex_cache_and_scientist_matching():
    import new_company_funding as n
    radar = {'filings': [{'company': 'Acme Labs', 'cik': '1', 'sold': 12, 'url': 'form', 'relatedPersons': [{'name': 'Jane Doe', 'relationships': ['Director']}]}]}
    calls = []
    def get(endpoint, params):
        calls.append((endpoint, params))
        if endpoint == 'authors':
            return {'results': [{'id': 'https://openalex.org/A1', 'display_name': 'Jane Doe', 'works_count': 5}, {'id': 'https://openalex.org/A2', 'display_name': 'Jane Doe', 'works_count': 8}, {'id': 'https://openalex.org/A3', 'display_name': 'Janet Doe', 'works_count': 20}, {'id': 'https://openalex.org/A4', 'display_name': 'Jane Doe', 'works_count': 4}], 'meta': {'count': 4}}
        return {'results': [{'display_name': 'Study', 'id': 'https://openalex.org/W1', 'cited_by_count': 4, 'topics': [{'display_name': 'Cancer biology'}]}], 'meta': {'count': 1}}
    cache = {}
    assert n.fetch_people(radar, cache, get, 2026) == []
    assert len(calls) == 3
    n.fetch_people(radar, cache, get, 2026)
    assert len(calls) == 3
    data = n.build(radar, {'works': []}, person_cache=cache)
    assert data['summary']['scientistCompanies'] == 1
    assert len(data['companies'][0]['matches']) == 2
    assert 'Jane Doe' in n.render(data)
    assert '2022-01-01' in calls[1][1]['filter']


def test_openalex_institution_and_failed_query_retry():
    import new_company_funding as n
    filing = {'company': 'Acme Labs Inc', 'relatedPersons': [{'name': 'Jane Doe', 'relationships': ['Executive Officer']}]}
    cache = {'jane doe': {'authors': [{'author': {'display_name': 'Jane Doe', 'id': 'a', 'works_count': 5, 'affiliations': [{'institution': {'display_name': 'Acme Research'}}]}, 'works': [], 'recentWorksCount': 0}]}}
    assert len(n.scientist_matches(filing, cache)) == 1
    filing['company'] = 'Other Labs'
    assert not n.scientist_matches(filing, cache)
    def fail(*args):
        raise OSError('offline')
    empty = {}
    assert n.fetch_people({'filings': [filing]}, empty, fail)
    assert not empty


def test_common_names_are_skipped_and_institution_match_is_strong():
    import new_company_funding as ncf
    filing = {'company': 'Galvanize Therapeutics, Inc.', 'relatedPersons': [{'name': 'David Lewis', 'relationships': ['Director']},
                                                                            {'name': 'Iker Huerga', 'relationships': ['Executive Officer']}]}
    author = lambda inst: {'author': {'display_name': 'x', 'id': 'A1', 'last_known_institutions': [{'display_name': inst}]},
                           'works': [{'topics': [{'display_name': 'Cancer research'}]}], 'recentWorksCount': 6}
    cache = {'david lewis': {'authors': [author('U')] * 5}, 'iker huerga': {'authors': [author('Galvanize Research Lab')]}}
    m = ncf.scientist_matches(filing, cache)
    assert [x['person'] for x in m] == ['Iker Huerga'] and m[0]['strong'] and m[0]['sameName'] == 1


def test_lookup_stops_after_repeated_rate_limits(monkeypatch):
    import new_company_funding as ncf
    monkeypatch.setattr(ncf, 'MAX_RATE_LIMITED', 2)
    radar = {'filings': [{'company': 'X', 'relatedPersons': [{'name': f'Person Number{i}', 'relationships': ['Director']} for i in range(6)]}]}
    calls = []
    def get(endpoint, params):
        calls.append(params['search']); raise OSError('HTTP Error 429')
    cache = {}
    errors = ncf.fetch_people(radar, cache, get=get)
    assert len(calls) == 2 and cache == {} and len(errors) == 6


def test_generic_industry_words_do_not_make_a_strong_match():
    import new_company_funding as ncf
    filing = {'company': 'Alpfa Medical, Inc.', 'relatedPersons': [{'name': 'Andrew Elbardissi', 'relationships': ['Director']}]}
    hit = {'author': {'display_name': 'A', 'id': 'A1', 'last_known_institutions': [{'display_name': 'Beth Israel Deaconess Medical Center'}]},
           'works': [{'topics': [{'display_name': 'Medicine'}]}], 'recentWorksCount': 3}
    m = ncf.scientist_matches(filing, {'andrew elbardissi': {'authors': [hit]}})
    assert m and not m[0]['strong']


def test_ipo_status_only_for_leads():
    import new_company_funding as ncf
    data = {'summary': {}, 'companies': [
        {'company': 'Lead AI', 'cik': '5', 'matches': [{'type': 'company_ai'}]},
        {'company': 'No lead', 'cik': '6', 'matches': [{'type': 'scientist', 'strong': False}]}]}
    calls = []
    def fetch(url, agent):
        calls.append(url)
        return {'filings': {'recent': {'form': ['8-K', 'S-1'], 'filingDate': ['2026-10-01', '2026-11-20'],
                                       'accessionNumber': ['0001-26-1', '0001-26-2'], 'primaryDocument': ['a.htm', 's1.htm']}}}
    ncf.add_ipo_status(data, 'agent', fetch)
    assert len(calls) == 1 and data['companies'][0]['ipo']['form'] == 'S-1' and 'ipo' not in data['companies'][1]
    assert data['summary']['ipoFilers'] == 1
