"""Append decisions for a specific dated paper order; never rewrite the audit trail."""
from __future__ import annotations
import argparse
import json
from datetime import date, datetime, timedelta, timezone
from fund_vs_serenity import market_holidays
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APPROVALS = ROOT / 'outputs/order-approvals.jsonl'
TICKETS = ROOT / 'state/order-tickets.json'


def sessions_after(day, count=5):
    # Regular NYSE holidays; exceptional closures require manual verification.
    result = []
    while len(result) < count:
        day += timedelta(days=1)
        if day.weekday() < 5 and day not in market_holidays(day.year):
            result.append(day)
    return result


def expiry(day):
    return sessions_after(date.fromisoformat(str(day)[:10]))[-1]


def read_approvals(path=APPROVALS):
    if not Path(path).exists():
        return []
    result = []
    for line in Path(path).read_text(encoding='utf-8').splitlines():
        try:
            result.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    return result


def order_date(payload):
    return str(payload['generatedAt'])[:10]


def matches(record, ticket, day):
    return (record.get('orderDate') == day and record.get('ticker') == ticket.get('ticker')
            and record.get('action') == ticket.get('action')
            and record.get('limitPrice') == ticket.get('limitPrice')
            and record.get('positionPct') == ticket.get('positionPct')
            and record.get('positionUsd') == ticket.get('positionUsd'))


def decision_for(records, ticket, day, as_of):
    as_of = as_of if isinstance(as_of, datetime) else datetime.combine(as_of, datetime.max.time(), tzinfo=timezone.utc)
    if as_of.tzinfo is None:
        as_of = as_of.replace(tzinfo=timezone.utc)
    if as_of.date() < date.fromisoformat(day) or as_of.date() > expiry(day):
        return None
    eligible = []
    for record in records:
        if not matches(record, ticket, day):
            continue
        try:
            when = datetime.fromisoformat(record['timestamp'].replace('Z', '+00:00'))
            if when.tzinfo is None:
                continue
            if date.fromisoformat(day) <= when.date() <= expiry(day) and when <= as_of:
                eligible.append((when, len(eligible), record))
        except (ValueError, KeyError, TypeError):
            continue
    return max(eligible, key=lambda x: (x[0], x[1]))[2] if eligible else None


def append_decision(payload, ticker, decision, by, note, path=APPROVALS, now=None):
    now = now or datetime.now(timezone.utc)
    day = order_date(payload)
    ticket = next((t for t in payload['tickets'] if t['ticker'].upper() == ticker.upper()), None)
    if not ticket or ticket.get('action') not in {'buy', 'starter'}:
        raise ValueError('找不到可审批的买入或试探仓单子')
    if decision not in {'approve', 'reject', 'defer'} or not by.strip():
        raise ValueError('决定或审批人无效')
    if not date.fromisoformat(day) <= now.date() <= expiry(day):
        raise ValueError('单子尚未生效或已过期')
    record = {'timestamp': now.isoformat(), 'orderDate': day, 'ticker': ticket['ticker'],
              'action': ticket['action'], 'limitPrice': ticket.get('limitPrice'),
              'positionPct': ticket.get('positionPct'), 'positionUsd': ticket.get('positionUsd'),
              'decision': decision, 'by': by, 'note': note}
    with Path(path).open('a', encoding='utf-8') as f:
        f.write(json.dumps(record, ensure_ascii=False) + '\n')
    return record


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('ticker'); parser.add_argument('decision', choices=['approve', 'reject', 'defer'])
    parser.add_argument('--by', required=True); parser.add_argument('--note', default='')
    args = parser.parse_args()
    append_decision(json.loads(TICKETS.read_text(encoding='utf-8')), args.ticker, args.decision, args.by, args.note)

if __name__ == '__main__':
    main()
