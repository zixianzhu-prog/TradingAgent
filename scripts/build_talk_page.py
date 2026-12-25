"""A shorter page for presenting: sections picked from the full Chinese page (dashboard/dist/top5.zh.html), grouped
in the order of the talk, with a left contents list of only those parts. The spoken words stay in their own file
(outputs/peter-meeting-script-zh.md); this page shows the evidence only. No names of the audience appear on it.

    python3 scripts/build_talk_page.py   -> dashboard/dist/talk.html

No model, no network: it cuts sections out of today's page, so the numbers are the page's.
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import translate_page as tp  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "dashboard/dist/top5.zh.html"
OUTPUT = ROOT / "dashboard/dist/talk.html"
GROUPS = (
    ("一、新领域、新公司、融资", ("early", "commercial-chain")),  # "lab" and "ipo" stay on the full page only (2026-12-11)
    ("二、大药厂在用、动物实验到临床", ("deals", "smallcaps")),
    ("三、资金和内部人", ("funds",)),
    ("四、人的信号", ("people", "management-changes")),
    ("四之二、高管离任：按清单打分", ("departures",)),
    ("五、FDA 拒批", ("fda",)),
    ("六、价格和下单", ("board", "tickets", "basis", "under1b")),
    ("七、生物安全与疫情", ("biodefense",)),
    ("八、对标与跟踪记录", ("opinion-benchmark", "track")),
)
NEUTRAL = (("这是 Peter 要求的第一优先链条：", "这是第一优先的链条："), ("Peter 要的这条链：", "这条链："))


def trim(sid: str, s: str) -> str:
    """The talk page keeps only what is spoken: the Form D block's insider and departure tables repeat groups 3 and 4."""
    if sid == "early":
        cut = s.find('<h3 class="bucket-h">内部人在做什么</h3>')
        if cut > 0:
            s = s[:cut] + "</section>"
    return s


def section(page: str, sid: str) -> str:
    """The whole <section id=sid> element, nested sections included."""
    start = page.find(f'<section class="section" id="{sid}"')
    if start < 0:
        return ""
    depth = 0
    for m in re.finditer(r"<section\b|</section>", page[start:]):
        depth += 1 if m.group(0) == "<section" else -1
        if depth == 0:
            return page[start:start + m.end()]
    return page[start:]


DAMODARAN_PS = "https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/psdata.html"
DAMODARAN_FUND = "https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/fundgr.html"
DAMODARAN_HIST = "https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histgr.html"
EXPECTATIONS = "https://business.columbia.edu/faculty/research/expectations-investing-reading-stock-prices-better-returns-revised-and-updated"


def link(url: str, text: str) -> str:
    return f'<a href="{html.escape(url)}" target="_blank" rel="noopener">{html.escape(text)}</a>'


