"""Match Form D leads to frontier publications using explicit, deterministic evidence."""
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen
sys.path.insert(0, str(Path(__file__).resolve().parent))   # runs under python3 -I in the daily script
from form_d_radar import AI

ROOT = Path(__file__).resolve().parents[1]


def name_parts(name):
    parts = re.findall(r"[^\W\d_]+(?:[-'][^\W\d_]+)*", name.casefold(), re.UNICODE)
    if len(parts) < 2 or len(parts[0]) < 2 or len(parts[-1]) < 2:
        return None
    # Only middle initials may be ignored; full middle names must agree.
    return tuple([parts[0]] + [x for x in parts[1:-1] if len(x) > 1] + [parts[-1]])


def people_index(key_people):
    # Our tracked core people (SEC Form 3/4/5 and 10-K) by normalized name -> listed company and title (Claude, 12-07).
    index = {}
    for ticker, row in (key_people or {}).get('companies', {}).items():
        for person in row.get('people', []):
            key = name_parts(person.get('name', ''))
            if key:
                index.setdefault(key, []).append({'ticker': ticker, 'company': row.get('company'), 'title': person.get('title'),
                                                  'founder': bool(person.get('founder')), 'name': person.get('name')})
    return index


OPENALEX = 'https://api.openalex.org/'
TOPIC = re.compile(r"medic|health|clinical|disease|biolog|biomed|genetic|molecular|cancer|drug|pharma|chem|artificial intelligence|machine learning|deep learning", re.I)
COMPANY_STOP = {'inc', 'llc', 'ltd', 'corp', 'corporation', 'company', 'co', 'the', 'holdings', 'group', 'bio', 'biotech', 'therapeutics', 'pharmaceuticals', 'technologies', 'technology', 'health', 'life', 'sciences', 'medical', 'healthcare', 'care', 'clinical', 'labs', 'laboratories', 'systems', 'solutions', 'biosciences', 'bioscience', 'diagnostics', 'research', 'center', 'global', 'international', 'partners', 'medicine', 'medicines', 'biologics', 'pharma', 'biopharma', 'devices', 'robotics', 'surgical', 'genomics', 'oncology', 'neuro', 'health', 'hospital', 'institute', 'university', 'foundation', 'network', 'services', 'scientific'}


MAX_SAME_NAME = 3   # more OpenAlex authors than this with the same full name: too common to tell who it is
MAX_PEOPLE_PER_RUN = 300   # OpenAlex has a daily request budget; the rest are looked up on later runs
MAX_RATE_LIMITED = 5       # stop this run after this many people in a row fail (429 / timeouts)


def openalex_get(endpoint, params, tries=4):
    # Throttled, with backoff on 429/5xx: the first unthrottled run lost 1,718 of ~1,900 people to rate limits.
    import time
    from urllib.error import HTTPError
    url = OPENALEX + endpoint + '?' + urlencode(params)
    for attempt in range(tries):
        time.sleep(0.12)
        try:
            with urlopen(Request(url, headers={'User-Agent': 'ResearchFundingMonitor/1.0', 'Accept': 'application/json'}), timeout=15) as response:
                return json.load(response)
        except HTTPError as exc:
            if exc.code not in (429, 500, 502, 503, 504) or attempt == tries - 1:
                raise
            time.sleep(2 * (attempt + 1))


def eligible_person(person):
    roles = person.get('relationships') or []
    return any(re.search(r'executive officer|director', role, re.I) for role in roles) and name_parts(person.get('name', ''))


def fetch_people(radar, cache, get=openalex_get, year=None, save=None):
    """Cache only complete successful queries, so transient failures can be retried."""
    year = year or datetime.now(timezone.utc).year
    errors = []
    looked_up, failed_in_row = 0, 0
    for filing in radar.get('filings', []):
        if filing.get('ticker') or filing.get('status') == 'listed':
            continue
        for person in filing.get('relatedPersons') or []:
            if not eligible_person(person):
                continue
            name = person['name']
            key = name.casefold().strip()
            if key in cache:
                continue
            if looked_up >= MAX_PEOPLE_PER_RUN or failed_in_row >= MAX_RATE_LIMITED:
                errors.append((name, 'deferred to a later run (per-run cap or rate limit)'))
                continue
            looked_up += 1
            if save and looked_up % 25 == 0:
                save(cache)   # a long run keeps its progress if stopped
            try:
                authors = []
                common = 0
                page = 1
                while True:
                    result = get('authors', {'search': name, 'per-page': 200, 'page': page})
                    batch = result['results']
                    same = [a for a in batch if name_parts(a.get('display_name', '')) == name_parts(name) and a.get('works_count', 0) >= 5]
                    if len(same) > MAX_SAME_NAME:
                        authors = []
                        common = len(same)
                        break
                    common = 0
                    for author in same:
                        # One page (the 200 most cited recent works) is enough for topics and the top paper.
                        response = get('works', {'filter': 'author.id:' + author['id'].rsplit('/', 1)[-1] + ',from_publication_date:' + str(year - 4) + '-01-01', 'per-page': 200, 'page': 1, 'sort': 'cited_by_count:desc'})
                        works = response['results']
                        authors.append({'author': author, 'works': works, 'recentWorksCount': response['meta']['count']})
                    if page * 200 >= result['meta']['count'] or not batch:
                        break
                    page += 1
                cache[key] = {'name': name, 'queriedAt': datetime.now(timezone.utc).isoformat(timespec='seconds'), 'authors': authors,
                              'tooCommon': common}
                failed_in_row = 0
            except (OSError, ValueError, KeyError, TypeError) as exc:
                failed_in_row += 1
                errors.append((name, str(exc)))
    return errors


