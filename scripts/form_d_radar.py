"""Form D health-care fundraising watch; heuristic AI mentions are leads, not verification."""
from __future__ import annotations
import html
import json
import os
import re
import sys
import time
import urllib.parse
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta, timezone
from html.parser import HTMLParser
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import beneficiary_mapper as mapper

ROOT = Path(__file__).resolve().parents[1]
INDUSTRIES = ('Biotechnology', 'Pharmaceuticals', 'Other Health Care')
# Only SEC requests carry the SEC contact; search engines and company sites get a generic client name.
WEB_AGENT = 'Mozilla/5.0 (compatible; research-reader/1.0)'
WEB_TIMEOUT = 8
CACHE = ROOT/'state/form-d-cache.json'
AI = re.compile(r'\b(?:artificial intelligence|machine learning|deep learning|AI(?:-[\w]+)?)\b', re.I)

class SearchParser(HTMLParser):
    def __init__(self):
        super().__init__(); self.url = None; self.title = []; self.results = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'a' and 'result__a' in attrs.get('class', ''):
            self.url = attrs.get('href', ''); self.title = []
    def handle_data(self, data):
        if self.url is not None: self.title.append(data)
    def handle_endtag(self, tag):
        if tag == 'a' and self.url is not None:
            self.results.append((self.url, ''.join(self.title))); self.url = None

def discover_homepage(name, agent):
    # Search results are only candidates: require the company name in the result title.
    core = re.sub(r'\b(?:incorporated|inc|corp|corporation|llc|ltd|company)\b', '', name, flags=re.I)
    words = re.findall(r'[a-z0-9]+', core.lower())
    if len(''.join(words)) < 5: return None
    url = 'https://html.duckduckgo.com/html/?' + urllib.parse.urlencode({'q': name + ' official website'})
    parser = SearchParser(); parser.feed(mapper.http_text(url, agent, timeout=WEB_TIMEOUT))
    for link, title in parser.results:
        normalized = re.findall(r'[a-z0-9]+', title.lower())
        if not all(word in normalized for word in words): continue
        parsed = urllib.parse.urlsplit(html.unescape(link))
        target = urllib.parse.parse_qs(parsed.query).get('uddg', [link])[0]
        parsed = urllib.parse.urlsplit(target)
        if parsed.scheme in ('http', 'https') and parsed.hostname and not any(x in parsed.hostname.lower() for x in ('linkedin.', 'facebook.', 'crunchbase.', 'bloomberg.', 'sec.gov', 'duckduckgo.')):
            return urllib.parse.urlunsplit((parsed.scheme, parsed.netloc, '/', '', ''))
    return None

class TextParser(HTMLParser):
    def __init__(self):
        super().__init__(); self.parts = []; self.hidden = 0
    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style', 'noscript'): self.hidden += 1
    def handle_endtag(self, tag):
        if tag in ('script', 'style', 'noscript') and self.hidden: self.hidden -= 1
        if tag in ('p', 'div', 'li', 'h1', 'h2', 'h3'): self.parts.append('. ')
    def handle_data(self, data):
        if not self.hidden: self.parts.append(data + ' ')

def quote(text):
    for sentence in re.split(r'(?<=[.!?])\s+|\n+', text or ''):
        if AI.search(sentence): return re.sub(r'\s+', ' ', sentence).strip()
    return None