def basis_section() -> str:
    """Where each suggested buy price (limit) comes from: every input, its source and a link, for today's buy and
    starter tickets (state/ai-medicine-financial-scenarios.json, state/multiple-calibration.json,
    state/exit-multiple-history.json, state/valuation-crosscheck.json)."""
    import json
    import statistics
    load = lambda name, d: (json.loads((ROOT / name).read_text(encoding="utf-8")) if (ROOT / name).exists() else d)
    tickets = [t for t in load("state/order-tickets.json", {}).get("tickets", []) if t["action"] in ("buy", "starter")]
    fin = {c["ticker"]: c for c in load("state/ai-medicine-financial-scenarios.json", {}).get("companies", [])}
    cal = load("state/multiple-calibration.json", {})
    hist = load("state/exit-multiple-history.json", {}).get("years", {})
    xc = {r["ticker"]: r for r in load("state/valuation-crosscheck.json", {}).get("rows", [])}
    ciks = {v["ticker"].upper(): int(v["cik_str"]) for v in load("state/sec-company-tickets.json", {}).values() if v.get("ticker")}
    rows = ""
    for t in tickets:
        c = fin.get(t["ticker"])
        m = (c or {}).get("scenario_model") or {}
        if not m.get("cases"):
            continue
        base, bear = m["cases"]["base"], m["cases"]["bear"]
        g = m.get("growth_source") or {}
        src = (c.get("sources") or [""])[0]
        edgar = f"https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK={ciks.get(t['ticker'], '')}&type=10-Q&owner=include&count=40"
        x = xc.get(t["ticker"], {})
        st = x.get("street") or {}
        rows += ("<tr>"
                 f"<td><b>{html.escape(t['ticker'])}</b></td>"
                 f"<td>{m['revenue_basis_m']:,.0f} 百万美元<br><span class=\"muted-note\">{html.escape(c.get('financial_period') or '')}，"
                 f"{'最近四季合计（TTM）' if 'TTM' in (c.get('revenue_basis_type') or '') else '全年指引' if 'guidance' in (c.get('revenue_basis_type') or '') else '最近一季年化'}</span><br>{link(src, '公司财报原文')}</td>"
                 f"<td>{g.get('start', 0):.0%} → 5 年平均 {base['revenue_cagr']:.0%}<br><span class=\"muted-note\">从公司最近增速逐年降到行业基本面增速 "
                 f"{g.get('industry_fundamental_growth', 0):.1%}</span><br>{link(DAMODARAN_FUND, 'Damodaran 行业增速')}</td>"
                 f"<td>基准 {base['terminal_multiple']:.1f} 倍<br><span class=\"muted-note\">18 家同行市销率中位数；悲观 {bear['terminal_multiple']:.1f} 倍</span><br>{link(DAMODARAN_PS, 'Damodaran 行业市销率')}</td>"
                 f"<td>{('净负债 ' if (m.get('net_debt_assumption_m') or 0) >= 0 else '净现金 ')}{abs(m.get('net_debt_assumption_m') or 0):,.0f} 百万美元<br>每年稀释 {base['annual_share_dilution']:.1%}<br>{link(edgar, 'SEC 季报和股数')}</td>"
                 f"<td><b>限价 ${t['limitPrice']:.2f}</b><br>安全底线 ${(t.get('safetyFloor') or 0):.2f}<br>现价 ${t['price']:.2f}</td>"
                 f"<td>价格隐含年增长 {x.get('impliedGrowthPeer', 0):.0%}（公司现在 {g.get('start', 0):.0%}）<br>"
                 + (f"分析师平均 ${st['target']:.2f}（{st.get('analysts') or '?'} 人）<br>" if st.get("target") else "")
                 + f"{link('https://finance.yahoo.com/quote/' + t['ticker'] + '/analysis', '分析师预期')} · {link('https://www.nasdaq.com/market-activity/stocks/' + t['ticker'].lower(), 'Nasdaq 行情')}</td>"
                 "</tr>")
    peers = cal.get("peers") or {}
    peer_list = "、".join(f"{k} {v:.1f}" for k, v in sorted(peers.items(), key=lambda kv: kv[1]))
    q = cal.get("peerQuartiles") or {}
    hist_txt = "、".join(f"{y} 年 {statistics.median([p['ps'] for p in v['peers'].values() if p.get('ps')]):.1f} 倍"
                        for y, v in sorted(hist.items()) if [p for p in v["peers"].values() if p.get("ps")])
    return f"""
  <section class="section" id="basis" aria-labelledby="basis-h">
    <h2 id="basis-h">建议买入价是怎么来的：每一步的依据和出处</h2>
    <p>限价不是拍脑袋的数字，而是一条可以逐步核对的计算链：<b>5 年后每股价值 = 收入基数 × (1 + 增速)<sup>5</sup> × 退出市销率 − 净负债，再按每年稀释折算到今天的股数</b>；
    <b>限价 = 5 年后每股价值 ÷ 1.12<sup>5</sup></b>，也就是按这个价格买入、基准情景下年化回报正好 12%。安全底线用悲观情景（更低的增速和 Damodaran 行业倍数），低于它买入、即使悲观情景发生 5 年也不亏。</p>
    <div class="table-wrap"><table><thead><tr><th>公司</th><th>① 收入基数</th><th>② 增速</th><th>③ 退出倍数</th><th>④ 净负债与稀释</th><th>结果</th><th>⑤ 交叉核对</th></tr></thead><tbody>{rows}</tbody></table></div>
    <h3 class="bucket-h">每一步借鉴了什么</h3>
    <ol class="plain-list">
      <li><b>收入基数</b>：公司自己的季报新闻稿或 SEC 10-Q（上表每行的"公司财报原文"）；有全年指引用指引，否则用最近一季乘以 4，不用分析师预测。</li>
      <li><b>增速</b>：起点是公司最近一季的同比增速，5 年内逐年降到 Damodaran（纽约大学）发布的医疗信息技术行业"基本面增速"；乐观情景降到行业过去 5 年的实际收入增速。来源：{link(DAMODARAN_FUND, 'Damodaran 基本面增速')}、{link(DAMODARAN_HIST, 'Damodaran 历史增速')}。</li>
      <li><b>退出倍数</b>：基准用 18 家 AI 医疗同行今天的市销率中位数 {q.get('median', 0):.1f} 倍（四分位 {q.get('q1', 0):.1f}–{q.get('q3', 0):.1f} 倍）：{html.escape(peer_list)}；
      悲观用 {link(DAMODARAN_PS, 'Damodaran 行业市销率')}（{html.escape((cal.get('damodaran') or {}).get('data_date', ''))}）。历史检验：同一批同行过去每年 6 月 30 日的市销率中位数为 {html.escape(hist_txt)}，今天的 {q.get('median', 0):.1f} 倍在历史范围内。</li>
      <li><b>净负债、股数和稀释</b>：逐家对 SEC 10-Q/6-K 资产负债表核对（例如 Tempus 的可转债已扣除）；稀释率按 SEC 报告的股数变化，上市不足两年的公司按"资金缺口 + 股权激励"估算。</li>
      <li><b>回报要求</b>：年化 12%，是买入的最低门槛；跌破安全底线只给试探仓。</li>
      <li><b>交叉核对</b>：反向 DCF（Rappaport 与 Mauboussin {link(EXPECTATIONS, '《Expectations Investing》')}）看价格隐含多少增长；华尔街分析师平均目标价（Yahoo Finance）；价格用 Nasdaq 第二来源核对，股数、现金、收入用 SEC XBRL 核对。</li>
      <li><b>规则背后的回测</b>：下单区间回测（2014–2026，样本内 52 家、样本外 143 家）、指引上调后的股价回测（2021–2025，900 多次）、高管离任打分回测（724 次），以及把所有假设放在一起做多重检验校正的回测总账。</li>
    </ol>
    <p class="note">局限：增速和倍数仍是假设；换成更保守的 Damodaran 行业倍数后，现有限价都偏宽松，所以单子只给 0.5%–1% 的小仓位。</p>
  </section>"""


