from datetime import date
import form_d_radar as radar

XML = '''<edgarSubmission><primaryIssuer><entityName>Example Health</entityName><jurisdictionOfInc>DE</jurisdictionOfInc><yearOfInc><value>2022</value></yearOfInc></primaryIssuer><offeringData><industryGroup><industryGroupType>Biotechnology</industryGroupType></industryGroup><typeOfFiling><dateOfFirstSale><value>2026-11-01</value></dateOfFirstSale></typeOfFiling><offeringSalesAmounts><totalOfferingAmount>1000000</totalOfferingAmount><totalAmountSold>500000</totalAmountSold></offeringSalesAmounts><investors><totalNumberAlreadyInvested>7</totalNumberAlreadyInvested></investors></offeringData></edgarSubmission>'''

def test_parse():
    r = radar.parse_xml(XML)
    assert (r['state'], r['year'], r['offering'], r['sold'], r['investors'], r['firstSale']) == ('DE', '2022', 1000000, 500000, 7, '2026-11-01')
    assert radar.quote('We use machine learning to improve diagnosis.') == 'We use machine learning to improve diagnosis.'
    assert not radar.quote('Our company is in healthcare.')

def test_search_and_build():
    hits = [{'_id': '000001-26-000001:primary_doc.xml', '_source': {'adsh': '000001-26-000001', 'ciks': ['000001'], 'form': 'D/A', 'file_date': '2026-11-01'}},
            {'_id': '000002-26-000002:primary_doc.xml', '_source': {'adsh': '000002-26-000002', 'ciks': ['2'], 'form': 'D', 'file_date': '2026-11-02'}}]
    def fetch(url, agent): return {'hits': {'hits': hits, 'total': {'value': 2}}}
    def xml(url, agent): return XML if '/1/' in url else XML.replace('Biotechnology', 'Health Insurance')
    result = radar.build(date(2026, 12, 1), 'test', fetch, xml, lambda url, agent: 'Our AI-powered platform helps doctors.', {'1': 'EX'}, lambda name, agent: 'https://example.org/')
    assert len(result['filings']) == 1
    row = result['filings'][0]
    assert row['form'] == 'D/A' and row['status'] == 'listed' and row['possibleAI']
    assert row['aiQuote'] == 'Our AI-powered platform helps doctors.'
    assert 'primary_doc.xml' in row['url'] and '已上市 EX' in radar.render(result)

def test_company_quote_and_null_amounts():
    row = radar.parse_xml(XML.replace('Example Health', 'Example AI Health').replace('1000000', 'Indefinite'))
    assert row['offering'] is None and radar.quote(row['company']) == 'Example AI Health'

def test_web_lookups_never_get_sec_contact_and_cache_skips_refetch():
    hits = [{'_id': 'a:primary_doc.xml', '_source': {'adsh': 'a', 'ciks': ['1'], 'form': 'D', 'file_date': '2026-11-01'}}]
    seen, fetched = [], []
    def fetch(url, agent): return {'hits': {'hits': hits, 'total': {'value': 1}}}
    def xml(url, agent): fetched.append(url); return XML
    def home(url, agent): seen.append(agent); return 'We apply machine learning to pathology.'
    def discover(name, agent): seen.append(agent); return 'https://example.org/'
    cache = {}
    radar.build(date(2026, 12, 1), 'SEC contact', fetch, xml, home, {}, discover, cache=cache)
    assert seen and all(a == radar.WEB_AGENT for a in seen)
    again = radar.build(date(2026, 12, 1), 'SEC contact', fetch, xml, home, {}, discover, cache=cache)
    assert len(fetched) == 1 and again['filings'][0]['possibleAI']


def test_parse_related_people():
    xml = '''<edgarSubmission><relatedPersonsList><relatedPersonInfo>
    <relatedPersonName><firstName>Jane</firstName><middleName>Q.</middleName><lastName>Doe</lastName></relatedPersonName>
    <relatedPersonRelationshipList><relationship>Executive Officer</relationship><relationship>Director</relationship></relatedPersonRelationshipList>
    </relatedPersonInfo></relatedPersonsList></edgarSubmission>'''
    row = radar.parse_xml(xml)
    assert row['relatedPersons'] == [{'name': 'Jane Q. Doe', 'relationships': ['Executive Officer', 'Director']}]
