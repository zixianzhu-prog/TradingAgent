"""Cross-check actionable tickets. Network providers are injectable; no credentials are persisted."""
import json
import os
import sys
from datetime import datetime, timezone, date, timedelta
from pathlib import Path
from urllib.request import Request, urlopen

sys.path.insert(0, str(Path(__file__).resolve().parent))
import small_cap_stage as scs

ROOT = Path(__file__).resolve().parent.parent
WEB_AGENT = 'Mozilla/5.0 (compatible; serenity-ticket-verification/1.0)'


def read(path):
    return json.loads((ROOT / path).read_text(encoding='utf-8'))


def request(url, agent):
    import ssl
    ca = Path('/etc/ssl/cert.pem')   # the venv Python lacks a CA bundle; use the system one (as beneficiary_mapper does)
    context = ssl.create_default_context(cafile=str(ca) if ca.exists() else None)
    with urlopen(Request(url, headers={'User-Agent': agent}), timeout=20, context=context) as response:
        return response.read().decode('utf-8')


class Providers:
    def nasdaq(self, ticker):
        end = date.today()
        start = end - timedelta(days=45)
        url = (f'https://api.nasdaq.com/api/quote/{ticker}/historical?assetclass=stocks'
               f'&fromdate={start.isoformat()}&todate={end.isoformat()}&limit=30')
        payload = json.loads(request(url, WEB_AGENT))
        rows = payload['data']['tradesTable']['rows']
        return {datetime.strptime(r['date'], '%m/%d/%Y').date().isoformat():
                float(r['close'].replace('$', '').replace(',', '')) for r in rows}

    def yahoo(self, ticker):
        import yfinance as yf
        stock = yf.Ticker(ticker)
        history = stock.history(period='1mo', auto_adjust=False)
        return ({str(i.date()): float(row['Close']) for i, row in history.iterrows()}, stock.info.get('sharesOutstanding'))

    def sec(self, cik, agent):
        return json.loads(request(f'https://data.sec.gov/api/xbrl/companyfacts/CIK{int(cik):010d}.json', agent))


TODAY = None   # set by main(); fixed-date fixtures in tests skip the staleness guard


def compare(a, b, threshold, reason=None):
    result = {'sourceA': a, 'sourceB': b, 'difference': None, 'status': '无法核对'}
    if reason:
        result['note'] = reason
    if a.get('value') is not None and b.get('value') is not None and not reason:
        av, bv = a['value'], b['value']
        # Guards (Claude, 12-07): values from different period ends, stale SEC data, or a unit mismatch are not
        # comparable, so they are "cannot check", never "fail".
        da, db = a.get('date'), b.get('date')
        try:
            if da and db and abs((date.fromisoformat(str(da)[:10]) - date.fromisoformat(str(db)[:10])).days) > 45:
                result['note'] = f'两边期末日期不同（{da} / {db}），不能直接比较'
                return result
            if TODAY and da and (TODAY - date.fromisoformat(str(da)[:10])).days > 150:
                result['note'] = f'SEC 最新数据截至 {da}，已超过 150 天（外国公司通常只有年报），无法核对当前值'
                return result
        except ValueError:
            pass
        if av and bv and not (1 / 50 < abs(bv / av) < 50):
            result['note'] = '两边数值相差 50 倍以上，疑似单位或口径不同（如千股），无法核对'
            return result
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


def sec_cash(facts):
    """Sum separate balance-sheet components at the latest cash reporting date.

    Alias tags within a category are alternatives, never additive. Aggregate tags
    are preferred over their narrower aliases to avoid double counting.
    """
    blocks = facts.get('facts', {})
    gaap = blocks.get('us-gaap', {})
    cash_tags = ['CashAndCashEquivalentsAtCarryingValue']
    cash_values = gaap.get(cash_tags[0], {}).get('units', {}).get('USD', [])
    if not cash_values:
        return None, None, {}, 0
    end = max(x.get('end', '') for x in cash_values)
    def value(block, tag):
        vals = [x for x in block.get(tag, {}).get('units', {}).get('USD', []) if x.get('end') == end and not x.get('start')]
        return max(vals, key=lambda x: x.get('filed', '')).get('val') if vals else None
    components = {}
    def select(tags, block=gaap):
        for tag in tags:
            v = value(block, tag)
            if v is not None:
                components[tag] = v / 1e6
                return
    select(cash_tags)
    select(['RestrictedCashAndCashEquivalentsCurrent', 'RestrictedCashCurrent', 'RestrictedCashAndCashEquivalents', 'RestrictedCash'])
    select(['RestrictedCashAndCashEquivalentsNoncurrent', 'RestrictedCashNoncurrent'])
    select(['ShortTermInvestments', 'MarketableSecuritiesCurrent', 'AvailableForSaleSecuritiesDebtSecuritiesCurrent'])
    select(['MarketableSecuritiesNoncurrent', 'AvailableForSaleSecuritiesDebtSecuritiesNoncurrent'])
    equity = 0
    for namespace, block in blocks.items():
        if namespace in ('us-gaap', 'ifrs-full', 'dei'):
            continue
        for tag in block:
            if 'marketableequitysecurities' in tag.lower():
                v = value(block, tag)
                if v is not None:
                    components[namespace + ':' + tag] = v / 1e6
                    equity += v / 1e6
    return sum(components.values()), end, components, equity