def scientist_matches(filing, cache):
    words = {w.casefold() for w in re.findall(r'[A-Za-z0-9]+', filing.get('company') or '') if len(w) >= 4 and w.casefold() not in COMPANY_STOP}
    matches = []
    for person in filing.get('relatedPersons') or []:
        if not eligible_person(person):
            continue
        entry = cache.get(person['name'].casefold().strip(), {})
        if entry.get('tooCommon') or len(entry.get('authors', [])) > MAX_SAME_NAME:
            continue   # too many researchers share this full name to say who it is
        for hit in entry.get('authors', []):
            author, works = hit['author'], hit['works']
            institutions = list(author.get('last_known_institutions') or [])
            institutions += [a.get('institution') or {} for a in author.get('affiliations') or []]
            institution_names = [i.get('display_name', '') for i in institutions]
            matched_institutions = [n for n in institution_names if words & {w.casefold() for w in re.findall(r'[A-Za-z0-9]+', n)}]
            topics = []
            for work in works:
                topics.extend(t.get('display_name', '') for t in (work.get('topics') or []) + (work.get('concepts') or []) if TOPIC.search(t.get('display_name', '')))
            if not matched_institutions and not topics:
                continue
            top = max(works, key=lambda w: w.get('cited_by_count') or 0, default={})
            matches.append({'type': 'scientist', 'person': person['name'], 'relationships': person.get('relationships', []),
                            'author': author.get('display_name'), 'authorUrl': author.get('id'), 'worksCount': author.get('works_count'),
                            'recentWorksCount': hit['recentWorksCount'], 'topics': list(dict.fromkeys(topics)),
                            'institutions': list(dict.fromkeys(matched_institutions)), 'paperTitle': top.get('display_name') or top.get('title'),
                            'paperUrl': top.get('doi') or top.get('id'), 'candidate': True,
                            'strong': bool(matched_institutions), 'sameName': len(entry.get('authors', []))})
    return matches


