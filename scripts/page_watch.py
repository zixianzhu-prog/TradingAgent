#!/usr/bin/env python3
"""Monitor configured company pages; snapshots are only advanced after successful extraction."""
import hashlib
import json
import os
import time
import tempfile
from datetime import date
import re
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent.parent
GATES = {'leadership': ['management_governance'], 'pipeline': ['counter_thesis', 'earnings_validation'], 'partnerships': ['customer_dependency']}
BLOCKS = {'p', 'li', 'h1', 'h2', 'h3', 'h4', 'td', 'th', 'div', 'section', 'br'}
SKIP = {'nav', 'script', 'style', 'footer', 'header', 'noscript', 'svg'}

class Extractor(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip = 0
        self.parts = []
    def handle_starttag(self, tag, attrs):
        if self.skip:
            if tag not in {'br', 'img', 'meta', 'link', 'input', 'hr', 'source', 'wbr', 'area', 'embed'}:
                self.skip += 1
        elif tag in SKIP or (tag == 'a'):
            self.skip = 1
        elif tag in BLOCKS:
            self.parts.append('\n')
    def handle_endtag(self, tag):
        if self.skip:
            self.skip -= 1
        elif tag in BLOCKS:
            self.parts.append('\n')
    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)

def sentences(html):
    parser = Extractor()
    parser.feed(html)
    result = []
    for line in ''.join(parser.parts).splitlines():
        line = re.sub(r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}', '[redacted]', line)
        line = re.sub(r'\s+', ' ', line).strip()
        for s in re.split(r'(?<=[.!?])\s+(?=[A-Z])', line):
            if len(s) >= 3 and s not in result:
                result.append(s)
    return result

def compare(old, new, kind):
    if old is None:
        return {'status': 'baseline', 'added': [], 'removed': [], 'changeRatio': 0}
    added = [s for s in new if s not in set(old)]
    removed = [s for s in old if s not in set(new)]
    ratio = (len(added) + len(removed)) / (len(old) + len(new)) if old or new else 0
    status = 'redesign' if ratio > .6 else ('changed' if added or removed else 'unchanged')
    focus = r'\b(ceo|cfo|chief|president|officer|director|vice president|founder|phase|preclinical|clinical|program|candidate|pipeline)\b'
    if kind in ('leadership', 'pipeline'):
        added.sort(key=lambda s: not bool(re.search(focus, s, re.I)))
        removed.sort(key=lambda s: not bool(re.search(focus, s, re.I)))
    return {'status': status, 'added': added if status == 'changed' else [], 'removed': removed if status == 'changed' else [], 'changeRatio': round(ratio, 4)}

def fetch_with_retry(url, fetcher, sleep=time.sleep):
    for attempt in range(3):
        try:
            return fetcher(url)
        except Exception:
            if attempt == 2:
                raise
            sleep(2 ** attempt)


def subject(sentence, kind):
    # Only check identifiable names, never treat an entire descriptive sentence as a name.
    if kind == 'pipeline':
        match = re.search(r"\b[A-Za-z][A-Za-z0-9]*[-–][A-Za-z0-9-]+\b", sentence)
        if match:
            return match.group(0)
        match = re.search(r'\b[A-Z]{2,}[0-9]+\b', sentence)
        return match.group(0) if match else None
    if kind == 'leadership':
        match = re.search(r"\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+){1,2}\b", sentence)
        name = match.group(0) if match else None
        if name and re.search(r'\b(Chief|Executive|Officer|Director|President|Leadership|Management|Team)\b', name):
            return None
        return name
    return None


def check_change(sentence, direction, kind, filings, reason=None):
    item = {'sentence': sentence, 'direction': direction, 'status': '待核实'}
    name = subject(sentence, kind) if direction == 'removed' else None
    if reason:
        item['reason'] = reason
    elif not name:
        item['reason'] = '仅核对可识别的删除项目名或人名'
    elif not filings or any(not text for _, _, _, text in filings):
        item['reason'] = '最新文件缺失或正文读取失败'
    else:
        latest = max(filings, key=lambda row: row[1])
        item.update({'subject': name, 'form': latest[0], 'filed': latest[1], 'url': latest[2]})
        found = bool(re.search(r'(?<!\w)' + re.escape(name) + r'(?!\w)', latest[3], re.I))
        item['status'] = '新信息，建议复核' if found else '文件已反映'
    return item


def load_filings(tickers):
    agent = os.environ.get('SEC_USER_AGENT', '').strip()
    if not agent:
        return {}, '未设置 SEC_USER_AGENT，跳过文件核对'
    import sys
    # Run with python3 -I (it parses downloaded pages): -I drops the script's folder from the path, so add our own
    # scripts/ folder explicitly; the current directory and PYTHONPATH stay excluded.
    here = str(Path(__file__).resolve().parent)
    if here not in sys.path:
        sys.path.insert(0, here)
    try:
        import beneficiary_mapper as mapper
        import claude_serenity_memo as csm
        import prepare_claude_review as pcr
    except ImportError as exc:
        return {}, f'文件核对模块无法导入（{exc}），跳过'
    try:
        mapping = mapper.http_json('https://www.sec.gov/files/company_tickers.json', agent)
        ciks = {str(row['ticker']).upper(): str(row['cik_str']) for row in mapping.values()}
    except Exception:
        return {}, 'SEC 公司代码读取失败'
    results = {}
    # filing_text normally writes a persistent cache; isolate it to keep this task's write scope.
    with tempfile.TemporaryDirectory() as cache:
        original = pcr.CACHE
        pcr.CACHE = Path(cache)
        try:
            for ticker in tickers:
                try:
                    filings = csm.latest_filings(ciks[ticker], agent)
                    results[ticker] = [(form, filed, url, pcr.filing_text(url, True))
                                       for form, filed, url in filings]
                except Exception:
                    results[ticker] = []
        finally:
            pcr.CACHE = original
    return results, None