def sec_shares(facts):
    for namespace, tag in [('dei', 'EntityCommonStockSharesOutstanding'),
                           ('us-gaap', 'CommonStockSharesOutstanding'),
                           ('us-gaap', 'WeightedAverageNumberOfSharesOutstandingBasic')]:
        values = facts.get('facts', {}).get(namespace, {}).get(tag, {}).get('units', {}).get('shares', [])
        if tag.startswith('Weighted'):
            values = [x for x in values if scs._days(x) and 80 <= scs._days(x) <= 100]
        if values:
            item = max(values, key=lambda x: (x.get('end', ''), x.get('filed', '')))
            return item.get('val'), item.get('end'), namespace + ':' + tag
    return None, None, 'SEC 股数'


def revenue_check(facts, model, source):
    ttm, end = ttm_revenue(facts)
    profile = scs.revenue_profile(facts)
    quarter = profile['quarterM']
    annualized = quarter * 4 if quarter is not None else None
    a = {'source': 'SEC XBRL TTM（百万美元）', 'value': ttm, 'date': end}
    b = {'source': source, 'value': model}
    result = compare(a, b, .05)
    result['quarterAnnualized'] = {'source': 'SEC 最近一季 ×4（百万美元）', 'value': annualized, 'date': profile['quarterEnd']}
    forms = {x.get('form') for tag in scs.REVENUE for x in scs._facts(facts, (tag,))}
    if quarter is None and forms & {'20-F', '40-F'}:
        result['status'] = '无法核对'
        result['note'] = f"SEC 只有年度数据（{profile['fiscalYearEnd'] or '日期未知'}），无法核对季度值"
    elif TODAY and end and (TODAY - date.fromisoformat(str(end)[:10])).days > 150:
        result['status'] = '无法核对'
        result['note'] = f'SEC 收入数据截至 {end}，已超过 150 天（外国公司通常只有年报），无法核对当前值'
    elif model is not None and annualized and abs(model / annualized - 1) <= .02:
        # e.g. CERT: the model uses the latest quarter x4 on continuing operations, while TTM still holds a divested business.
        result['status'] = '通过'
        result['note'] = f'模型 = 最近一季 ×4（{annualized:,.1f}）；与 TTM 的差异多来自增长或已剥离业务（终止经营仍在 TTM 里）'
    elif model is None or ttm is None or annualized is None:
        result['status'] = '无法核对'
        result['note'] = '缺少模型值、TTM 或最近一季数据'
    else:
        low = model < ttm * .95 - 1e-9
        high = model > annualized * 1.10 + 1e-9
        result['status'] = '不通过' if low or high else '通过'
        result['note'] = f'模型用前瞻口径，高出 TTM {(model / ttm - 1):.1%}' if ttm > 0 and model > ttm else '模型收入与 TTM 和季度年化并列比较'
    return result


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
        try: nasdaq = provider.nasdaq(ticker)
        except Exception: nasdaq = {}
        common = sorted(set(yahoo) & set(nasdaq))
        day = common[-1] if common else None
        checks = {'收盘价': compare({'source': 'yfinance 未复权收盘价', 'value': yahoo.get(day), 'date': day}, {'source': 'Nasdaq 收盘价', 'value': nasdaq.get(day), 'date': day}, .01, None if day else '没有同日收盘价')}
        facts = None
        if sec_agent and ciks.get(ticker):
            try: facts = provider.sec(ciks[ticker], sec_agent)
            except Exception: pass
        secshares, sharesdate, sharetag = sec_shares(facts or {})
        checks['流通股数'] = compare({'source': 'SEC ' + sharetag, 'value': secshares, 'date': sharesdate}, {'source': 'yfinance sharesOutstanding', 'value': shares}, .05)
        cash, cashdate, components, equity = sec_cash(facts or {})
        modelcash = fin.get('cash_and_securities_m') if fin else (rn or {}).get('cashM')
        cashsource = 'state/ai-medicine-financial-scenarios.json: cash_and_securities_m' if fin else 'state/rnpv-valuations.json: cashM'
        checks['现金及短期投资'] = compare({'source': 'SEC XBRL 现金及短期投资（百万美元）', 'value': cash, 'date': cashdate}, {'source': cashsource, 'value': modelcash, 'date': fin.get('financial_date') if fin else None}, .05)
        profile = scs.revenue_profile(facts or {})
        revenue_forms = {x.get('form') for tag in scs.REVENUE for x in scs._facts(facts or {}, (tag,))}
        annual_only = profile['quarterM'] is None and bool(revenue_forms & {'20-F', '40-F'})
        if annual_only:
            checks['现金及短期投资']['status'] = '无法核对'
            checks['现金及短期投资']['note'] = f"SEC 只有年度数据（{profile['fiscalYearEnd'] or cashdate or '日期未知'}），无法核对季度值"
        checks['现金及短期投资']['components'] = components
        checks['现金及短期投资']['equitySecuritiesM'] = equity
        checks['现金及短期投资']['note'] = (checks['现金及短期投资'].get('note', '') + '；' if annual_only else '') + ('其中权益类证券 %.2f 百万美元，价格会波动，不应当作现金' % equity)
        modelrev = (fin.get('scenario_model') or {}).get('revenue_basis_m') if fin else (rn or {}).get('revenueM')
        revsource = 'state/ai-medicine-financial-scenarios.json: scenario_model.revenue_basis_m' if fin else 'state/rnpv-valuations.json: revenueM'
        checks['过去12个月收入'] = revenue_check(facts or {}, modelrev, revsource)
        calculated, source = model_limit(fin, rn)
        checks['限价'] = compare({'source': '单子 limitPrice', 'value': limit}, {'source': source, 'value': calculated}, 0.001)
        out.append({'ticker': ticker, 'action': t['action'], 'checks': checks})
    return out