def _confirmed() -> set:
    """Identity matches a person has confirmed (trend-agent/identity-confirmations.json)."""
    try:
        data = json.loads((ROOT / 'trend-agent/identity-confirmations.json').read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return set()
    return {(c['company'], c['person'], c['ticker']) for c in data.get('confirmations', [])}


CONFIRMED = _confirmed()


def build(radar, frontier, key_people=None, person_cache=None):
    works = frontier.get('works', [])
    tracked = people_index(key_people)
    rows = []
    for filing in radar.get('filings', []):
        if filing.get('ticker') or filing.get('status') == 'listed':
            continue
        matches = []
        company_text = ' '.join(filter(None, [filing.get('company'), filing.get('description')]))
        for work in works:
            link = work.get('doi') or work.get('id')
            if not work.get('title') or not link:
                continue
            evidence = {'paperTitle': work['title'], 'paperUrl': link, 'theme': work.get('themeLabel')}
            for person in filing.get('relatedPersons') or []:
                key = name_parts(person.get('name', ''))
                for author in work.get('authors', []):
                    author_name = author.get('name', '') if isinstance(author, dict) else author
                    if key and key == name_parts(author_name):
                        matches.append(dict(evidence, type='author', person=person['name'], author=author_name,
                                            relationships=person.get('relationships', []), candidate=True))
            for phrase in work.get('themeRelevance', []):
                if len(re.findall(r'\w+', phrase)) < 2:
                    continue
                if re.search(r'(?<!\w)' + re.escape(phrase) + r'(?!\w)', company_text, re.I):
                    matches.append(dict(evidence, type='technology', phrase=phrase, sourceText=company_text))
        for person in filing.get('relatedPersons') or []:
            for hit in tracked.get(name_parts(person.get('name', '')) or (), []):
                matches.append({'type': 'tracked_person', 'person': person['name'], 'relationships': person.get('relationships', []),
                                'ticker': hit['ticker'], 'listedCompany': hit['company'], 'title': hit['title'],
                                'founder': hit['founder'], 'trackedName': hit['name'], 'candidate': True})
                if (filing.get('company'), person['name'], hit['ticker']) in CONFIRMED:
                    matches[-1].update(candidate=False, confirmed=True)
        matches.extend(scientist_matches(filing, person_cache or {}))
        ai = AI.search(filing.get('company') or '')
        if ai:
            matches.append({'type': 'company_ai', 'sourceText': filing['company'], 'keyword': ai.group()})
        if matches:
            rows.append({k: filing.get(k) for k in ('company', 'cik', 'status', 'url', 'offering', 'sold', 'firstSale')} | {'matches': matches})
    rows.sort(key=lambda r: (r['sold'] is None, -(r['sold'] or 0), r['company'] or ''))
    # CIK identifies companies, but multiple Form D amendments must not be added together.
    unique = {}
    for row in rows:
        key = row['cik'] or (row['company'] or '').casefold()
        if key not in unique:
            unique[key] = row
        else:
            unique[key]['matches'].extend(row['matches'])
            unique[key].setdefault('otherFilings', []).append({k: row[k] for k in ('url', 'sold', 'offering', 'firstSale')})
    rows = list(unique.values())
    frontier_rows = [r for r in rows if any(m['type'] in ('author', 'technology') for m in r['matches'])]
    people_rows = [r for r in rows if any(m['type'] == 'tracked_person' for m in r['matches'])]
    scientist_rows = [r for r in rows if any(m['type'] == 'scientist' for m in r['matches'])]
    return {'generatedAt': datetime.now(timezone.utc).isoformat(timespec='seconds'),
            'summary': {'openalexCachedPeople': len(person_cache or {}), 'scientistCompanies': len(scientist_rows), 'frontierCompanies': len(frontier_rows), 'frontierSold': sum(r['sold'] or 0 for r in frontier_rows),
                        'aiNameOnlyCompanies': len([r for r in rows if r not in frontier_rows and r not in people_rows]),
                        'trackedPeopleCompanies': len(people_rows), 'trackedPeopleSold': sum(r['sold'] or 0 for r in people_rows),
                        'filingsMissingRelatedPersons': sum('relatedPersons' not in r for r in radar.get('filings', []))}, 'companies': rows}


IPO_FORMS = ('S-1', 'S-1/A', 'F-1', 'F-1/A', '424B4', '8-A12B')


def add_ipo_status(data, agent, fetch=None):
    """For Form D companies with a lead (tracked person, institution-matched scientist, AI in the name), check SEC for a
    registration statement (S-1/F-1, 424B4 prospectus, 8-A listing). Only SEC is called, with the SEC contact (Claude)."""
    if fetch is None:
        import beneficiary_mapper as mapper
        fetch = mapper.http_json
    for row in data['companies']:
        lead = any(m['type'] == 'tracked_person' or (m['type'] == 'scientist' and m.get('strong')) or m['type'] == 'company_ai'
                   for m in row['matches'])
        if not lead or not row.get('cik'):
            continue
        try:
            recent = fetch(f"https://data.sec.gov/submissions/CIK{int(row['cik']):010d}.json", agent)['filings']['recent']
        except Exception:
            continue
        hits = [(recent['filingDate'][i], form, recent['accessionNumber'][i], recent['primaryDocument'][i])
                for i, form in enumerate(recent.get('form', [])) if form in IPO_FORMS]
        if hits:
            day, form, acc, doc = max(hits)
            row['ipo'] = {'form': form, 'date': day, 'url': f"https://www.sec.gov/Archives/edgar/data/{int(row['cik'])}/{acc.replace('-', '')}/{doc}"}
    data['summary']['ipoFilers'] = sum(1 for r in data['companies'] if r.get('ipo'))
    return data


def render(data):
    s = data['summary']
    lines = ['# 新公司融资与科研前沿', '',
             f"我们追踪的核心人物出现在 {s.get('trackedPeopleCompanies', 0)} 家新融资公司的 Form D 里（已售合计 ${s.get('trackedPeopleSold', 0):,}）。", '',
             f"前沿候选 {s['frontierCompanies']} 家，已售金额合计 ${s['frontierSold']:,}；公司名 AI 关键词但未匹配前沿 {s['aiNameOnlyCompanies']} 家。", '',
             f"{s['filingsMissingRelatedPersons']} 份旧记录缺少关联人，无法进行人名匹配。已售金额按公司取已售最高的一份申报，不累加修订；未知金额按零计，金额并非估值。未查到股票代码不等于确认未上市。", '',
             '同名作者仅为候选，需人工确认身份；技术词组重合和 AI 名称只是线索，不证明科研关系或商业应用。', '']
    lines += ['## 科学家参与的新融资公司', '', f"共 {s.get('scientistCompanies', 0)} 家；OpenAlex 已缓存 {s.get('openalexCachedPeople', 0)} 人，未查询的人不代表没有匹配。OpenAlex 上同名作者超过 {MAX_SAME_NAME} 人的不列出（无法判断是谁）。姓名相同仅为候选，需人工确认。按已售金额排序。", '']
    for row in data['companies']:
        scientists = [m for m in row['matches'] if m['type'] == 'scientist']
        if not scientists:
            continue
        sold = '未知' if row['sold'] is None else f"${row['sold']:,}"
        ipo = f"；**已递交上市申请 [{row['ipo']['form']} {row['ipo']['date']}]({row['ipo']['url']})**" if row.get('ipo') else ''
        lines.append(f"- {row['company']}：已售 {sold}；[Form D]({row['url']}){ipo}。")
        for m in scientists:
            label = '强匹配（作者机构含公司名）' if m.get('strong') else ('唯一同名作者，需人工确认' if m.get('sameName') == 1 else f"同名 {m.get('sameName')} 人之一，需人工确认")
            lines.append(f"  - {label}：{m['person']} / [{m['author']}]({m['authorUrl']})；近 5 年论文 {m['recentWorksCount']} 篇；主题：{', '.join(m['topics'][:6]) or '未列明'}；匹配机构：{', '.join(m['institutions']) or '无'}；引用最多的近 5 年论文：[{m['paperTitle'] or '无'}]({m['paperUrl'] or m['authorUrl']})。")
    lines += ['', '## 原有匹配', '']
    for row in data['companies']:
        sold = '未知' if row['sold'] is None else f"${row['sold']:,}"
        offering = '未知' if row['offering'] is None else f"${row['offering']:,}"
        lines += [f"## {row['company']}", '', f"已售 {sold}；融资总额 {offering}；首次出售 {row['firstSale'] or '未知'}；[Form D]({row['url']})。", '']
        for m in row['matches']:
            if m['type'] == 'author':
                lines.append(f"- 同名候选（需人工确认）：关联人 {m['person']}（{', '.join(m['relationships']) or '关系未列明'}），作者 {m['author']}；[{m['paperTitle']}]({m['paperUrl']})。")
            elif m['type'] == 'tracked_person':
                role = '、'.join(m['relationships']) or '关系未列明'
                tag = '已人工确认是同一人' if m.get('confirmed') else '全名一致，需人工确认是同一人'
                lines.append(f"- 核心人物（{tag}）：{m['person']}（本公司 {role}）= 我们追踪的 {m['ticker']} {m['trackedName']}（{m['title'] or '职务未列明'}{'，创始人' if m['founder'] else ''}）。")
            elif m['type'] == 'technology':
                lines.append(f"- 技术词组：{m['phrase']}；公司原文：{m['sourceText']}；[{m['paperTitle']}]({m['paperUrl']})。")
            elif m['type'] == 'company_ai':
                lines.append(f"- 公司名 AI 关键词：{m['keyword']}；原文：{m['sourceText']}（未据此推断具体论文）。")
        lines.append('')
    return '\n'.join(lines)+'\n'


def main():
    radar = json.loads((ROOT/'state/form-d-radar.json').read_text())
    frontier = json.loads((ROOT/'state/scientific-frontier.json').read_text())
    people_path = ROOT/'state/key-people.json'
    cache_path = ROOT/'state/openalex-person-cache.json'
    cache = json.loads(cache_path.read_text()) if cache_path.exists() else {}
    errors = [] if '--no-fetch' in sys.argv else fetch_people(radar, cache, save=lambda c: cache_path.write_text(json.dumps(c, ensure_ascii=False, indent=2)+'\n'))
    cache_path.write_text(json.dumps(cache, ensure_ascii=False, indent=2)+'\n')
    if errors:
        print(f'OpenAlex 查询失败 {len(errors)} 人，将在下次重试。', file=sys.stderr)
    data = build(radar, frontier, json.loads(people_path.read_text()) if people_path.exists() else None, cache)
    if os.environ.get('SEC_USER_AGENT') and '--no-fetch' not in sys.argv:
        add_ipo_status(data, os.environ['SEC_USER_AGENT'])
    (ROOT/'state/new-company-funding.json').write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n')
    (ROOT/'outputs/new-company-funding.md').write_text(render(data))


if __name__ == '__main__':
    main()
