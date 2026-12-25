"""Historical June 30 P/S using point-in-time filings and Yahoo closes.
TTM revenue = latest annual revenue plus current YTD less prior-year YTD.
Current universe introduces survivorship bias. Missing inputs are excluded.
"""
import json
from datetime import date
from pathlib import Path
from calibrate_dilution import load_facts, share_series, percentile
from calibrate_multiples import FINANCIALS, PEER_EXCLUDE

ROOT = Path(__file__).resolve().parents[1]
TAGS = ('RevenueFromContractWithCustomerExcludingAssessedTax', 'Revenues', 'SalesRevenueNet')

def ttm_revenue(facts, cutoff):
    for tag in TAGS:
        xs = facts.get('facts', {}).get('us-gaap', {}).get(tag, {}).get('units', {}).get('USD', [])
        periods = {}
        for x in xs:
            if not all(x.get(k) for k in ('start','end','filed')) or x['filed'] > cutoff or x['end'] > cutoff:
                continue
            key = (x['start'], x['end'])
            if key not in periods or x['filed'] > periods[key]['filed']: periods[key] = x
        annual = [x for x in periods.values() if 350 <= (date.fromisoformat(x['end'])-date.fromisoformat(x['start'])).days <= 380]
        if not annual: continue
        a = max(annual, key=lambda x: x['end'])
        after = [x for x in periods.values() if x['start'] > a['start'] and x['end'] > a['end'] and 30 <= (date.fromisoformat(x['end'])-date.fromisoformat(x['start'])).days <= 320 and abs((date.fromisoformat(x['start'])-date.fromisoformat(a['end'])).days) <= 10]
        if not after:
            # Annual figures are only a TTM proxy when the fiscal year just ended.
            return a['val'] if (date.fromisoformat(cutoff)-date.fromisoformat(a['end'])).days <= 100 else None
        y = max(after, key=lambda x: x['end'])
        duration = (date.fromisoformat(y['end'])-date.fromisoformat(y['start'])).days
        prior = [x for x in periods.values() if abs((date.fromisoformat(y['start'])-date.fromisoformat(x['start'])).days-365.25) <= 10 and abs((date.fromisoformat(x['end'])-date.fromisoformat(x['start'])).days-duration) <= 10]
        if prior: return a['val'] + y['val'] - max(prior, key=lambda x:x['filed'])['val']
        return None
    return None

def calculate(companies, facts, prices, span=range(2019, 2026)):
    years = {}
    for year in span:
        cutoff = f'{year}-06-30'; rows = {}; missing = {}
        for r in companies:
            t = r['ticker']
            if t in PEER_EXCLUDE: continue
            series = prices.get(t, {}); dates = [d for d in series if d <= cutoff and (date.fromisoformat(cutoff)-date.fromisoformat(d)).days <= 7]
            tag, shares = share_series(facts.get(t) or {}, cutoff); rev = ttm_revenue(facts.get(t) or {}, cutoff)
            if not dates or not shares or not rev or rev <= 0:
                missing[t] = 'missing recent close, filed shares or positive TTM revenue'; continue
            pd = max(dates); value = series[pd]*shares[-1][1]/rev
            if value >= 50:
                missing[t] = 'P/S >= 50 excluded under current peer rule'; continue
            rows[t] = {'ps': value, 'price': series[pd], 'priceDate': pd, 'shares': shares[-1][1], 'sharesDate': shares[-1][0], 'sharesTag': tag, 'ttmRevenue': rev}
        vals = [r['ps'] for r in rows.values()]
        years[str(year)] = {'peers': rows, 'excluded': missing, 'count': len(vals), 'q1': percentile(vals,.25) if vals else None, 'median': percentile(vals,.5) if vals else None, 'q3': percentile(vals,.75) if vals else None}
    return {'method': __doc__, 'comparisonMultiple': 8.6, 'years': years}

def _after(splits, day):
    f = 1.0
    for d, r in splits.items():
        if d > day:
            f *= r
    return f


EARLY = range(2015, 2019)  # added 2026-12-25 for the early gate-backtest dates; 2019 onward is never recomputed by --early


def main():
    import sys
    import yfinance as yf
    early = '--early' in sys.argv
    span, start, end = (EARLY, '2015-06-20', '2018-07-01') if early else (range(2019, 2026), '2019-06-20', '2025-07-01')
    companies = json.loads(FINANCIALS.read_text())['companies']; facts = load_facts(companies); prices = {}
    for r in companies:
        t = r['ticker']
        if t in PEER_EXCLUDE: continue
        try:
            frame = yf.download(t, start=start, end=end, auto_adjust=False, progress=False)
            close = frame['Close']; close = close.iloc[:,0] if getattr(close,'ndim',1)>1 else close
            prices[t] = {i.date().isoformat():float(v) for i,v in close.dropna().items()}
            if early:  # Yahoo closes carry later splits; filed share counts do not. Undo the splits (amendment 2026-12-25).
                splits = {i.date().isoformat(): float(r) for i, r in yf.Ticker(t).splits.items() if r and r > 0}
                prices[t] = {d: v * _after(splits, d) for d, v in prices[t].items()}
        except Exception as exc: print(f'{t}: prices unavailable ({type(exc).__name__})')
    result = calculate(companies, facts, prices, span)
    path = ROOT/'state/exit-multiple-history.json'
    if early:  # add the early years, keep every stored year as it was
        stored = json.loads(path.read_text())
        result = {**stored, 'years': {**result['years'], **stored['years']}}
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
    lines = ['# 退出倍数历史检验', '', '当前同行名单存在幸存者偏差；Yahoo 收盘价可能经过拆股调整，而历史股数未统一调整，拆股公司需人工核对；股数和收入仅使用当日已提交文件。当前比较值 8.6x 为近似值，历史样本不足或数据缺失时不能据此推断。', '', '| 年份 | 样本数 | 25分位 | 中位数 | 75分位 | 中位数相对8.6x |', '|---|---:|---:|---:|---:|---:|']
    fmt = lambda x: f'{x:.2f}x' if x is not None else '缺失'
    for y,r in result['years'].items(): lines.append(f"| {y} | {r['count']} | {fmt(r['q1'])} | {fmt(r['median'])} | {fmt(r['q3'])} | {fmt(r['median']-8.6 if r['median'] is not None else None)} |")
    (ROOT/'outputs/exit-multiple-history.md').write_text('\n'.join(lines)+'\n')
if __name__ == '__main__': main()
