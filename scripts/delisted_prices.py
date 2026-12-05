"""Find documented delisting outcomes for backtest companies with missing prices.

Requires SEC_USER_AGENT. Only completed acquisitions with explicit cash consideration
in the completion filing are priced; filing dates are used as event-date proxies.
"""
import json
import os
import re
import time
from datetime import date
from pathlib import Path
from urllib.request import Request, urlopen

import gate_backtest as gb
import gate_backtest_report as report

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'state/gate-backtest/delisted-prices.json'


def _context():
    # The system CA bundle, as beneficiary_mapper.http_json uses (the venv's Python has no default CA path).
    import ssl
    ca = Path('/etc/ssl/cert.pem')
    return ssl.create_default_context(cafile=str(ca) if ca.exists() else None)


def fetch(url, agent):
    time.sleep(0.12)
    with urlopen(Request(url, headers={'User-Agent': agent}), timeout=30, context=_context()) as response:
        return response.read().decode('utf-8', errors='replace')


def rows(block, cik):
    forms = block.get('form', [])
    for i, form in enumerate(forms):
        def field(name):
            values = block.get(name, [])
            return values[i] if i < len(values) else ''
        accession = field('accessionNumber').replace('-', '')
        doc = field('primaryDocument')
        if not accession or not doc:
            continue
        yield {'form': form.upper(), 'date': field('filingDate'), 'items': field('items'),
               'url': f'https://www.sec.gov/Archives/edgar/data/{int(cik)}/{accession}/{doc}'}


def classify(filings, get_text):
    filings = sorted(filings, key=lambda x: x['date'], reverse=True)
    for f in filings:
        if f['form'] == '8-K' and re.search(r'\b1\.03\b', f['items']):
            return dict(kind='bankrupt', date=f['date'], price=0, source=f['url'],
                        note='8-K Item 1.03；破产后价格假设为 0，日期为申报日。')
    for f in filings:
        if f['form'] != '8-K' or not re.search(r'\b2\.01\b', f['items']):
            continue
        try:
            text = re.sub(r'<[^>]+>', ' ', get_text(f['url']))
            text = re.sub(r'\s+', ' ', text.replace('&nbsp;', ' '))
        except Exception:
            continue
        # Require completion and per-share cash in the same short passage, to avoid
        # treating an announced or terminated transaction as a completed sale.
        for m in re.finditer(r'\$\s*([\d,]+(?:\.\d{1,2})?)\s+per\s+share\s+in\s+cash', text, re.I):
            context = text[max(0, m.start()-500):m.end()+500]
            if (re.search(r'\b(completed|consummated|closed|completion of)\b', context, re.I)
                    and not re.search(r'\b(terminated|not completed|will be completed)\b', context, re.I)):
                return dict(kind='acquired', date=f['date'], price=float(m.group(1).replace(',', '')),
                            source=f['url'], note='现金对价；完成日期以完成交易的 8-K 申报日近似。')
    for f in filings:
        if re.match(r'^(25(?:-NSE)?|15-12[BG])(?:/A)?$', f['form']):
            return dict(kind='delisted', date=f['date'], price=None, source=f['url'],
                        note='摘牌或终止注册申报；最终价格未知，日期为申报日。')
    return dict(kind='unknown', date='', price=None, source='', note='未找到可核实的结局；可能仍在交易或文件未能读取。')


def outcome(cik, agent, fetcher=fetch):
    base = 'https://data.sec.gov/submissions/'
    data = json.loads(fetcher(base + f'CIK{int(cik):010d}.json', agent))
    filings = list(rows(data.get('filings', {}).get('recent', {}), cik))
    for item in data.get('filings', {}).get('files', []):
        block = json.loads(fetcher(base + item['name'], agent))
        filings.extend(rows(block, cik))
    return classify(filings, lambda url: fetcher(url, agent))


def missing_companies(snapshots, prices):
    result = {}
    for snap in snapshots:
        for company in snap['companies']:
            ticker = company['ticker']
            series = prices.get(ticker, {})
            base = max((d for d in series if d <= snap['as_of']), default=None)
            if base is None or (date.fromisoformat(snap['as_of']) - date.fromisoformat(base)).days > 7:
                result[ticker] = company['cik']
    return result


def main():
    agent = os.environ.get('SEC_USER_AGENT')
    if not agent:
        raise SystemExit('SEC_USER_AGENT 未设置，未查询 SEC。')
    snapshots = [gb.load_snapshot(d) for d in gb.DATES if gb.snapshot_path(d).exists()]
    tickers = [c['ticker'] for s in snapshots for c in s['companies']]
    prices = report.closes(tickers, min(s['as_of'] for s in snapshots)[:4] + '-01-01')
    results = {}
    for ticker, cik in sorted(missing_companies(snapshots, prices).items()):
        try:
            results[ticker] = outcome(cik, agent)
        except Exception as exc:
            results[ticker] = dict(kind='unknown', date='', price=None, source='', note=f'SEC 查询失败：{type(exc).__name__}')
    OUTPUT.write_text(json.dumps(results, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'已处理 {len(results)} 个代码')


if __name__ == '__main__':
    main()
