"""Manual pretrade check; quotes and data are injectable, never places orders."""
import argparse
import json
from pathlib import Path
import math
from datetime import date
from urllib.request import Request, urlopen
from approve_order import ROOT, decision_for, order_date, read_approvals, sessions_after
from record_fill import read_fills
from real_portfolio import build


def quote_yahoo(ticker):
    import yfinance as yf
    info = yf.Ticker(ticker).fast_info
    return {'price': float(info['last_price']), 'previousClose': float(info['previous_close'])}


def quote_nasdaq(ticker):
    req = Request(f'https://api.nasdaq.com/api/quote/{ticker}/info?assetclass=stocks', headers={'User-Agent': 'Mozilla/5.0', 'Accept': 'application/json'})
    import ssl
    ca = Path('/etc/ssl/cert.pem')   # the venv Python has no CA bundle (Claude, 12-07)
    context = ssl.create_default_context(cafile=str(ca) if ca.exists() else None)
    with urlopen(req, timeout=10, context=context) as response: data = json.load(response)['data']['primaryData']
    def number(v): return float(str(v).replace('$','').replace(',','').replace('%','').strip())
    price = number(data['lastSalePrice']); change = number(data['percentageChange']) / 100
    return {'price': price, 'previousClose': price / (1 + change)}


def check(ticket, payload, approvals, monitor, account, fills, quotes, holding_prices, today=None):
    today = today or date.today(); reasons = []; warnings = []
    def fail(msg): reasons.append(msg)
    if ticket.get('action') not in ('buy', 'starter'): fail('单子不是可买入或试探仓')
    valid = []
    for name in ('yfinance', 'nasdaq'):
        q = quotes.get(name) or {}; p = q.get('price'); prev = q.get('previousClose')
        if not isinstance(p, (int,float)) or not math.isfinite(p) or p <= 0 or not isinstance(prev, (int,float)) or not math.isfinite(prev) or prev <= 0:
            fail(f'{name} 报价或前收盘价不可用'); continue
        valid.append(p)
        if p > (ticket.get('limitPrice') or 0): fail(f'{name} 现价高于限价')
        if abs(p / prev - 1) > .08: fail(f'{name} 当日涨跌超过 8%')
        floor = ticket.get('safetyFloor')
        if floor is None: fail('安全底线未知')
        elif p < floor:
            warnings.append('跌破安全底线，只能试探仓')
            if ticket.get('action') != 'starter': fail('跌破安全底线，当前批准并非试探仓')
    approval = decision_for(approvals, ticket, order_date(payload), today)
    if not approval or approval.get('decision') != 'approve': fail('审批未批准或已过期')
    if str(monitor.get('asOf')) != today.isoformat(): fail('认错监控缺失或不是当天数据')
    monitored = next((r for r in monitor.get('tickets', []) if r.get('ticker') == ticket['ticker']), None)
    if not monitored: fail('缺少该单子的认错监控')
    else:
        for item in monitored.get('checks', []):
            if item.get('status') == '触发' and item.get('type') != '安全底线': fail('认错条件触发：' + str(item.get('type')))
            if item.get('status') == '需人工': warnings.append('认错条件需人工核对：' + str(item.get('detail')))
    try:
        earnings = date.fromisoformat(str(ticket.get('nextEarnings'))[:10])
        if earnings in sessions_after(today): warnings.append('5 个交易日内有财报')
    except (ValueError, TypeError): warnings.append('财报日期未知')
    try:
        capital = float(account['accountUsd']); limits = {k: float(account[k]) for k in ('singleStockMaxPct','totalPositionMaxPct','sectorMaxPct','dailyNewPositionMaxPct')}
        if capital <= 0 or any(not 0 <= v <= 1 for v in limits.values()): raise ValueError()
        price = max(valid) if valid else None
        limit = float(ticket['limitPrice']); pct = float(ticket['positionPct'])
        shares = math.floor(capital * pct / limit)
        if shares <= 0 or price is None: raise ValueError()
        amount = shares * price
        pf = build(fills, holding_prices, capital)
        held = pf['holdings']
        if any(h['marketValue'] is None for h in held): fail('真实持仓缺少收盘价，无法核对上限')
        current = sum(h['marketValue'] or 0 for h in held if h['ticker'] == ticket['ticker'])
        total = sum(h['marketValue'] or 0 for h in held)
        sector = ticket.get('sector') or next((h['sector'] for h in held if h['ticker'] == ticket['ticker']), None)
        if not sector or any(not h['sector'] for h in held): fail('行业信息缺失，无法核对行业上限')
        sector_total = sum(h['marketValue'] or 0 for h in held if h['sector'] == sector)
        daily = sum(r['shares'] * r['price'] for r in fills if r['date'] == today.isoformat() and r['side'] == 'buy')
        for value, key, label in ((current+amount,'singleStockMaxPct','单票'),(total+amount,'totalPositionMaxPct','总仓位'),(sector_total+amount,'sectorMaxPct','行业'),(daily+amount,'dailyNewPositionMaxPct','单日新开仓')):
            if value > capital * limits[key] + 1e-8: fail(label + '超过上限')
    except (KeyError, ValueError, TypeError, ZeroDivisionError): fail('账户配置、成交记录或订单规模无效')
    return {'decision': '不要下单' if reasons else '可以下单', 'reasons': reasons, 'warnings': warnings, 'quotes': quotes}


def main():
    p = argparse.ArgumentParser(); p.add_argument('ticker'); p.add_argument('--sector', help='该股票所属行业，须与成交记录的行业名称一致'); a = p.parse_args()
    def load(path, default):
        try: return json.loads((ROOT/path).read_text(encoding='utf-8'))
        except (OSError, ValueError): return default
    payload = load('state/order-tickets.json', {}); ticket = next((x for x in payload.get('tickets', []) if x['ticker'] == a.ticker.upper()), None)
    if not ticket: raise SystemExit('不要下单：找不到单子')
    import sys; sys.path.insert(0, str(Path(__file__).resolve().parent))
    from record_fill import default_sector
    sector = a.sector or default_sector(ticket['ticker'])
    if sector: ticket = dict(ticket, sector=sector)
    quotes = {}
    for name, fn in [('yfinance', quote_yahoo), ('nasdaq', quote_nasdaq)]:
        try: quotes[name] = fn(ticket['ticker'])
        except Exception: quotes[name] = None
    try:
        fills = read_fills(); prices = {}
        for symbol in set(r['ticker'] for r in fills):
            try: prices[symbol] = quote_yahoo(symbol)['price']
            except Exception: pass
        result = check(ticket, payload, read_approvals(), load('state/invalidation-monitor.json', {}), load('trend-agent/account.json', {}), fills, quotes, prices)
    except (ValueError, KeyError, OSError): result = {'decision': '不要下单', 'reasons': ['成交账本或输入数据无效'], 'warnings': []}
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == '__main__': main()