def parse_xml(data):
    root = ET.fromstring(data)
    for node in root.iter(): node.tag = node.tag.split('}')[-1]
    def get(path): return (root.findtext(path) or '').strip()
    def num(path):
        v = get(path).replace(',', '').replace('$', '')
        return int(v) if v.isdigit() else None
    issuer = 'primaryIssuer/'
    offer = 'offeringData/'
    description = ' '.join((n.text or '').strip() for n in root.iter() if n.tag in ('descriptionOfBusiness', 'businessDescription', 'descriptionOfOtherIndustry') and n.text)
    persons = []
    for person in root.findall('.//relatedPersonsList/relatedPersonInfo'):
        name = person.find('relatedPersonName')
        if name is None: continue
        parts = [(name.findtext(tag) or '').strip() for tag in ('firstName', 'middleName', 'lastName')]
        relationships = [(n.text or '').strip() for n in person.findall('.//relationship') if (n.text or '').strip()]
        if parts[0] and parts[2]:
            persons.append({'name': ' '.join(part for part in parts if part), 'relationships': relationships})
    return {'relatedPersons': persons, 'company': get(issuer+'entityName'), 'state': get(issuer+'jurisdictionOfInc'),
            'year': get(issuer+'yearOfInc/value') or None, 'industry': get(offer+'industryGroup/industryGroupType'),
            'offering': num(offer+'offeringSalesAmounts/totalOfferingAmount'), 'sold': num(offer+'offeringSalesAmounts/totalAmountSold'),
            'firstSale': get(offer+'typeOfFiling/dateOfFirstSale/value') or None,
            'investors': num(offer+'investors/totalNumberAlreadyInvested'), 'description': description,
            'website': get(issuer+'website') or get(issuer+'websiteAddress')}

def search(start, end, agent, fetch=mapper.http_json):
    hits, seen = [], set()
    for industry in INDUSTRIES:
        offset = 0
        while offset < 10000:
            params = urllib.parse.urlencode({'q': '"'+industry+'"', 'forms': 'D', 'dateRange': 'custom',
                'startdt': start.isoformat(), 'enddt': end.isoformat(), 'from': offset, 'size': 100})
            data = fetch(mapper.EFTS+'?'+params, agent).get('hits', {})
            page = data.get('hits', [])
            for hit in page:
                source = hit.get('_source', {}); adsh = source.get('adsh') or hit.get('_id', '').split(':')[0]
                form = source.get('form', '')
                if adsh and adsh not in seen and form in ('D', 'D/A'):
                    seen.add(adsh); hits.append(hit)
            offset += len(page)
            total = data.get('total', {}); total = total.get('value', 0) if isinstance(total, dict) else total
            if not page or offset >= total: break
            time.sleep(.2)
    return hits

def ticker_map():
    path = ROOT/'state/sec-company-tickers.json'
    if not path.exists(): return {}
    data = json.loads(path.read_text())
    rows = data.values() if isinstance(data, dict) else data
    return {str(int(row['cik_str'])): row['ticker'] for row in rows if row.get('cik_str') and row.get('ticker')}

def homepage(url, agent):
    parts = urllib.parse.urlsplit(url if '://' in url else 'https://'+url)
    if parts.scheme not in ('http', 'https') or not parts.netloc: return ''
    page = mapper.http_text(urllib.parse.urlunsplit((parts.scheme, parts.netloc, '/', '', '')), agent, timeout=WEB_TIMEOUT)
    parser = TextParser(); parser.feed(page)
    return ''.join(parser.parts)

SEARCH_FAILS = {'n': 0}
SEARCH_GIVE_UP = 20

def web_lead(row, home, discover):
    # Runs off the SEC connection: only WEB_AGENT ever reaches non-SEC hosts.
    try:
        if not row['website'] and SEARCH_FAILS['n'] < SEARCH_GIVE_UP:
            try:
                row['website'] = discover(row['company'], WEB_AGENT) or ''
                SEARCH_FAILS['n'] = 0
            except Exception:
                SEARCH_FAILS['n'] += 1   # search engine unreachable: stop after 20 straight failures
                raise
        if row['website']:
            ai = quote(home(row['website'], WEB_AGENT))
            if ai: return ai, 'homepage (candidate)'
    except Exception: pass
    return None, None

