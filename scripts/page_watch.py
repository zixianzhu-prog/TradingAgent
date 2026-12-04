#!/usr/bin/env python3
"""Monitor configured company pages; snapshots are only advanced after successful extraction."""
import hashlib
import json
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

def run(watchlist, snapshot_dir, fetch):
    snapshot_dir.mkdir(parents=True, exist_ok=True)
    records = []
    for company in watchlist['companies']:
        for page in company['pages']:
            ticker, kind, url = company['ticker'], page['type'], page['url']
            record = {'ticker': ticker, 'type': kind, 'url': url, 'suggestedGates': GATES[kind]}
            path = snapshot_dir / (ticker + '-' + hashlib.sha256(url.encode()).hexdigest()[:16] + '.json')
            try:
                new = sentences(fetch(url))
                if not new:
                    raise ValueError('正文为空，未更新快照')
                old = json.loads(path.read_text(encoding='utf-8'))['sentences'] if path.exists() else None
                record.update(compare(old, new, kind))
                path.write_text(json.dumps({'url': url, 'sentences': new}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
            except Exception as exc:
                record.update({'status': 'error', 'error': str(exc), 'added': [], 'removed': []})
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
    output = {'checkedAt': datetime.now(timezone.utc).isoformat(), 'pages': records}
    (ROOT / 'state/page-changes.json').write_text(json.dumps(output, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    lines = ['# 官网页面变化', '', '首次抓取只建立基线；改版需人工查看，不作为事件。句子变化须人工核实。', '']
    for r in records:
        lines += [f"## {r['ticker']} · {r['type']}", '', f"[{r['url']}]({r['url']}) · {r['status']} · 建议复核：{', '.join(r['suggestedGates'])}", '']
        if r['status'] == 'redesign': lines += ['改版，需人工看。', '']
        if r['status'] == 'error': lines += [f"抓取失败：{r['error']}", '']
        for label, key in [('新增', 'added'), ('删除', 'removed')]:
            lines += [f'- {label}：{s}' for s in r[key]]
        lines.append('')
    for c in watch['companies']:
        if not c['pages']: lines.append(f"- {c['ticker']}：{c['note']}")
    (ROOT / 'outputs/page-changes.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')

if __name__ == '__main__': main()
