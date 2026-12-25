"""Historical gate snapshots. No model calls. See state/gate-backtest/README.md."""
from __future__ import annotations
import argparse
import json
import os
from datetime import date, timedelta
from pathlib import Path
from statistics import mean
import ai_medicine_universe_screen as screen
import beneficiary_mapper as mapper

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / 'state' / 'gate-backtest'
FIRST_DATES = ('2019-06-30', '2020-06-30', '2021-06-30', '2021-12-31', '2022-06-30', '2022-12-31', '2023-06-30', '2023-12-31', '2024-06-30', '2025-06-30')
# Quarterly from 2019 to 2025 (added 2026-12-16, graded after the rules were frozen): a fresh test of the same rules.
DATES = tuple(sorted({f"{y}-{md}" for y in range(2019, 2026) for md in ("03-31", "06-30", "09-30", "12-31")}))
NEW_DATES = tuple(d for d in DATES if d not in FIRST_DATES)
# 2016-2018 (added 2026-12-25, pre-registered; history never looked at before): the earliest out-of-sample test.
EARLY_DATES = tuple(sorted({f"{y}-{md}" for y in range(2016, 2019) for md in ("03-31", "06-30", "09-30", "12-31")}))
ALL_DATES = EARLY_DATES + DATES


def agent():
    # SEC's submissions API needs a contact; it comes only from the command line (never stored in a file).
    return os.getenv('SEC_USER_AGENT') or mapper.DEFAULT_AGENT


def snapshot_path(as_of):
    day = date.fromisoformat(as_of).isoformat()
    return DIR / (day + '.json')


def load_snapshot(as_of):
    return json.loads(snapshot_path(as_of).read_text(encoding='utf-8'))


def save_gates(as_of, ticker, gates):
    if not isinstance(gates, dict):
        raise ValueError('gates must be an object')
    snapshot = load_snapshot(as_of)
    matches = [c for c in snapshot['companies'] if c['ticker'].upper() == ticker.upper()]
    if len(matches) != 1:
        raise ValueError('ticker must identify exactly one company')
    matches[0]['gates'] = gates
    snapshot_path(as_of).write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def historical_filings(cik, as_of, fetch=mapper.http_json):
    subs = fetch(f'https://data.sec.gov/submissions/CIK{int(cik):010d}.json', agent())
    filings = subs.get('filings', {})
    blocks = [filings.get('recent', {})]
    for item in filings.get('files', []):
        # Older archive blocks may contain the latest filing before the cutoff.
        if item.get('filingFrom', '0000') <= as_of:
            blocks.append(fetch('https://data.sec.gov/submissions/' + item['name'], agent()))
    rows = []
    for block in blocks:
        for form, accession, doc, filed in zip(block.get('form', []), block.get('accessionNumber', []), block.get('primaryDocument', []), block.get('filingDate', [])):
            if form in ('10-K', '10-Q') and filed <= as_of:
                rows.append({'form': form, 'filed': filed, 'url': mapper.filing_url(str(int(cik)), accession + ':' + doc)})
    return [max((r for r in rows if r['form'] == form), key=lambda r: (r['filed'], r['url'])) for form in ('10-K', '10-Q') if any(r['form'] == form for r in rows)]


def build_snapshot(as_of, fetch=mapper.http_json):
    end = date.fromisoformat(as_of)
    start = end - timedelta(days=455)
    medical, owned, hits = {}, set(), {}
    for query, _ in screen.QUERIES:
        for key, row in mapper.aggregate(screen.search_all(query, start, end, forms='10-K,10-Q', fetch=fetch)).items():
            medical.setdefault(key, row)
            hits[key] = hits.get(key, 0) + 1
    for query in screen.OWNERSHIP_QUERIES:
        owned.update(mapper.aggregate(screen.search_all(query, start, end, forms='10-K,10-Q', fetch=fetch)))
    candidates = [dict(r, phraseHits=hits[k]) for k, r in medical.items() if k in owned and r.get('cik') and r.get('ticker')]
    # Most AI-medicine phrase pairs first (as written then, so no look-ahead), not alphabetical: a ticker cap by letter
    # would fill the sample with A-names.
    candidates.sort(key=lambda r: (-r['phraseHits'], r['ticker'], r['cik']))
    companies = []
    for row in candidates[:40]:
        companies.append({'ticker': row['ticker'], 'cik': row['cik'], 'company': row['name'],
                          'filings': historical_filings(row['cik'], as_of, fetch), 'phraseHits': row['phraseHits'], 'gates': {},
                          'later_delisted': None})
    return {'as_of': as_of, 'selection': 'SEC historical medical and ownership phrase intersection; top 40 by medical phrase pairs',
            'candidates_before_cap': len(candidates), 'delisting_status': 'unknown: requires historical listing verification', 'companies': companies}


def evaluate(snapshot, prices):
    """Calendar-year horizons; compare both series on the same XBI trading dates.

    later_delisted must be independently established. Missing prices are not treated
    as delisting; a verified delisting carries its final close to the horizon.
    Gates use an explicit decision key supplied by the reviewer.
    """
    as_of = snapshot['as_of']; result = {}
    xbi = prices.get('XBI', {})
    base_days = sorted(d for d in xbi if d <= as_of)
    for years in (1, 2, 3):
        cutoff = date.fromisoformat(as_of).replace(year=date.fromisoformat(as_of).year + years).isoformat()
        target_days = sorted(d for d in xbi if d >= cutoff)
        groups = {k: [] for k in ('research-ready', 'watch', 'other')}
        if base_days and target_days:
            base_day, target_day = base_days[-1], target_days[0]
            for c in snapshot['companies']:
                decision = c.get('gates', {}).get('decision')
                if decision is None: continue
                group = decision if decision in ('research-ready', 'watch') else 'other'
                series = prices.get(c['ticker'], {})
                if base_day not in series: continue
                if target_day in series:
                    final_day = target_day; delisted = False
                elif c.get('later_delisted') is True:
                    days = sorted(d for d in series if base_day < d <= target_day)
                    if not days: continue
                    final_day = days[-1]; delisted = True
                else: continue
                excess = series[final_day] / series[base_day] - xbi[target_day] / xbi[base_day]
                groups[group].append({'ticker': c['ticker'], 'excess': excess, 'last_price_date': final_day, 'delisted': delisted})
        result[str(years)] = {name: {'sample_size': len(rows), 'status': '样本不足' if len(rows) < 30 else '成熟',
                         **({'mean_excess': mean(r['excess'] for r in rows), 'hit_rate': mean(r['excess'] > 0 for r in rows)} if len(rows) >= 30 else {}), 'samples': rows} for name, rows in groups.items()}
    return result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument('--as-of', choices=ALL_DATES, action='append'); args = parser.parse_args()
    DIR.mkdir(parents=True, exist_ok=True)
    for day in args.as_of or DATES:
        path = snapshot_path(day)
        if path.exists(): raise SystemExit(f'{path} already exists; refusing to overwrite gates')
        data = build_snapshot(day)
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print(day, len(data['companies']), 'delisting count unknown')

if __name__ == '__main__': main()
