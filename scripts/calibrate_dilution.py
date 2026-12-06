"""Annual share growth excludes the first 12 months after the first SEC filing
and intervals with a >15% jump and an acquisition filing. At least two years
of post-IPO observations are required; use the peer median otherwise. Peer
observations are winsorized to [0, 15%] before quartiles; own growth is floored
at zero. Bear/base/bull are max(base, Q3), own growth or median, min(base, Q1).
Filing dates approximate listing and acquisition dates, not transaction proof.
"""
from __future__ import annotations
import json
import statistics
import os
import urllib.request
from small_cap_stage import _opener
from datetime import date
from pathlib import Path
from calibrate_multiples import FINANCIALS, INDUSTRY, PEER_EXCLUDE
from small_cap_stage import companyfacts

ROOT = Path(__file__).resolve().parents[1]

def share_series(facts, as_of=None, for_growth=False):
    cutoff = as_of or date.today().isoformat()
    fallback = (None, [])
    for taxonomy, tag in [('dei', 'EntityCommonStockSharesOutstanding'), ('us-gaap', 'WeightedAverageNumberOfDilutedSharesOutstanding'), ('us-gaap', 'WeightedAverageNumberOfSharesOutstandingBasic')]:
        records = facts.get('facts', {}).get(taxonomy, {}).get(tag, {}).get('units', {}).get('shares', [])
        by_end = {}
        for x in records:
            if not x.get('end') or not x.get('filed') or x['end'] > cutoff or x['filed'] > cutoff or x.get('val', 0) <= 0:
                continue
            if x.get('start'):
                days = (date.fromisoformat(x['end']) - date.fromisoformat(x['start'])).days
                if not 350 <= days <= 380:
                    continue
            if x['end'] not in by_end or x['filed'] > by_end[x['end']]['filed']:
                by_end[x['end']] = x
        if by_end:
            series = [(d, by_end[d]['val']) for d in sorted(by_end)]
            if not fallback[1]: fallback = (tag, series)
            if not for_growth or share_growth(series, 3) is not None:
                return tag, series
    return fallback

def share_growth(series, years):
    if not series:
        return None
    end, value = series[-1]
    end_date = date.fromisoformat(end)
    candidates = [(abs((end_date - date.fromisoformat(d)).days - years * 365.2425), d, v) for d, v in series[:-1]]
    if not candidates:
        return None
    gap, start, old = min(candidates)
    if gap > 183:
        return None
    elapsed = (end_date - date.fromisoformat(start)).days / 365.2425
    return (value / old) ** (1 / elapsed) - 1

def percentile(values, p):
    values = sorted(values)
    pos = (len(values)-1)*p
    i = int(pos)
    return values[i] + (values[min(i+1, len(values)-1)]-values[i])*(pos-i)

def cleaned_history(series, filings):
    """Remove IPO conversion and acquisition jumps, retaining elapsed time."""
    eligible = [f['date'] for f in filings if f['form'] in ('10-K', '10-Q', '424B4')]
    if not eligible:
        return [], [], 'listing filing unavailable'
    ipo = date.fromisoformat(min(eligible))
    # Calendar year, including leap-day listings.
    try:
        threshold = ipo.replace(year=ipo.year + 1)
    except ValueError:
        threshold = ipo.replace(year=ipo.year + 1, day=28)
    filtered = [(d, v) for d, v in series if date.fromisoformat(d) >= threshold]
    if not filtered:
        return [], [], 'insufficient post-listing history'
    adjusted = [filtered[0]]
    excluded = []
    factor = 1.0
    for (previous_date, previous), (d, value) in zip(filtered, filtered[1:]):
        matches = [f for f in filings if previous_date < f['date'] <= d and
                   (f['form'] in ('S-4', '425') or
                    (f['form'] == '8-K' and '2.01' in f.get('items', '')))]
        if value / previous > 1.15 and matches:
            factor *= previous / value
            excluded.append(matches[0]['date'][:4])
        adjusted.append((d, value * factor))
    return adjusted, excluded, ''

def post_listing_growth(series, years):
    result = share_growth(series, years)
    if result is not None or years != 3 or len(series) < 2:
        return result
    elapsed = (date.fromisoformat(series[-1][0]) - date.fromisoformat(series[0][0])).days / 365.2425
    if 2 <= elapsed < 2.5:
        return (series[-1][1] / series[0][1]) ** (1 / elapsed) - 1
    return None

