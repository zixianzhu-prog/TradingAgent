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
