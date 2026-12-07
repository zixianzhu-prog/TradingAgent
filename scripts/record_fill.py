"""Append manually reported fills; never connect to a broker."""
import argparse
import json
import math
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILLS = ROOT / 'outputs/real-fills.jsonl'


def read_fills(path=FILLS):
    if not Path(path).exists():
        return []
    return [json.loads(line) for line in Path(path).read_text(encoding='utf-8').splitlines() if line.strip()]


def default_sector(ticker, root=None):
    # One sector name for both the pre-trade check and the fill ledger: the company's segment from the candidate
    # filter, else the market-wide screen (Claude, 12-07). None when neither knows the company.
    root = root or Path(__file__).resolve().parents[1]
    for path, key in (('state/candidate-filter.json', 'companies'), ('state/ai-medicine-universe-screen.json', 'companies')):
        try:
            data = json.loads((root / path).read_text(encoding='utf-8')).get(key) or {}
        except (OSError, ValueError):
            continue
        rows = data.values() if isinstance(data, dict) else data
        for row in rows:
            if str(row.get('ticker', '')).upper() == ticker.upper() and row.get('segment'):
                return row['segment']
    return None


def append_fill(ticker, side, shares, price, day, by, path=FILLS, sector=None):
    ticker = ticker.upper().strip()
    date.fromisoformat(day)
    if not ticker or side not in ('buy', 'sell') or not by.strip() or not math.isfinite(shares) or not math.isfinite(price) or shares <= 0 or price <= 0:
        raise ValueError('成交资料无效')
    rows = read_fills(path)
    if rows and day < max(r['date'] for r in rows):
        raise ValueError('成交日期不能早于现有记录；请按成交顺序登记')
    held = sum(r['shares'] * (1 if r['side'] == 'buy' else -1) for r in rows if r['ticker'] == ticker)
    if side == 'sell' and shares > held + 1e-9:
        raise ValueError('卖出股数超过持仓')
    row = {'ticker': ticker, 'side': side, 'shares': shares, 'price': price, 'date': day, 'by': by, 'timestamp': datetime.now(timezone.utc).isoformat(), 'sector': sector}
    with Path(path).open('a', encoding='utf-8') as f:
        f.write(json.dumps(row, ensure_ascii=False) + '\n')
    return row


def main():
    p = argparse.ArgumentParser()
    p.add_argument('ticker'); p.add_argument('side', choices=['buy', 'sell']); p.add_argument('shares', type=float); p.add_argument('price', type=float)
    p.add_argument('--date', required=True); p.add_argument('--by', required=True); p.add_argument('--sector')
    a = p.parse_args()
    append_fill(a.ticker, a.side, a.shares, a.price, a.date, a.by, sector=a.sector or default_sector(a.ticker))

if __name__ == '__main__':
    main()
