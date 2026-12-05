"""Calibrate annual dilution uniformly: base is the company's 3-year share CAGR,
else its same-Damodaran-industry peer median (or the AI-medicine peer median if
no industry observations). Bear is max(base, peer 75th percentile); bull is
min(base, peer 25th percentile). Negative growth is floored at zero and noted.
Use comparable share series and observations approximately 3 or 5 years apart.
"""
from __future__ import annotations
import json
import statistics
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

def calibrate(companies, facts):
    histories = {}
    for row in companies:
        t = row['ticker']; tag, series = share_series(facts.get(t) or {}, for_growth=True)
        histories[t] = {'tag': tag, 'observations': series, 'threeYear': share_growth(series, 3), 'fiveYear': share_growth(series, 5)}
    all_peers = [max(0, h['threeYear']) for t,h in histories.items() if t not in PEER_EXCLUDE and h['threeYear'] is not None]
    out = {}
    for row in companies:
        t = row['ticker']; h = histories[t]
        group = [max(0, v['threeYear']) for name,v in histories.items() if name != t and name not in PEER_EXCLUDE and INDUSTRY.get(t) and INDUSTRY.get(name) == INDUSTRY[t] and v['threeYear'] is not None]
        scope = 'same industry peers'
        if not group:
            group = [max(0, v['threeYear']) for name,v in histories.items() if name != t and name not in PEER_EXCLUDE and v['threeYear'] is not None]
            scope = 'AI-medicine peers'
        if not group:
            out[t] = {**h, 'bear': None, 'base': None, 'bull': None, 'basis': {'base': 'Insufficient company and peer history', 'bear': 'No peer history', 'bull': 'No peer history'}}
            continue
        own = h['threeYear']; base = max(0, own) if own is not None else statistics.median(group)
        q1, q3 = percentile(group, .25), percentile(group, .75)
        own_note = ('company 3-year CAGR' + ('; negative share growth (buybacks or other causes) floored to 0' if own < 0 else '')) if own is not None else f'{scope} median; company 3-year history unavailable'
        out[t] = {**h, 'peerGroup': scope, 'peerCount': len(group), 'peerQuartiles': {'q1': q1, 'median': statistics.median(group), 'q3': q3}, 'base': base, 'bear': max(base,q3), 'bull': min(base,q1), 'basis': {'base': own_note, 'bear': f'max of base and {scope} 75th percentile', 'bull': f'min of base and {scope} 25th percentile'}}
    return {'asOf': date.today().isoformat(), 'method': __doc__, 'companies': out}

def load_facts(companies):
    # Read the shared cache only: refreshing it would modify files outside T21's scope.
    return {r['ticker']: companyfacts(r['ticker'], '0', False) for r in companies}

def main():
    companies = json.loads(FINANCIALS.read_text())['companies']
    result = calibrate(companies, load_facts(companies))
    (ROOT/'state/dilution-calibration.json').write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
    lines = ['# 稀释率校准', '', '同业按 Damodaran 行业，行业无可用同业时用 AI 医疗同行；负增长按零计。缓存数据，需核验。', '', '| 股票 | 3年 | 5年 | 悲观 | 基准 | 乐观 | 基准依据 |', '|---|---:|---:|---:|---:|---:|---|']
    fmt = lambda x: f'{x:.1%}' if x is not None else '缺失'
    for t, r in result['companies'].items():
        lines.append(f"| {t} | {fmt(r['threeYear'])} | {fmt(r['fiveYear'])} | {fmt(r['bear'])} | {fmt(r['base'])} | {fmt(r['bull'])} | {r['basis']['base']} |")
    (ROOT/'outputs/dilution-calibration.md').write_text('\n'.join(lines)+'\n')
if __name__ == '__main__': main()