def strip_toc(page: str) -> str:
    """Remove the full page's own contents list (scripts/translate_page.add_toc), so this page gets its own."""
    page = page.replace(tp.TOC_CSS, "").replace(tp.TOC_JS, "")
    return re.sub(r'<nav class="toc".*?</nav><button class="toc-btn" type="button">目录</button>', "", page, flags=re.S)


def build() -> str:
    page = strip_toc(SOURCE.read_text(encoding="utf-8"))
    start, end = page.find('<main class="page">'), page.rfind("</main>")
    prefix, suffix = page[:start], page[end + len("</main>"):]
    prefix = re.sub(r"<title>.*?</title>", "<title>AI 医疗研究代理精选</title>", prefix, count=1, flags=re.S)
    import json
    try:
        day = json.loads((ROOT / "state/order-tickets.json").read_text(encoding="utf-8"))["tickets"][0].get("priceDate")
    except (OSError, ValueError, KeyError, IndexError):
        day = None
    asof = re.match(r"(20\d\d-\d\d-\d\d)", day or "")
    body, nav = "", ""
    for g, (label, ids) in enumerate(GROUPS, 1):
        parts = [(sid, basis_section() if sid == "basis" else trim(sid, section(page, sid))) for sid in ids]
        parts = [(sid, s) for sid, s in parts if s]
        if not parts:
            continue
        gid = f"g{g}"
        items = ""
        for sid, s in parts:
            h = re.search(r'<h2 id="([^"]+)">(.*?)</h2>', s, re.S)
            if h:
                items += f'<li><a href="#{h.group(1)}">{re.sub(r"<[^>]+>", "", h.group(2)).strip()}</a></li>'
        nav += f'<li class="grp"><a href="#{gid}">{html.escape(label)}</a></li>'   # group titles only, no sub-sections
        body += f'<h2 class="group-h" id="{gid}">{html.escape(label)}</h2>' + "".join(s for _, s in parts)
    for a, b in NEUTRAL:
        body = body.replace(a, b)
    # Left out of this shorter page at the user's request: the order-rule backtest block of the track record
    # (it stays on the full page and in outputs/order-rule-backtest.md).
    body = re.sub(r'<h3 class="bucket-h">4 · 下单规则在.*?(?=</section>)', "", body, flags=re.S)
    body = re.sub(r'<p class="note"><span>今天：</span>.*?</p>', "", body, count=1, flags=re.S)   # the sizing note, at the user's request
    intro = ('<header class="intro"><h1>AI 医疗研究代理 · 精选</h1>'
             f'<p>从完整页面里精选的部分，按讲解顺序排列{("；数据截至 " + asof.group(1)) if asof else ""}。'
             '所有单子都是纸面模拟，需要人工批准，不连接券商。</p></header>')
    toc = (f'<nav class="toc" aria-label="目录"><h2>目录</h2><input type="search" placeholder="搜索，例如：离任、FDA" aria-label="搜索小节">'
           f'<ol>{nav}</ol><a class="top" href="#">回到顶部</a></nav><button class="toc-btn" type="button">目录</button>')
    extra = ("<style>.toc li.grp>a{color:var(--ink);font-weight:700;margin-top:6px}.toc li.grp ol{margin:0 0 4px 10px}"
             "#commercial-chain td{white-space:normal}#commercial-chain td.tk,#commercial-chain td.n{white-space:nowrap}#commercial-chain table{width:100%;table-layout:auto}#commercial-chain th{white-space:normal;vertical-align:bottom}"
             "#commercial-chain td.n,#commercial-chain th.n{padding-left:4px;padding-right:4px;text-align:center}"
             "#commercial-chain td:last-child,#commercial-chain th:last-child{min-width:300px;white-space:normal}"
             "h2.group-h{font:700 clamp(24px,3vw,30px)/1.2 var(--serif);margin:48px 0 6px;padding-top:14px;border-top:3px solid var(--green)}</style>")
    return prefix + tp.TOC_CSS + extra + toc + '<main class="page">' + intro + body + "</main>" + suffix + tp.TOC_JS


def main() -> None:
    OUTPUT.write_text(build(), encoding="utf-8")
    print(str(OUTPUT))


if __name__ == "__main__":
    main()