def main():
    global TODAY
    TODAY = date.today()
    tickets = read('state/order-tickets.json')['tickets']
    fin = {x['ticker']: x for x in read('state/ai-medicine-financial-scenarios.json')['companies']}
    rn = {x['ticker']: x for x in read('state/rnpv-valuations.json')['companies']}
    ciks = {x['ticker']: x['cik_str'] for x in read('state/sec-company-tickers.json').values()}
    rows = verify(tickets, fin, rn, ciks, Providers(), os.environ.get('SEC_USER_AGENT'))
    data = {'generatedAt': datetime.now(timezone.utc).isoformat(), 'tickets': rows}
    (ROOT / 'state/ticket-verification.json').write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    lines = ['# 下单前数据核对', '', '自动交叉核对不等于人工核验；限价重算不验证模型假设。金额单位为百万美元（限价和收盘价除外）。', '', '| 代码 | 项目 | 来源 A | 来源 B | 差异 | 结果 |', '|---|---|---|---|---|---|']
    detail_lines = []
    for row in rows:
        for name, c in row['checks'].items():
            a, b = c['sourceA'], c['sourceB']; diff = c['difference']
            status = '**不通过 🔴**' if c['status'] == '不通过' else c['status']
            lines.append(f"| {row['ticker']} | {name} | {a['source']}: {a['value']} ({a.get('date') or '日期未知'}) | {b['source']}: {b['value']} ({b.get('date') or '日期未知'}) | {diff:.2%} | {status} |" if diff is not None else f"| {row['ticker']} | {name} | {a['source']}: {a['value']} | {b['source']}: {b['value']} | — | {status} {c.get('note', '')} |")
            details = []
            if c.get('components'):
                details.append('SEC 分项：' + '、'.join(f'{k}={v:.2f}' for k, v in c['components'].items()))
            if c.get('quarterAnnualized'):
                q = c['quarterAnnualized']
                details.append(f"{q['source']}: {q['value']}（{q.get('date') or '日期未知'}）")
            if c.get('note'):
                details.append(c['note'])
            if details:
                detail_lines.append(f"- {row['ticker']} {name}：" + '；'.join(details))
    lines += ['', *detail_lines]
    (ROOT / 'outputs/ticket-verification.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')

if __name__ == '__main__':
    main()