def run(watchlist, snapshot_dir, fetch, sleep=time.sleep, today=None):
    snapshot_dir.mkdir(parents=True, exist_ok=True)
    records = []
    today = today or date.today()
    for company in watchlist['companies']:
        for page in company['pages']:
            ticker, kind, url = company['ticker'], page['type'], page['url']
            record = {'ticker': ticker, 'type': kind, 'url': url, 'suggestedGates': GATES[kind]}
            path = snapshot_dir / (ticker + '-' + hashlib.sha256(url.encode()).hexdigest()[:16] + '.json')
            failure_path = path.with_suffix('.failures.json')
            try:
                def extract(target):
                    result = sentences(fetch(target))
                    if not result:
                        raise ValueError('正文为空，未更新快照')
                    return result
                try:
                    new = fetch_with_retry(url, extract, sleep)
                except Exception:
                    if not page.get('fallback'):
                        raise
                    new = fetch_with_retry(page['fallback'], extract, sleep)
                    record['fetchedUrl'] = page['fallback']
                old = json.loads(path.read_text(encoding='utf-8'))['sentences'] if path.exists() else None
                record.update(compare(old, new, kind))
                if failure_path.exists():
                    failure_path.unlink()
                path.write_text(json.dumps({'url': url, 'sentences': new}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
            except Exception as exc:
                dates = json.loads(failure_path.read_text(encoding='utf-8')) if failure_path.exists() else []
                dates = sorted(set(dates + [today.isoformat()]))
                count = 0
                from datetime import timedelta
                day = today
                while day.isoformat() in dates:
                    count += 1
                    day -= timedelta(days=1)
                failure_path.write_text(json.dumps(dates[-30:]) + '\n', encoding='utf-8')
                record.update({'status': 'error', 'error': str(exc), 'added': [], 'removed': [],
                               'consecutiveFailureDays': count, 'needsReplacement': count >= 3})
            records.append(record)
    return records

def fetch(url):
    with urlopen(Request(url, headers={'User-Agent': 'Mozilla/5.0 (compatible; PageWatch/1.0)'}), timeout=20) as response:
        if 'html' not in response.headers.get('Content-Type', '').lower():
            raise ValueError('响应不是 HTML')
        return response.read(5000000).decode(response.headers.get_content_charset() or 'utf-8', errors='replace')

def main():
    watch = json.loads((ROOT / 'trend-agent/page-watchlist.json').read_text(encoding='utf-8'))
    records = run(watch, ROOT / 'state/page-snapshots', fetch)
    changed_tickers = {r['ticker'] for r in records if r['added'] or r['removed']}
    filings, reason = load_filings(changed_tickers) if changed_tickers else ({}, None)
    for r in records:
        r['filingCheck'] = [check_change(s, direction, r['type'], filings.get(r['ticker']), reason)
                            for direction, key in [('added', 'added'), ('removed', 'removed')] for s in r[key]]
    output = {'checkedAt': datetime.now(timezone.utc).isoformat(), 'pages': records}
    (ROOT / 'state/page-changes.json').write_text(json.dumps(output, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    lines = ['# 官网页面变化', '', '首次抓取只建立基线；改版需人工查看，不作为事件。句子变化须人工核实。', '']
    for r in records:
        lines += [f"## {r['ticker']} · {r['type']}", '', f"[{r['url']}]({r['url']}) · {r['status']} · 建议复核：{', '.join(r['suggestedGates'])}", '']
        if r['status'] == 'redesign': lines += ['改版，需人工看。', '']
        if r['status'] == 'error': lines += [f"抓取失败：{r['error']}（连续 {r['consecutiveFailureDays']} 天）" + ('；需换页面' if r['needsReplacement'] else ''), '']
        if r['filingCheck']:
            lines += ['| 页面变化 | 文件核对 |', '| --- | --- |']
            for check in r['filingCheck']:
                label = '新增' if check['direction'] == 'added' else '删除'
                text = check['sentence'].replace('|', '\\|').replace('\n', ' ')
                detail = check['status']
                if check.get('reason'): detail += '：' + check['reason']
                if check.get('url'): detail += f"（[{check['form']} {check['filed']}]({check['url']})）"
                lines.append(f'| {label}：{text} | {detail} |')
        lines.append('')
    for c in watch['companies']:
        if not c['pages']: lines.append(f"- {c['ticker']}：{c['note']}")
    (ROOT / 'outputs/page-changes.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')

if __name__ == '__main__': main()
