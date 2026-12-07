"""Match Form D leads to frontier publications using explicit, deterministic evidence."""
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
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


def build(radar, frontier, key_people=None):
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
    return {'generatedAt': datetime.now(timezone.utc).isoformat(timespec='seconds'),
            'summary': {'frontierCompanies': len(frontier_rows), 'frontierSold': sum(r['sold'] or 0 for r in frontier_rows),
                        'aiNameOnlyCompanies': len([r for r in rows if r not in frontier_rows and r not in people_rows]),
                        'trackedPeopleCompanies': len(people_rows), 'trackedPeopleSold': sum(r['sold'] or 0 for r in people_rows),
                        'filingsMissingRelatedPersons': sum('relatedPersons' not in r for r in radar.get('filings', []))}, 'companies': rows}


def render(data):
    s = data['summary']
    lines = ['# 新公司融资与科研前沿', '',
             f"我们追踪的核心人物出现在 {s.get('trackedPeopleCompanies', 0)} 家新融资公司的 Form D 里（已售合计 ${s.get('trackedPeopleSold', 0):,}）。", '',
             f"前沿候选 {s['frontierCompanies']} 家，已售金额合计 ${s['frontierSold']:,}；公司名 AI 关键词但未匹配前沿 {s['aiNameOnlyCompanies']} 家。", '',
             f"{s['filingsMissingRelatedPersons']} 份旧记录缺少关联人，无法进行人名匹配。已售金额按公司取已售最高的一份申报，不累加修订；未知金额按零计，金额并非估值。未查到股票代码不等于确认未上市。", '',
             '同名作者仅为候选，需人工确认身份；技术词组重合和 AI 名称只是线索，不证明科研关系或商业应用。', '']
    for row in data['companies']:
        sold = '未知' if row['sold'] is None else f"${row['sold']:,}"
        offering = '未知' if row['offering'] is None else f"${row['offering']:,}"
        lines += [f"## {row['company']}", '', f"已售 {sold}；融资总额 {offering}；首次出售 {row['firstSale'] or '未知'}；[Form D]({row['url']})。", '']
        for m in row['matches']:
            if m['type'] == 'author':
                lines.append(f"- 同名候选（需人工确认）：关联人 {m['person']}（{', '.join(m['relationships']) or '关系未列明'}），作者 {m['author']}；[{m['paperTitle']}]({m['paperUrl']})。")
            elif m['type'] == 'tracked_person':
                role = '、'.join(m['relationships']) or '关系未列明'
                lines.append(f"- 核心人物（全名一致，需人工确认是同一人）：{m['person']}（本公司 {role}）= 我们追踪的 {m['ticker']} {m['trackedName']}（{m['title'] or '职务未列明'}{'，创始人' if m['founder'] else ''}）。")
            elif m['type'] == 'technology':
                lines.append(f"- 技术词组：{m['phrase']}；公司原文：{m['sourceText']}；[{m['paperTitle']}]({m['paperUrl']})。")
            else:
                lines.append(f"- 公司名 AI 关键词：{m['keyword']}；原文：{m['sourceText']}（未据此推断具体论文）。")
        lines.append('')
    return '\n'.join(lines)+'\n'


def main():
    radar = json.loads((ROOT/'state/form-d-radar.json').read_text())
    frontier = json.loads((ROOT/'state/scientific-frontier.json').read_text())
    people_path = ROOT/'state/key-people.json'
    data = build(radar, frontier, json.loads(people_path.read_text()) if people_path.exists() else None)
    (ROOT/'state/new-company-funding.json').write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n')
    (ROOT/'outputs/new-company-funding.md').write_text(render(data))


if __name__ == '__main__':
    main()
