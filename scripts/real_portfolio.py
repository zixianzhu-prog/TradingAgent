"""Reconstruct manually entered fills using FIFO; all market data is injectable."""
import json
from collections import deque
from datetime import date, timedelta
from pathlib import Path
from record_fill import ROOT, read_fills


def build(fills, prices, account_usd, xbi_prices=None, paper=None):
    lots, realized, sectors = {}, 0.0, {}
    for row in fills:
        ticker = row['ticker']; q = float(row['shares']); price = float(row['price'])
        lots.setdefault(ticker, deque())
        if row['side'] == 'buy':
            lots[ticker].append([q, price]); sectors[ticker] = row.get('sector') or sectors.get(ticker)
        else:
            while q > 1e-9:
                if not lots[ticker]: raise ValueError('成交账本卖出超过持仓')
                lot = lots[ticker][0]; used = min(q, lot[0]); realized += used * (price - lot[1]); lot[0] -= used; q -= used
                if lot[0] < 1e-9: lots[ticker].popleft()
    holdings = []
    for ticker, queue in lots.items():
        shares = sum(x[0] for x in queue)
        if not shares: continue
        cost = sum(q*p for q,p in queue); close = prices.get(ticker)
        holdings.append({'ticker': ticker, 'shares': shares, 'cost': cost, 'sector': sectors.get(ticker), 'close': close,
                         'marketValue': shares * close if close is not None else None,
                         'unrealizedPnl': shares * close - cost if close is not None else None})
    complete = all(h['marketValue'] is not None for h in holdings)
    pnl = realized + sum(h['unrealizedPnl'] or 0 for h in holdings) if complete else None
    first = min((r['date'] for r in fills), default=None)
    xbi = sorted((r for r in (xbi_prices or []) if first and r['date'] >= first), key=lambda r:r['date'])
    paper_daily = sorted((r for r in (paper or {}).get('approved', {}).get('daily', []) if first and r['date'] >= first), key=lambda r:r['date'])
    common = sorted({r['date'] for r in xbi} & {r['date'] for r in paper_daily})
    if len(common) >= 2:
        start, end = common[0], common[-1]
        xp = {r['date']: r['close'] for r in xbi}; pp = {r['date']: r['nav'] for r in paper_daily}
        xbi_return = xp[end] / xp[start] - 1
        paper_return = pp[end] / pp[start] - 1
    else:
        start = end = None; xbi_return = paper_return = None
    return {'asOf': date.today().isoformat(), 'firstFillDate': first, 'accountUsd': account_usd, 'holdings': holdings, 'realizedPnl': realized, 'totalPnl': pnl,
            'return': pnl / account_usd if pnl is not None and first else None,
            'xbiReturn': xbi_return, 'approvedPaperReturn': paper_return, 'comparisonStart': start, 'comparisonEnd': end,
            'comparisonNote': 'XBI 与纸面组合按首笔成交日之后共同交易日计算；真实收益以初始账户规模为分母，按最新持仓价格计算，未计佣金和分红。'}


def comparable_return(fills, histories, capital, start, end):
    if not start or not end: return None
    values = []
    for day in (start, end):
        relevant = [r for r in fills if r['date'] <= day]
        prices = {}
        for ticker in {r['ticker'] for r in relevant}:
            rows = [r for r in histories.get(ticker, []) if r['date'] == day]
            if not rows: return None
            prices[ticker] = rows[-1]['close']
        snapshot = build(relevant, prices, capital)
        if snapshot['totalPnl'] is None: return None
        values.append(capital + snapshot['totalPnl'])
    return values[1] / values[0] - 1 if values[0] > 0 else None


def render(data):
    def fmt(x): return '无法计算' if x is None else f'{x:,.2f}'
    def pct(x): return '无法比较' if x is None else f'{x:+.2%}'
    lines = ['# 真实持仓（人工登记）', '', data['comparisonNote'], '', '| 股票 | 股数 | 成本 | 收盘价 | 市值 | 未实现盈亏 |', '| --- | ---: | ---: | ---: | ---: | ---: |']
    for h in data['holdings']:
        lines.append(f"| {h['ticker']} | {fmt(h['shares'])} | {fmt(h['cost'])} | {fmt(h['close'])} | {fmt(h['marketValue'])} | {fmt(h['unrealizedPnl'])} |")
    lines += ['', f"已实现盈亏：{fmt(data['realizedPnl'])} 美元。", f"真实账户累计收益：{pct(data['return'])}。", f"同期（{data.get('comparisonStart') or '未知'} 至 {data.get('comparisonEnd') or '未知'}）：真实账户 {pct(data.get('comparisonRealReturn'))}；XBI {pct(data['xbiReturn'])}；已批准纸面组合 {pct(data['approvedPaperReturn'])}；相对纸面组合 {pct(data.get('executionDifference'))}。", '']
    return '\n'.join(lines)


def download(ticker, start):
    import yfinance as yf
    frame = yf.Ticker(ticker).history(start=start, end=(date.today()+timedelta(days=1)).isoformat(), auto_adjust=False)
    return [{'date': i.date().isoformat(), 'close': float(r['Close'])} for i,r in frame.iterrows() if r['Close'] > 0]


def main():
    fills = read_fills(); account = json.loads((ROOT/'trend-agent/account.json').read_text())
    start = min((r['date'] for r in fills), default=date.today().isoformat())
    data = {}
    for ticker in set(r['ticker'] for r in fills) | {'XBI'}:
        try: data[ticker] = download(ticker, start)
        except Exception: data[ticker] = []
    paper_path = ROOT/'state/paper-portfolio.json'
    paper = json.loads(paper_path.read_text()) if paper_path.exists() else {}
    result = build(fills, {t: rows[-1]['close'] for t,rows in data.items() if rows}, account['accountUsd'], data['XBI'], paper)
    result['comparisonRealReturn'] = comparable_return(fills, data, account['accountUsd'], result['comparisonStart'], result['comparisonEnd'])
    actual, simulated = result['comparisonRealReturn'], result['approvedPaperReturn']
    result['executionDifference'] = actual - simulated if actual is not None and simulated is not None else None
    (ROOT/'state/real-portfolio.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    (ROOT/'outputs/real-portfolio.md').write_text(render(result), encoding='utf-8')

if __name__ == '__main__': main()
