"""检查纸面单子的可量化认错条件；数据缺失和 5.02 人事事项须人工核验。"""
from __future__ import annotations
import json
import re
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
import order_tickets

ROOT = Path(__file__).resolve().parents[1]

def read(path, default):
    try:
        return json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return default

def check_ticket(ticket, filings, filings_status, guidance, crl_rows, crl_available, financial, today):
    checks = []
    def add(kind, status, detail, url=None):
        checks.append({'type': kind, 'status': status, 'detail': detail, 'url': url})
    price, floor = ticket.get('price'), ticket.get('safetyFloor')
    valid_price = isinstance(price, (int, float)) and not isinstance(price, bool) and isinstance(floor, (int, float)) and not isinstance(floor, bool)
    add('安全底线', ('触发' if price < floor else '未触发') if valid_price else '需人工',
        f"价格 {price}（{ticket.get('priceDate') or '日期未知'}），安全底线 {floor}；价格取自单子，需核对时效")
    if guidance:
        add('全年指引', '触发' if guidance.get('direction') == 'lowered' else '需人工' if guidance.get('direction') == 'withdrawn' else '未触发',
            f"{guidance.get('date', '')} {guidance.get('direction', '')}: {guidance.get('quote', '')}", guidance.get('url'))
    else:
        add('全年指引', '需人工', '未取得可判断的季报全年指引')
    hits = [f for f in filings if re.search(r'(?<!\d)5\.02(?!\d)', f.get('items') or '') and (f.get('title') or '').startswith('8-K') and (today-timedelta(days=30)).isoformat() <= f.get('date', '') <= today.isoformat()]
    if hits:
        for f in hits:
            add('高管离职', '需人工', f"{f.get('date')} 8-K Item 5.02 涉及人事事项，须核实是否离职", f.get('url'))
    else:
        add('高管离职', '未触发' if filings_status == 'ok' else '需人工', '近 30 天未发现 8-K Item 5.02' if filings_status == 'ok' else 'SEC 提交记录不可用')
    matches = [r for r in crl_rows if str((r.get('listed') or {}).get('ticker') or '').upper() == ticket['ticker'].upper()]
    if matches:
        for row in matches:
            add('FDA 拒批信', '触发', f"{row.get('issued', '日期未知')} {row.get('drug', '')}；历史记录，须核实当前状态", row.get('source'))
    else:
        add('FDA 拒批信', '未触发' if crl_available else '需人工', '现有 CRL 数据未匹配代码' if crl_available else 'CRL 数据不可用')
    for text in ticket.get('invalidation', []) + ticket.get('flipPoints', []):
        # Only explicit company-wide revenue thresholds with an unambiguous less-than condition.
        m = re.fullmatch(r'Revenue growth (?:falls|drops) below\s+(\d+(?:\.\d+)?)%[. ]*', text, re.I)
        if m:
            growth = financial.get('quarterYoY') if financial else None
            end = financial.get('quarterEnd') if financial else None
            url = next((f.get('url') for f in (financial or {}).get('filings', []) if f.get('form') in ('10-Q', '10-K') and f.get('url')), None)
            if isinstance(growth, (int, float)) and end and url:
                add('收入增速', '触发' if growth < float(m.group(1))/100 else '未触发', f"{text}；季度同比 {growth:.1%}，截至 {end}", url)
            else:
                add('收入增速', '需人工', text + '；缺少可比季度同比或原文链接')
        else:
            add('单子原文', '需人工', text)
    return {'ticker': ticket['ticker'], 'action': ticket.get('action'), 'checks': checks,
            'status': '触发' if any(c['status'] == '触发' for c in checks) else ('需人工' if any(c['status'] == '需人工' for c in checks) else '未触发')}

