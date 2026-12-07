"""Cross-check actionable tickets. Network providers are injectable; no credentials are persisted."""
import csv
import io
import json
import os
import sys
from datetime import datetime, timezone, date
from pathlib import Path
from urllib.request import Request, urlopen

sys.path.insert(0, str(Path(__file__).resolve().parent))
import small_cap_stage as scs

ROOT = Path(__file__).resolve().parent.parent
WEB_AGENT = 'serenity-ticket-verification/1.0'


def read(path):
    return json.loads((ROOT / path).read_text(encoding='utf-8'))


def request(url, agent):
    import ssl
    ca = Path('/etc/ssl/cert.pem')   # the venv Python lacks a CA bundle; use the system one (as beneficiary_mapper does)
    context = ssl.create_default_context(cafile=str(ca) if ca.exists() else None)
    with urlopen(Request(url, headers={'User-Agent': agent}), timeout=20, context=context) as response:
        return response.read().decode('utf-8')


class Providers:
    def stooq(self, ticker):
        rows = list(csv.DictReader(io.StringIO(request('https://stooq.com/q/d/l/?s=' + ticker.lower().replace('.', '-') + '.us&i=d', WEB_AGENT))))
        return {r['Date']: float(r['Close']) for r in rows if r.get('Date') and r.get('Close')}

    def yahoo(self, ticker):
        import yfinance as yf
        stock = yf.Ticker(ticker)
        history = stock.history(period='1mo', auto_adjust=False)
        return ({str(i.date()): float(row['Close']) for i, row in history.iterrows()}, stock.info.get('sharesOutstanding'))

    def sec(self, cik, agent):
        return json.loads(request(f'https://data.sec.gov/api/xbrl/companyfacts/CIK{int(cik):010d}.json', agent))


def compare(a, b, threshold, reason=None):
    result = {'sourceA': a, 'sourceB': b, 'difference': None, 'status': '无法核对'}
    if reason:
        result['note'] = reason
    if a.get('value') is not None and b.get('value') is not None and not reason:
        av, bv = a['value'], b['value']
        diff = abs(av - bv) / abs(av) if av else (0 if bv == 0 else None)
        result['difference'] = diff
        result['status'] = ('通过' if diff <= threshold + 1e-12 else '不通过') if diff is not None else '无法核对'
    return result


def ttm_revenue(facts):
    vals = [x for tag in scs.REVENUE for x in scs._facts(facts, (tag,)) if scs._days(x)]
    annual = scs._latest_by_end(vals, lambda x: 350 <= scs._days(x) <= 380)
    if not annual:
        return None, None
    end = max(annual)
    a = annual[end]
    # Latest annual plus current YTD less comparable prior YTD, if available.
    ytd = [x for x in vals if x['end'] > end and x.get('start') and 80 <= scs._days(x) < 350]
    if not ytd:
        return a['val'] / 1e6, end
    current = max(ytd, key=lambda x: (x['end'], scs._days(x), x['filed']))
    candidates = [x for x in vals if x.get('start') and abs((date.fromisoformat(current['end']) - date.fromisoformat(x['end'])).days - 365) <= 8 and abs(scs._days(x) - scs._days(current)) <= 8]
    if not candidates:
        return None, current['end']
    prior = max(candidates, key=lambda x: x['filed'])
    return (a['val'] + current['val'] - prior['val']) / 1e6, current['end']


def model_limit(fin, rn):
    if fin and (m := fin.get('scenario_model')) and m.get('cases'):
        try:
            years = m['horizon_years']; shares = fin['shares'] / 1e6
            revenue = m['revenue_basis_m']; debt = m['net_debt_assumption_m']
            prices = []
            for name in ('base', 'bear'):
                c = m['cases'][name]
                ev = revenue * (1 + c['revenue_cagr']) ** years * c['terminal_multiple']
                if m['metric'] == 'ebitda': ev *= c['terminal_margin']
                equity = max(0, ev - debt)
                prices.append(round(equity / shares / (1 + c['annual_share_dilution']) ** years / (1 + m['safety_margin_policy'][name + '_min_return']) ** years, 2))
            return min(prices), 'state/ai-medicine-financial-scenarios.json: scenario_model'
        except (KeyError, TypeError, ZeroDivisionError):
            return None, '情景模型输入不完整'
    if rn:
        try:
            if rn['orderRange']['method'] == 'net cash':
                return round(max(0, rn['cashM'] - rn['orderRange']['debtM']) / rn['sharesM'], 2), 'state/rnpv-valuations.json: 净现金'
            if rn['orderRange']['method'] == 'rNPV':
                import rnpv_valuation as rv
                return rv.value(rn, rn['peakSalesM'], rv.economics_of(rn, int(rn['phase'])))['orderRange']['upper'], 'state/rnpv-valuations.json: rNPV'
        except (KeyError, TypeError, ZeroDivisionError, ValueError):
            pass
    return None, '估值模型输入不完整或方法未知'