def calibrate(companies, facts, filings=None):
    filings = filings or {}
    histories = {}
    for row in companies:
        t = row['ticker']
        # Select a comparable taxonomy after filtering, not before it.
        tag, series = share_series(facts.get(t) or {}, for_growth=True)
        adjusted, excluded, reason = cleaned_history(series, filings.get(t, []))
        histories[t] = {'tag': tag, 'observations': series, 'adjustedObservations': adjusted,
                        'excludedAcquisitionYears': excluded, 'historyNote': reason,
                        'threeYear': post_listing_growth(adjusted, 3),
                        'fiveYear': share_growth(adjusted, 5)}
    out = {}
    for row in companies:
        t = row['ticker']; h = histories[t]
        def peer_value(v): return min(.15, max(0, v))
        group = [peer_value(v['threeYear']) for name,v in histories.items() if name != t and name not in PEER_EXCLUDE and INDUSTRY.get(t) and INDUSTRY.get(name) == INDUSTRY[t] and v['threeYear'] is not None]
        scope = 'same industry peers'
        if not group:
            group = [peer_value(v['threeYear']) for name,v in histories.items() if name != t and name not in PEER_EXCLUDE and v['threeYear'] is not None]
            scope = 'AI-medicine peers'
        if not group:
            out[t] = {**h, 'bear': None, 'base': None, 'bull': None, 'basis': {'base': 'Insufficient company and peer history', 'bear': 'No peer history', 'bull': 'No peer history'}}
            continue
        own = h['threeYear']; base = max(0, own) if own is not None else statistics.median(group)
        q1, q3 = percentile(group, .25), percentile(group, .75)
        own_note = ('company post-listing CAGR' + ('; negative share growth (buybacks or other causes) floored to 0' if own < 0 else '')) if own is not None else f'{scope} median; company history unavailable or less than 2 years after listing'
        if h['excludedAcquisitionYears']:
            own_note += '; ' + '、'.join(f'剔除 {year} 年换股收购' for year in sorted(set(h['excludedAcquisitionYears'])))
        out[t] = {**h, 'peerGroup': scope, 'peerCount': len(group), 'peerQuartiles': {'q1': q1, 'median': statistics.median(group), 'q3': q3}, 'base': base, 'bear': max(base,q3), 'bull': min(base,q1), 'basis': {'base': own_note, 'bear': f'max of base and {scope} 75th percentile (peers capped at 15%)', 'bull': f'min of base and {scope} 25th percentile (peers capped at 15%)'}}
    return {'asOf': date.today().isoformat(), 'method': __doc__, 'companies': out}

def filing_rows(block):
    return [{'form': form, 'date': d, 'items': items} for form, d, items in zip(
        block.get('form', []), block.get('filingDate', []),
        block.get('items', [''] * len(block.get('form', [])))) if d]

def load_filings(companies):
    agent = os.environ.get('SEC_USER_AGENT')
    if not agent:
        raise RuntimeError('SEC_USER_AGENT 未设置，无法核实上市和收购申报')
    ticker_data = json.loads((ROOT/'state/sec-company-tickers.json').read_text())
    ciks = {r['ticker']: r['cik_str'] for r in ticker_data.values()}
    result = {}
    opener = _opener()
    def fetch(url):
        req = urllib.request.Request(url, headers={'User-Agent': agent, 'Accept-Encoding': 'identity'})
        with opener.open(req, timeout=40) as response:
            return json.load(response)
    for row in companies:
        ticker = row['ticker']
        if ticker not in ciks:
            raise RuntimeError(f'{ticker}: CIK unavailable')
        data = fetch(f"https://data.sec.gov/submissions/CIK{int(ciks[ticker]):010d}.json")
        blocks = [data['filings']['recent']]
        for item in data['filings'].get('files', []):
            blocks.append(fetch('https://data.sec.gov/submissions/' + item['name']))
        result[ticker] = [r for block in blocks for r in filing_rows(block)]
    return result

def load_facts(companies):
    # Read the shared cache only: refreshing it would modify files outside T21's scope.
    return {r['ticker']: companyfacts(r['ticker'], '0', False) for r in companies}

def main():
    companies = json.loads(FINANCIALS.read_text())['companies']
    result = calibrate(companies, load_facts(companies), load_filings(companies))
    (ROOT/'state/dilution-calibration.json').write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
    lines = ['# 稀释率校准', '', '上市满一年后取股数，剔除符合条件的收购跳增；同行缩尾至 0–15%。基准价值方向仅反映稀释变化，其他假设不变。', '', '| 股票 | 人工 悲观/基准/乐观 | 校准 悲观/基准/乐观 | 基准稀释变化及每股价值方向 | 基准依据 |', '|---|---|---|---|---|']
    fmt = lambda x: f'{x:.1%}' if x is not None else '缺失'
    for row in companies:
        t = row['ticker']; r = result['companies'][t]
        cases = row.get('scenario_inputs', {}).get('cases', {})
        manual = [cases.get(n, {}).get('annual_share_dilution') for n in ('bear','base','bull')]
        calibrated = [r[n] for n in ('bear','base','bull')]
        if manual[1] is None or r['base'] is None:
            direction = '缺失'
        else:
            delta = r['base'] - manual[1]
            direction = f"{delta:+.1%}；每股价值{'下降' if delta > 0 else '上升' if delta < 0 else '不变'}"
        lines.append(f"| {t} | {' / '.join(map(fmt, manual))} | {' / '.join(map(fmt, calibrated))} | {direction} | {r['basis']['base']} |")
    (ROOT/'outputs/dilution-calibration.md').write_text('\n'.join(lines)+'\n')
if __name__ == '__main__': main()