def extra_checks(row, today, recalls=None, mgmt=None, distress=None):
    """FDA Class I recalls in the last 90 days (scripts/fda_recalls.py) and officer departures with their checklist
    verdict (scripts/management_changes.py). Both need a person: neither changes the ticket by itself."""
    recalls = recalls if recalls is not None else read(ROOT / 'state/fda-recalls.json', {}).get('companies', {})
    mgmt = mgmt if mgmt is not None else read(ROOT / 'state/management-changes.json', {}).get('events', [])
    since = (today - timedelta(days=90)).isoformat()
    serious = [r for r in recalls.get(row['ticker'], []) if r.get('level') == '高' and r.get('date', '') >= since]
    if serious:
        for r in serious:
            row['checks'].append({'type': 'FDA 召回', 'status': '需人工', 'detail': f"{r['date']} 一级召回：{r['product'][:80]}；{r['reason'][:100]}", 'url': r.get('url')})
    else:
        row['checks'].append({'type': 'FDA 召回', 'status': '未触发', 'detail': '近 90 天没有匹配到一级召回', 'url': None})
    for e in mgmt:
        if e.get('ticker') == row['ticker'] and e.get('kind') == 'leave' and e.get('assessment') and e.get('date', '') >= (today - timedelta(days=60)).isoformat():
            a = e['assessment']
            status = '需人工' if a['verdict'] != '像有序交接' else '未触发'
            row['checks'].append({'type': '高管离任背景', 'status': status,
                                  'detail': f"{e['date']} {a['verdict']}；风险信号：{'、'.join(a['red']) or '无'}；缓和信号：{'、'.join(a['green']) or '无'}", 'url': e.get('url')})
    # Distress reminder. The distress sale (H2) failed its clean test on 2024-2025 (2026-12-22), so it is not a sell rule.
    distress = distress if distress is not None else {r['ticker']: r for r in read(ROOT / 'state/distress-watch.json', {}).get('rows', [])}
    d = distress.get(row['ticker']) or {}
    names = {'going concern': '持续经营存疑', 'runway < 12 months': '现金跑道不足 12 个月', 'revenue falling': '收入下滑'}
    if d.get('flags'):
        row['checks'].append({'type': '濒危提醒', 'status': '需人工',
                              'detail': '、'.join(names.get(f, f) for f in d['flags']) + '：请读原文复核论点；濒危卖出在 2024–2025 干净检验中没有改善，不作卖出依据', 'url': None})
    elif d:
        row['checks'].append({'type': '濒危提醒', 'status': '未触发', 'detail': '没有持续经营存疑、现金跑道不足或收入下滑', 'url': None})
    if any(c['status'] == '触发' for c in row['checks']):
        row['status'] = '触发'
    elif any(c['status'] == '需人工' for c in row['checks']):
        row['status'] = '需人工'
    return row


def build(tickets, crl, financials, today, fetch_filings=order_tickets.recent_8k, fetch_guidance=order_tickets.earnings_guidance):
    crl_available = isinstance(crl, dict) and isinstance(crl.get('rows'), list)
    profiles = {r.get('ticker'): r for r in financials.get('companies', [])}
    rows = []
    for t in tickets.get('tickets', []):
        if t.get('action') not in ('buy', 'starter'):
            continue
        filings, status = fetch_filings(t['ticker'], today)
        guidance = fetch_guidance(filings)
        rows.append(extra_checks(check_ticket(t, filings, status, guidance, crl.get('rows', []) if crl_available else [], crl_available, profiles.get(t['ticker']), today), today))
    return {'generatedAt': datetime.now(timezone.utc).isoformat(), 'asOf': today.isoformat(), 'tickets': rows}

def report(data):
    lines = ['# 认错条件监控', '', f"检查日期：{data['asOf']}。价格使用单子所载收盘价；历史 CRL 不代表当前仍未解决。5.02 仅表示人事事项，需核实是否离职。", '']
    for t in data['tickets']:
        lines += [f"## {t['ticker']}：{t['status']}", '']
        for c in t['checks']:
            link = f"（[原文]({c['url']})）" if c.get('url') else ''
            lines.append(f"- {c['type']}｜{c['status']}：{c['detail']}{link}")
        lines.append('')
    return '\n'.join(lines)

def main():
    data = build(read(ROOT/'state/order-tickets.json', {}), read(ROOT/'state/fda-crl-reasons.json', {}), read(ROOT/'state/small-cap-stage.json', {}), date.today())
    (ROOT/'state/invalidation-monitor.json').write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    (ROOT/'outputs/invalidation-monitor.md').write_text(report(data), encoding='utf-8')

if __name__ == '__main__':
    main()