def verify(tickets, financials, rnpvs, ciks, provider, sec_agent=None):
    out = []
    for t in tickets:
        p, limit = t.get('price'), t.get('limitPrice')
        if t.get('action') not in ('buy', 'starter') and not (t.get('action') == 'wait' and p and limit and 0 < p / limit - 1 <= .20):
            continue
        ticker = t['ticker']; fin = financials.get(ticker); rn = rnpvs.get(ticker)
        if fin and not (fin.get('scenario_model') or {}).get('cases'): fin = None
        try: yahoo, shares = provider.yahoo(ticker)
        except Exception: yahoo, shares = {}, None
        try: stooq = provider.stooq(ticker)
        except Exception: stooq = {}
        common = sorted(set(yahoo) & set(stooq))
        day = common[-1] if common else None
        checks = {'收盘价': compare({'source': 'yfinance 未复权收盘价', 'value': yahoo.get(day), 'date': day}, {'source': 'Stooq 收盘价', 'value': stooq.get(day), 'date': day}, .01, None if day else '没有同日收盘价')}
        facts = None
        if sec_agent and ciks.get(ticker):
            try: facts = provider.sec(ciks[ticker], sec_agent)
            except Exception: pass
        dei = ((facts or {}).get('facts', {}).get('dei', {}).get('EntityCommonStockSharesOutstanding', {}).get('units', {}).get('shares', []))
        latest = max(dei, key=lambda x: (x.get('end', ''), x.get('filed', ''))) if dei else None
        secshares = latest.get('val') if latest else None
        checks['流通股数'] = compare({'source': 'SEC dei:EntityCommonStockSharesOutstanding', 'value': secshares, 'date': latest.get('end') if latest else None}, {'source': 'yfinance sharesOutstanding', 'value': shares}, .05)
        cash = scs.runway(facts).get('cashM') if facts else None
        cashdate = scs.runway(facts).get('cashAsOf') if facts else None
        rev, revdate = ttm_revenue(facts) if facts else (None, None)
        modelcash = fin.get('cash_and_securities_m') if fin else (rn or {}).get('cashM')
        cashsource = 'state/ai-medicine-financial-scenarios.json: cash_and_securities_m' if fin else 'state/rnpv-valuations.json: cashM'
        checks['现金及短期投资'] = compare({'source': 'SEC XBRL 现金及短期投资（百万美元）', 'value': cash, 'date': cashdate}, {'source': cashsource, 'value': modelcash, 'date': fin.get('financial_date') if fin else None}, .05)
        modelrev = (fin.get('scenario_model') or {}).get('revenue_basis_m') if fin else (rn or {}).get('revenueM')
        revsource = 'state/ai-medicine-financial-scenarios.json: scenario_model.revenue_basis_m' if fin else 'state/rnpv-valuations.json: revenueM'
        checks['过去12个月收入'] = compare({'source': 'SEC XBRL TTM（百万美元）', 'value': rev, 'date': revdate}, {'source': revsource, 'value': modelrev}, .05)
        checks['过去12个月收入']['note'] = '模型收入为全年指引或季度年化，并非 TTM；差异需人工解释'
        calculated, source = model_limit(fin, rn)
        checks['限价'] = compare({'source': '单子 limitPrice', 'value': limit}, {'source': source, 'value': calculated}, 0.001)
        out.append({'ticker': ticker, 'action': t['action'], 'checks': checks})
    return out


def main():
    tickets = read('state/order-tickets.json')['tickets']
    fin = {x['ticker']: x for x in read('state/ai-medicine-financial-scenarios.json')['companies']}
    rn = {x['ticker']: x for x in read('state/rnpv-valuations.json')['companies']}
    ciks = {x['ticker']: x['cik_str'] for x in read('state/sec-company-tickers.json').values()}
    rows = verify(tickets, fin, rn, ciks, Providers(), os.environ.get('SEC_USER_AGENT'))
    data = {'generatedAt': datetime.now(timezone.utc).isoformat(), 'tickets': rows}
    (ROOT / 'state/ticket-verification.json').write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    lines = ['# 下单前数据核对', '', '自动交叉核对不等于人工核验；限价重算不验证模型假设。金额单位为百万美元（限价和收盘价除外）。', '', '| 代码 | 项目 | 来源 A | 来源 B | 差异 | 结果 |', '|---|---|---|---|---|---|']
    for row in rows:
        for name, c in row['checks'].items():
            a, b = c['sourceA'], c['sourceB']; diff = c['difference']
            status = '**不通过 🔴**' if c['status'] == '不通过' else c['status']
            lines.append(f"| {row['ticker']} | {name} | {a['source']}: {a['value']} ({a.get('date') or '日期未知'}) | {b['source']}: {b['value']} ({b.get('date') or '日期未知'}) | {diff:.2%} | {status} |" if diff is not None else f"| {row['ticker']} | {name} | {a['source']}: {a['value']} | {b['source']}: {b['value']} | — | {status} {c.get('note', '')} |")
    (ROOT / 'outputs/ticket-verification.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')

if __name__ == '__main__':
    main()