def build(today, agent, fetch_json=mapper.http_json, fetch_text=mapper.http_text, home=homepage, tickers=None,
          discover=discover_homepage, cache=None, save=None, workers=8):
    tickers = ticker_map() if tickers is None else tickers
    cache = {} if cache is None else cache
    rows, failures, pending = [], 0, []
    for hit in search(today-timedelta(days=90), today, agent, fetch_json):
        src = hit['_source']; cik = str(int((src.get('ciks') or ['0'])[0])); adsh = src.get('adsh') or hit['_id'].split(':')[0]
        if adsh in cache and (cache[adsh] is None or 'relatedPersons' in cache[adsh]):
            if cache[adsh]: rows.append(dict(cache[adsh], ticker=tickers.get(cik), status='listed' if cik in tickers else 'unlisted_or_unknown'))
            continue
        url = mapper.filing_url(cik, adsh+':primary_doc.xml')
        try: row = parse_xml(fetch_text(url, agent))
        except Exception:
            failures += 1; continue
        if row['industry'].casefold() not in {x.casefold() for x in INDUSTRIES}:
            cache[adsh] = None; continue
        ai = quote(row['company']) or quote(row['description'])
        row.update({'adsh': adsh, 'cik': cik, 'ticker': tickers.get(cik), 'status': 'listed' if cik in tickers else 'unlisted_or_unknown',
                    'form': src.get('form'), 'filed': src.get('file_date'), 'url': url,
                    'aiQuote': ai, 'aiSource': 'filing' if ai else None, 'possibleAI': bool(ai)})
        (rows if ai else pending).append(row)
        if ai: cache[adsh] = row
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for n, (row, (ai, source)) in enumerate(zip(pending, pool.map(lambda r: web_lead(r, home, discover), pending)), 1):
            row.update({'aiQuote': ai, 'aiSource': source, 'possibleAI': bool(ai)})
            rows.append(row); cache[row['adsh']] = row
            if save and n % 100 == 0: save(cache)
    if save: save(cache)
    rows.sort(key=lambda r: (r['offering'] is None, -(r['offering'] or 0), r['company']))
    return {'generatedAt': datetime.now(timezone.utc).isoformat(timespec='seconds'), 'windowDays': 90,
            'filingErrors': failures, 'searchUnavailable': SEARCH_FAILS['n'] >= SEARCH_GIVE_UP, 'filings': rows}

def render(data):
    lines = ['# Form D 医疗私募融资雷达', '', f"生成：{data['generatedAt']}；近 90 天；XML 抓取失败 {data['filingErrors']} 条。" + ('官网搜索连不上，本次只按公司名和文件描述找 AI 线索。' if data.get('searchUnavailable') else ''), '',
             'AI 仅为关键词线索，搜索得到的官网候选也需人工核实；无代码不代表一定未上市。金额为美元，同一融资的修订可能重复出现。', '',
             '| 公司 | 上市状态 | 行业 | 州 / 成立年 | 融资总额 / 已售 | 首次出售 / 投资人数 | AI 原文 | 文件 |', '|---|---|---|---|---|---|---|---|']
    def val(x): return '—' if x is None or x == '' else str(x).replace('|', '/')
    for r in data['filings']:
        status = '已上市 '+r['ticker'] if r['ticker'] else '未查到代码'
        ai = ('可能是 AI（'+r['aiSource']+'）：'+r['aiQuote']) if r['aiQuote'] else '未发现 AI 关键词'
        lines.append(f"| {val(r['company'])} | {status} | {val(r['industry'])} | {val(r['state'])} / {val(r['year'])} | {val(r['offering'])} / {val(r['sold'])} | {val(r['firstSale'])} / {val(r['investors'])} | {val(ai)} | [{val(r['form'])} {val(r['filed'])}]({r['url']}) |")
    return '\n'.join(lines)+'\n'

def main():
    agent = os.getenv('SEC_USER_AGENT', '')
    if not agent: raise SystemExit('Set SEC_USER_AGENT in the environment before running.')
    cache = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    def save(data): CACHE.write_text(json.dumps(data, ensure_ascii=False)+'\n')
    payload = build(date.today(), agent, cache=cache, save=save)
    (ROOT/'state/form-d-radar.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2)+'\n')
    (ROOT/'outputs/form-d-radar.md').write_text(render(payload))
    print(f"{len(payload['filings'])} filings; {payload['filingErrors']} XML errors")

if __name__ == '__main__': main()
