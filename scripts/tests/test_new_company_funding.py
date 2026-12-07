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
