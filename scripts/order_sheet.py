"""Render paper orders with explicitly sourced, potentially stale checks."""
import json
import math
from datetime import date
from pathlib import Path
from approve_order import ROOT, TICKETS, read_approvals, order_date, expiry, sessions_after, decision_for


def render(payload, approvals, today=None, account=None):
    today = today or date.today()
    day = order_date(payload)
    lines = ['# 纸面订单', '', '> 纸面模拟，本系统不连接券商；真实下单由人在券商完成。', '',
             f'订单日期：{day}；有效至：{expiry(day)}（其后 5 个交易日，含最后一日）。', '']
    for t in payload['tickets']:
        if t.get('action') not in {'buy', 'starter'}:
            continue
        limit, amount = t.get('limitPrice'), t.get('positionUsd')
        if isinstance(account, dict) and isinstance(account.get('accountUsd'), (int, float)) and account['accountUsd'] > 0 and isinstance(t.get('positionPct'), (int, float)):
            amount = account['accountUsd'] * t['positionPct']
        shares = math.floor(amount / limit) if isinstance(amount, (int, float)) and isinstance(limit, (int, float)) and limit > 0 and amount >= 0 else None
        price = t.get('price')
        adv = t.get('adv20Usd') # Do not use risk.advUsd: it is a 60-day average.
        ratio = shares * limit / adv if shares is not None and isinstance(adv, (int, float)) and adv > 0 else None
        earnings = t.get('nextEarnings')
        try:
            earnings_day = date.fromisoformat(str(earnings)[:10])
            earnings_check = '警告：5 个交易日内有财报' if earnings_day in sessions_after(today) else f'财报日期：{earnings_day}'
        except (ValueError, TypeError):
            earnings_check = '财报日期未知，需人工核对'
        approval = decision_for(approvals, t, day, today)
        status = {'approve': '已批准', 'reject': '已拒绝', 'defer': '已暂缓'}.get(approval.get('decision')) if approval else '未审批'
        if approval:
            status += f"（{approval.get('by')}，{approval.get('timestamp')}）"
        price_check = ('是' if price <= limit else '否，警告') if isinstance(price, (int, float)) and isinstance(limit, (int, float)) else '无法核对'
        volume_check = ('<0.01%' if ratio < .0001 else f'{ratio:.2%}') + ('，警告：超过 5%' if ratio > .05 else '') if ratio is not None else '无法核对（缺少 20 日平均成交额）'
        lines += [f"## {t['ticker']} {'（微盘股）' if t.get('microCap') else ''}", '',
                  f'- 方向：买入；股数：{shares if shares is not None else "无法计算"}；订单类型：限价单；限价：{limit:.2f} 美元。' if isinstance(limit, (int, float)) else f'- 方向：买入；股数：{shares if shares is not None else "无法计算"}；订单类型：限价单；限价：未知。',
                  f'- 有效期：至 {expiry(day)}；审批状态：{status}。',
                  f'- 下单前核对：最近记录价格 {f"{price:.2f}" if isinstance(price, (int, float)) else "未知"}（日期 {t.get("priceDate", "未知")}）是否 ≤ 限价：{price_check}；需人工核对实时价。',
                  f'- 订单金额占 20 日平均成交额：{volume_check}；{earnings_check}。', '']
    return '\n'.join(lines)


def refresh_market(ticket):
    """Obtain latest close and 20-session turnover; leave unknown on failure."""
    try:
        import yfinance as yf
        frame = yf.Ticker(ticket['ticker']).history(period='2mo', auto_adjust=False)
        valid = frame[['Close', 'Volume']].dropna()
        valid = valid[(valid['Close'] > 0) & (valid['Volume'] > 0)]
        if not valid.empty:
            ticket['price'] = float(valid['Close'].iloc[-1])
            ticket['priceDate'] = valid.index[-1].date().isoformat()
        if len(valid) >= 20:
            ticket['adv20Usd'] = float((valid['Close'] * valid['Volume']).tail(20).mean())
    except Exception:
        pass


def main():
    payload = json.loads(TICKETS.read_text(encoding='utf-8'))
    for ticket in payload['tickets']:
        if ticket.get('action') in {'buy', 'starter'}:
            refresh_market(ticket)
    try:
        account = json.loads((ROOT / 'trend-agent/account.json').read_text(encoding='utf-8'))
    except (OSError, ValueError):
        account = None
    (ROOT / 'outputs/order-sheet.md').write_text(render(payload, read_approvals(), account=account), encoding='utf-8')

if __name__ == '__main__':
    main()
