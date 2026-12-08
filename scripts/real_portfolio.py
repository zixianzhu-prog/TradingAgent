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


WAIT_GRACE = 5   # same as paper_portfolio: a held name that stays "wait" this many advice days is sold
EXIT_CHECKS = ('全年指引', 'FDA 拒批信')


def wait_streak(ledger, ticker):
    """Consecutive advice days on 'wait', counted over every advice day in the ledger, like the paper portfolio: a day
    on which the name was missing from the list ends the hold (the paper portfolio sold it), so it counts as past the grace."""
    days, mine = set(), {}
    for row in ledger:
        day = str(row['date'])[:10]
        days.add(day)
        if str(row.get('ticker', '')).upper() == ticker:
            mine[day] = row.get('action')
    streak = 0
    for day in sorted(days, reverse=True):
        action = mine.get(day)
        if action == 'wait':
            streak += 1
        elif action is None and streak:
            return WAIT_GRACE + 1
        else:
            break
    return streak


def holding_action(h, ticket, monitor, account_usd, streak=0):
    """Today's action for one real holding, from today's ticket, the invalidation checks and the trim level.
    A suggestion for the person who places orders; the system never sends one."""
    hits = [c['type'] for c in (monitor or {}).get('checks', []) if c.get('status') == '触发' and c.get('type') in EXIT_CHECKS]
    if not ticket or ticket.get('action') == 'avoid':
        return '卖出：已不在单子名单或改为回避' + (f"（另有{'、'.join(hits)}触发）" if hits else '')
    if hits:
        return f"认错复核：{'、'.join(hits)}已触发，读原文后人工决定是否卖出"
    if ticket.get('action') == 'wait' and streak > WAIT_GRACE:
        return '卖出：单子已连续等待超过 5 天'
    close, trim = h.get('close'), ticket.get('trimAbove')
    if close is not None and trim and close >= trim:
        return f'考虑减仓：现价高于 ${trim:.2f}（乐观情景下之后年化也不到 12%）'
    if ticket.get('action') == 'wait':
        return f'持有，不加仓（单子为等待，第 {streak} 天）'
    floor = ticket.get('safetyFloor')
    if close is not None and floor and close < floor:
        return f'持有，不加仓（跌破安全底线 ${floor:.2f}，只保留试探仓）'
    target = (ticket.get('positionPct') or 0) * account_usd
    if h.get('marketValue') is not None and target and h['marketValue'] < 0.75 * target:
        return f"可加仓到约 ${target:,.0f}（限价 ${ticket['limitPrice']:.2f}）"
    return '持有'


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
    lines = ['# 真实持仓（人工登记）', '', data['comparisonNote'], '',
             '"今天的动作"由当天单子、认错检查和减仓价按规则给出，只是建议；下单仍由人在券商完成。', '',
             '| 股票 | 股数 | 成本 | 收盘价 | 市值 | 未实现盈亏 | 今天的动作 |', '| --- | ---: | ---: | ---: | ---: | ---: | --- |']
    for h in data['holdings']:
        lines.append(f"| {h['ticker']} | {fmt(h['shares'])} | {fmt(h['cost'])} | {fmt(h['close'])} | {fmt(h['marketValue'])} | {fmt(h['unrealizedPnl'])} | {h.get('action') or '—'} |")
    if not data['holdings']:
        lines.append('| （还没有登记成交） | | | | | | |')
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
    def read_json(path, default):
        try: return json.loads(path.read_text(encoding='utf-8'))
        except (OSError, ValueError): return default
    tickets = {t['ticker']: t for t in read_json(ROOT/'state/order-tickets.json', {}).get('tickets', [])}
    monitor = {t['ticker']: t for t in read_json(ROOT/'state/invalidation-monitor.json', {}).get('tickets', [])}
    ledger = []
    try:
        ledger = [json.loads(l) for l in (ROOT/'outputs/order-ticket-ledger.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()]
    except (OSError, ValueError):
        pass
    for h in result['holdings']:
        h['action'] = holding_action(h, tickets.get(h['ticker']), monitor.get(h['ticker']), account['accountUsd'], wait_streak(ledger, h['ticker']))
    result['comparisonRealReturn'] = comparable_return(fills, data, account['accountUsd'], result['comparisonStart'], result['comparisonEnd'])
    actual, simulated = result['comparisonRealReturn'], result['approvedPaperReturn']
    result['executionDifference'] = actual - simulated if actual is not None and simulated is not None else None
    (ROOT/'state/real-portfolio.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    (ROOT/'outputs/real-portfolio.md').write_text(render(result), encoding='utf-8')

if __name__ == '__main__': main()
