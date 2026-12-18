"""Compare 13F quarter-end entry prices with the last available v1 limit."""
import json
import statistics
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def choose_limit(ticker, period, picks, prices, current):
    eligible = sorted((p for p in picks if p.get('ticker') == ticker and p.get('visible', '') <= period
                       and p.get('status') == 'ok' and p.get('upperEquity', 0) > 0 and p.get('marketCap', 0) > 0),
                      key=lambda p: p['visible'], reverse=True)
    if eligible:
        p = eligible[0]
        price = prices.get(ticker, {}).get(p.get('priceDate'))
        if price and price > 0:
            return price * p['upperEquity'] / p['marketCap'], p['visible'], '历史限价（v1）'
    value = current.get(ticker)
    return (value, None, '用今天的限价，仅参考') if value and value > 0 else (None, None, '限价不可用')


def build(cards, picks, prices, tickets):
    current = {t['ticker']: t.get('limitPrice') for t in tickets}
    rows = []
    for c in cards:
        for f in c.get('funds', []):
            period, price = f.get('entryPeriod'), f.get('entryPrice')
            if not period or price is None:
                continue
            limit, asof, source = choose_limit(c['ticker'], period, picks, prices, current)
            ratio = price / limit if limit else None
            rows.append({'ticker': c['ticker'], 'fund': f['fund'], 'entryPeriod': period, 'entryPrice': price,
                         'limit': round(limit, 4) if limit else None, 'limitDate': asof, 'limitSource': source,
                         'ratio': round(ratio, 4) if ratio is not None else None,
                         'group': ('区间内' if ratio <= 1 else '高于限价') if ratio is not None else '不可比较',
                         'sinceEntryVsXbi': f.get('sinceEntryVsXbi')})
    groups = {}
    for name in ('区间内', '高于限价', '不可比较'):
        subset = [r for r in rows if r['group'] == name]
        vals = [r['sinceEntryVsXbi'] for r in subset if r['sinceEntryVsXbi'] is not None]
        groups[name] = {'n': len(subset), 'pricedN': len(vals), 'medianExcess': statistics.median(vals) if vals else None}
    return {'generatedAt': datetime.now(timezone.utc).isoformat(timespec='seconds'), 'rows': rows, 'groups': groups}


def render(data):
    def pct(v): return '—' if v is None else f'{v:+.1%}'
    lines = ['# 基金进场价与 Agent 限价', '', '基金进场价为建仓季度末收盘价，实际交易价格不可见；收益使用对照卡的持有期相对 XBI 表现。历史限价由 v1 的限价市值与当日市值、收盘价换算。仅描述，不作显著性结论。', '', '| 分组 | 次数 | 有收益数据 | 相对 XBI 中位数 |', '|---|---:|---:|---:|']
    for k, v in data['groups'].items():
        lines.append(f"| {k} | {v['n']} | {v['pricedN']} | {pct(v['medianExcess'])} |")
    lines += ['', '| 公司 | 基金 | 季末 | 进场价 | 限价 | 限价日期/来源 | 比值 | 分组 | 相对 XBI |', '|---|---|---|---:|---:|---|---:|---|---:|']
    for r in data['rows']:
        lines.append(f"| {r['ticker']} | {r['fund']} | {r['entryPeriod']} | {r['entryPrice']:.2f} | {r['limit'] if r['limit'] is not None else '—'} | {r['limitDate'] or ''} {r['limitSource']} | {r['ratio'] if r['ratio'] is not None else '—'} | {r['group']} | {pct(r['sinceEntryVsXbi'])} |")
    return '\n'.join(lines) + '\n'


def main():
    def load(name): return json.loads((ROOT / name).read_text(encoding='utf-8'))
    data = build(load('state/fund-match-cards.json')['cards'], load('state/gate-price-backtest.json')['picks'],
                 load('state/fund-13f-history-prices.json'), load('state/order-tickets.json')['tickets'])
    (ROOT / 'state/fund-entry-vs-limit.json').write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    (ROOT / 'outputs/fund-entry-vs-limit.md').write_text(render(data), encoding='utf-8')


if __name__ == '__main__': main()
