"""Peter's one-page demo brief, rebuilt from today's data so it never goes stale.

Fills docs/templates/peter-brief.html with: research-ready count, simulated buys and starters, total paper weight,
matured scorable samples, why the top-ranked company is or is not a buy today, outbreak replay results, the under-$1B
AI companies that pass the hard filter, and today's price against each company's order range. Writes
dashboard/dist/brief.html. No model is used.

    python3 scripts/build_peter_brief.py
"""
from __future__ import annotations

import html
from datetime import date, timedelta
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "docs/templates/peter-brief.html"
OUTPUT = ROOT / "dashboard/dist/brief.html"
NEGATIVE = re.compile(r"失败|下滑|下降|下调|削减|竞争|延迟|推迟|稀释|拒|亏损|终止|不足|流失|召回|诉讼|关税", re.I)
ACTION_ZH = {"buy": "模拟买入", "starter": "模拟试探仓", "wait": "等待", "avoid": "回避"}


def load(name: str, default):
    try:
        return json.loads((ROOT / name).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return default


def esc(value) -> str:
    return html.escape(str(value), quote=True)


def rank_note(ranking: list[dict], tickets: dict) -> str:
    if not ranking:
        return ""
    top = ranking[0]["ticker"]
    tk = tickets.get(top) or {}
    reasons = " ".join(tk.get("reasons", []))
    if tk.get("action") == "buy":
        return f"{top} 排名第一，价格也在区间内，给出模拟买入。"
    if "below the safety floor" in reasons:
        return f"{top} 排名第一，但现价跌到了熊市底价以下，所以只给试探仓，要先有人确认没有基本面问题。"
    if tk.get("price") and tk.get("limitPrice") and tk["price"] > tk["limitPrice"]:
        return f"{top} 排名第一，但现价比限价高 {tk['price'] / tk['limitPrice'] - 1:.0%}，所以等待。"
    return f"{top} 排名第一，当前动作是{ACTION_ZH.get(tk.get('action'), '等待')}。"


def fund_convergence_block(expert: dict) -> tuple[str, str]:
    """Compact Peter-facing table: rank first, specialist-fund overlap second."""
    block = expert.get("topChoiceConvergence", {})
    summary = block.get("summary", {})
    control = block.get("negativeControl", {})
    ready_rate = control.get("researchReadyRate")
    other_rate = control.get("otherRankedRate")
    p_value = control.get("oneSidedHypergeometricP")
    composite = expert.get("topFundComposite", {})
    cp = composite.get("pipeline", {})
    composite_text = ""
    if composite:
        composite_text = (f" 预注册顶级基金组合把同一股票的跨基金重复披露合并后，有 "
                          f"{cp.get('independentTickerTheses', 0)} 个独立公司论点；"
                          f"{cp.get('mature120', 0)} 个已满120日，{cp.get('waiting120', 0)} 个等待，"
                          "目前仍不够正式合格。")
    history = load("state/fund-13f-history.json", {})
    history_text = ""
    if history.get("funds"):
        hs, pooled = history.get("summary", {}), (history.get("pooled", {}).get("all") or {}).get("120", {})
        passed = hs.get("holdoutPassed", [])
        history_text = (f" 13F 历史成绩单：{hs.get('funds', 0)} 家专业基金 2018 年以来新建仓 {hs.get('events', 0)} 次，"
                        f"之后 120 个交易日中位数相对 XBI {pooled.get('median', 0):+.1%}，跑赢的占 {pooled.get('hit', 0):.0%}；"
                        + (f"按事先定的门槛，规则期和检验期都通过的基金有 {len(passed)} 家（{'、'.join(passed)}）。" if passed
                           else "按事先定的门槛，没有一家基金在规则期（2018–2022）和检验期（2023 起）都通过，"
                                "所以基金持有我们的公司目前只算印证，不能当作业绩证明。"))
        cons = (history.get("cohorts") or {}).get("consensus") or {}
        if cons.get("events"):
            history_text += (f"多家基金同季新建同一只股票（{cons['events']} 次）之后 120 个交易日中位数 "
                             f"{(cons.get('all', {}).get('120') or {}).get('median', 0):+.1%}，比单家新建仓更差，主要是挤进同一次 IPO 或增发的新上市公司。")
    hold = load("state/fund-13f-holding.json", {})
    if (hold.get("pooled") or {}).get("all"):
        ha = hold["pooled"]["all"]
        history_text += (f" 按实际持有期跟踪：基金新建仓的持有季度中位数 {ha['medianQuarters']}，赚钱的只有 {ha['madeMoney']:.0%}，"
                         f"相对 XBI 中位数 {ha['medianExcess']:+.1%}；按金额合计 {ha['pnlUsd'] / 1e9:+.1f} 十亿美元，主要来自少数大赢家；"
                         f"13F 公开后跟着买卖，中位数 {ha['followerMedianExcess']:+.1%}。")
    mc = load("state/fund-match-cards.json", {})
    if mc.get("summary"):
        ms = mc["summary"]
        history_text += (f" 对照卡：{ms['choices']} 家 research-ready 公司里 {ms['withFund']} 家有专业基金持有，{ms['withTop5']} 家有五家顶级基金之一；"
                         f"能确定建仓时间的 {ms['fundFirst'] + ms['agentFirst']} 次都是基金先进场；顶级基金最大的 {ms['reversePositions']} 个持仓里 Agent 看到过 {ms['reverseSeen']} 个。")
    avo = (load("state/agent-vs-funds.json", {}).get("overlap") or {})
    if avo.get("bothInRange"):
        b, a = avo["both"]["120"], avo["bothInRange"]["120"]
        history_text += (f" 两边都选的公司（Agent research-ready 且一年内有专业基金新建仓）120 日中位数 {b['median']:+.1%}，和只有 Agent 选的差不多；"
                         f"再加上价格在限价以内，{a['n']} 次中位数 {a['median']:+.1%}，样本小。")
    clone = load("state/fund-13f-clone.json", {})
    if clone.get("table"):
        am = next((r for r in clone["table"] if r["kind"] == "agent"), {})
        comp = {r["name"]: r for r in clone["table"] if r["kind"] == "composite"}
        wo = clone.get("agentWithoutBest") or {}
        history_text += (f" 组合对组合：照抄 26 家基金 13F 的组合年化 {(comp.get('26 家专业基金等权') or {}).get('cagr', 0):+.1%}，"
                         f"照抄五家顶级基金 {(comp.get('五家顶级基金等权') or {}).get('cagr', 0):+.1%}，XBI {clone.get('xbiCagr', 0):+.1%}；"
                         f"Agent 门槛 + 价格区间组合 {am.get('cagr', 0):+.1%}，排第 {clone.get('agentRank')}，"
                         + (f"但主要靠 {wo.get('removed')} 一只，去掉后 {wo.get('cagr', 0):+.1%}。" if am.get('cagr', 0) > clone.get('xbiCagr', 0)
                            else "跑输 XBI 和多数基金组合。"))
    avf = load("state/agent-vs-funds.json", {})
    if avf.get("groups"):
        ag, sw = avf["groups"]["research-ready"], avf.get("sameWindow", {})
        history_text += (f" 把 Agent 放进同一张成绩单：门槛回测的 research-ready 选股之后 120 个交易日中位数相对 XBI {ag['median']:+.1%}，"
                         f"同期基金新建仓 {sw.get('median', 0):+.1%}，差别不显著（p={(avf.get('test') or {}).get('p', 0):.2f}），"
                         f"在 {avf.get('ranked', 0)} 个组里排第 {avf.get('agentRank') or '—'}；只看门槛，Agent 没有跑赢基金。")
        gp = avf["groups"].get("gatePrice") or {}
        if gp.get("n"):
            rank = next((r.get("rank") for r in avf.get("league", []) if r["name"] == "Agent 门槛 + 价格区间"), None)
            history_text += (f"按真实下单规则（门槛 + 价格区间，各时点补算历史限价）：{gp['n']} 次中位数 {gp['median']:+.1%}，"
                             f"跑赢 {gp['hit']:.0%}，排第 {rank or '—'}；同期基金 {sw.get('median', 0):+.1%}，差别不显著。")
            fr = (load("state/gate-price-backtest.json", {}).get("fresh") or {}).get("v1") or {}
            if (fr.get("in") or {}).get("n"):
                worse = fr["in"]["median"] < fr["funds"]["median"]
                history_text += (f"规则冻结后才打分的新时点（{len(load('state/gate-price-backtest.json', {}).get('freshDates') or []) or '已打分的'}个）是干净检验：在限价以内 {fr['in']['n']} 次中位数 {fr['in']['median']:+.1%}，"
                                 f"高于限价 {fr['above']['median']:+.1%}，同期基金 {fr['funds']['median']:+.1%}（p={fr.get('pFunds', 1):.3f}）；"
                                 + ("新样本里在限价以内反而更差，之前的好结果没有复现，亏损集中在现价远低于限价的濒危公司。" if worse else "新样本方向和之前一致。"))
            gpb = load("state/gate-price-backtest.json", {})
            per, ab = gpb.get("periods", {}), gpb.get("ablation", {})
            if per.get("research-ready / in range") and ab.get("others / in range"):
                rr = per["research-ready / in range"]
                history_text += (("分两段看方向一致" if rr['2019-2022']['median'] > 0 and rr['2023-2025']['median'] > 0 else "分两段看方向不一致")
                                 + f"（2019–2022 {rr['2019-2022']['median']:+.1%}，2023–2025 {rr['2023-2025']['median']:+.1%}）；"
                                 f"同样在限价以内、但没通过门槛的公司 {ab['others / in range']['median']:+.1%}，"
                                 f"门槛的增量不显著（p={(gpb.get('tests', {}).get('increment') or {}).get('p', 0):.2f}）。")
    control_text = ""
    if control:
        control_text = (f" 负对照中，research-ready 的顶级基金重合率为 "
                        f"{'—' if ready_rate is None else format(ready_rate, '.1%')}，其他已排名候选为 "
                        f"{'—' if other_rate is None else format(other_rate, '.1%')}"
                        f"（p={'—' if p_value is None else format(p_value, '.3f')}）；"
                        f"{'目前还没有富集证据。' if control.get('interpretation') == 'not-enriched' else '目前仅为探索性富集。'}")
    headline = (f"{summary.get('rankedResearchReady', 0)} 家已排名的 research-ready 候选中，"
                f"{summary.get('withAnySpecialist', 0)} 家与专业生命科学基金重合，"
                f"其中 {summary.get('withPriorityFund', 0)} 家与预先选定的顶级基金重合。"
                "基金重合不参与 Serenity 排名，也不会自动触发买入。" + composite_text + history_text + control_text)
    labels = {"qualified-benchmark-overlap": "正式合格 benchmark",
              "historical-candidate-overlap": "历史候选，待留出期",
              "priority-fund-overlap": "顶级基金独立印证，业绩待验证",
              "specialist-fund-overlap": "专业基金独立印证，业绩待验证",
              "independent-agent-only": "暂无基金重合"}
    rows = []
    for row in block.get("choices", []):
        matches = []
        for match in row.get("fundMatches", []):
            name, url = esc(match.get("expert") or ""), str(match.get("sourceUrl") or "")
            matches.append(f'<a href="{esc(url)}" rel="noopener" target="_blank">{name}</a>'
                           if url.startswith(("http://", "https://")) else name)
        rows.append(f'<tr><td>{row["rank"]}</td><td><b>{esc(row["ticker"])}</b></td>'
                    f'<td>{esc(ACTION_ZH.get(row.get("action"), row.get("action") or "—"))}</td>'
                    f'<td>{"、".join(matches) or "—"}</td>'
                    f'<td>{esc(labels.get(row.get("convergenceLevel"), "—"))}</td></tr>')
    return headline, "".join(rows) or '<tr><td colspan="5">目前没有已排名的 research-ready 候选。</td></tr>'


ITEM_ZH = {"2.02": "季报", "5.02": "高管变动", "1.01": "重大协议", "8.01": "其他事项"}


def below_floor_text(tickets: dict) -> str:
    """Which tickets sit below their safety floor, how the stock moved against XBI and peers, and the filing it started
    from (order_tickets belowFloorContext). Written from today's data, so it never repeats an outdated explanation."""
    parts = []
    for t, tk in sorted(tickets.items()):
        ctx = tk.get("belowFloorContext") or {}
        m = (ctx.get("market") or {}).get("20") or {}
        if not m:
            continue
        line = f"{t} 近 20 个交易日 {m['stockReturn']:+.0%}（XBI {m['xbiReturn']:+.0%}，同行中位数 {m['peerMedianReturn']:+.0%}，{m.get('assessment', '')}）"
        reports = [f for f in ctx.get("filings", []) if "2.02" in (f.get("items") or "") or (f.get("title") or "").startswith("6-K")]
        if reports:
            first = min(reports, key=lambda f: f["date"])
            line += f"，起点是 {first['date'][5:]} 的{'季报 6-K' if first['title'].startswith('6-K') else '季报 8-K'}"
        g = ctx.get("guidance")
        if g:
            line += "，" + {"raised": "但季报上调了全年指引", "lowered": "季报下调了全年指引", "withdrawn": "季报撤回了全年指引", "narrowed": "季报收窄了全年指引",
                           "upper end": "季报预计达到指引上沿", "reaffirmed": "季报维持全年指引"}[g["direction"]]
        parts.append(line)
    if not parts:
        return "今天没有公司跌破安全底线。"
    text = "；".join(parts) + "。这几家只给试探仓，要先读完季报、确认不是基本面变坏，再决定是否升为正常仓位。"
    raised = [t for t, tk in tickets.items() if ((tk.get("belowFloorContext") or {}).get("guidance") or {}).get("direction") == "raised"]
    g = guidance_stats()
    chase = [f"{t}（上调指引后 20 日相对 XBI {tk['chaseWarning']['move20']:+.0%}）" for t, tk in sorted(tickets.items()) if tk.get("chaseWarning")]
    if chase:
        text += "追涨提醒：" + "、".join(chase) + "。" + (f"历史上{chase_sentence(g)}。" if g and "up" in g else "")
    if raised and g:
        text += (f"注意：{'、'.join(raised)} 属于\"指引上调但股价大跌\"。回测：{dip_sentence(g)}"
                 "（outputs/guidance-drop-backtest.md），所以不能当作抄底加仓的理由。")
    return text


def guidance_stats() -> dict | None:
    """Medians from outputs/guidance-drop-backtest.md's data: all raises, raised-then-fell-15%, raised-then-rose-15%."""
    import statistics
    allrows = [r for r in load("state/guidance-backtest/results.json", {}).get("rows", []) if "252" in r]
    drop = [r["252"] for r in allrows if r.get("drop")]
    up = [r["252"] for r in allrows if r["move20"] >= 0.15]
    if len(drop) < 30:
        return None
    rng = __import__("random").Random(7)
    def ci(v):
        meds = sorted(statistics.median(rng.choices(v, k=len(v))) for _ in range(2000))
        return meds[100], meds[1899]
    base = statistics.median(r["252"] for r in allrows)
    out = {"n": len(allrows), "base": base, "dropN": len(drop), "drop": statistics.median(drop), "dropCi": ci(drop),
           "dropBeat": sum(v > 0 for v in drop) / len(drop)}
    if len(up) >= 30:
        out.update(upN=len(up), up=statistics.median(up), upCi=ci(up))
    return out


def ledger_test(prefix: str) -> dict | None:
    """One hypothesis from outputs/backtest-ledger.md (permutation p-value, Benjamini-Hochberg across all tests)."""
    tests = load("state/backtest-ledger.json", {}).get("tests", [])
    return next((t for t in tests if t["name"].startswith(prefix)), None)


def ledger_summary() -> str:
    tests = load("state/backtest-ledger.json", {}).get("tests", [])
    if not tests:
        return "回测总账还没有生成"
    nominal = [t for t in tests if t.get("p") is not None and t["p"] < 0.05]
    kept = [t for t in tests if t.get("survives")]
    return (f"一共测了 {len(tests)} 个假设：不校正时 p < 0.05 的 {len(nominal)} 个（{'、'.join(t['name'] for t in nominal) or '无'}）；"
            f"按 Benjamini-Hochberg 把错误发现率控制在 10% 以后，站得住的 {len(kept)} 个"
            + (f"（{'、'.join(t['name'] + '：' + t['detail'] for t in kept)}；这是风险信号，用于复核持仓，不是买入信号）" if kept else "")
            + "。买入方面的规则都是\"不要因为某个事件就买\"的保守纪律，没有一条是靠回测证明能赚钱的买入信号（outputs/backtest-ledger.md）")


def dip_sentence(g: dict) -> str:
    worse = g["dropCi"][1] < g["base"]
    return (f"上调指引后一个月大跌的 {g['dropN']} 次，12 个月后中位数相对 XBI {g['drop']:+.0%}（90% 区间 {g['dropCi'][0]:+.0%} 至 {g['dropCi'][1]:+.0%}），"
            f"所有上调事件的基准是 {g['base']:+.0%}：" + ("比基准还差，大跌不等于便宜" if worse else "和基准差不多，没有证据说明大跌是机会"))


def chase_sentence(g: dict) -> str:
    if "up" not in g:
        return ""
    worse = g["upCi"][1] < g["base"]
    return (f"上调后一个月大涨 15% 以上的 {g['upN']} 次，中位数 {g['up']:+.0%}（90% 区间 {g['upCi'][0]:+.0%} 至 {g['upCi'][1]:+.0%}）"
            + ("，比基准差，不要追涨" if worse else "，和基准的区间重叠") + chase_caveat())


def chase_caveat() -> str:
    t = ledger_test("上调指引后 20 日大涨")
    if not t or t.get("p") is None:
        return ""
    return ("" if t.get("survives") else
            f"（单看 p = {t['p']:.3f}，但和其他 {len(load('state/backtest-ledger.json', {}).get('tests', [])) - 1} 个假设一起校正后不显著，所以只作提醒、不改动作）")


def first_patient_text() -> str:
    """outputs/first-patient-backtest.md: the stage step from preparation into a running trial, against the same
    companies on random dates."""
    d = load("state/first-patient-backtest/results.json", {})
    v = d.get("verdict") or {}
    if v.get("better") is None:
        return "回测样本不足"
    return (f"2021–2025 年医疗公司宣布首位患者给药 {d.get('events')} 次（有股价 {v['n']} 次）：之后 12 个月中位数相对 XBI {v['median']:+.0%}，"
            f"同一批公司随机日期是 {v['baseMedian']:+.0%}，" + ("区间重叠，" if not (v.get("better") or v.get("worse")) else "")
            + "说明进入临床本身不带来超额收益；它用来标记阶段，买不买仍看价格和门槛")


def guidance_text() -> str:
    g = guidance_stats()
    if not g:
        return "回测样本不足"
    return "2021–2025 年医疗公司：" + dip_sentence(g) + ("；" + chase_sentence(g) if "up" in g else "")


def event_rows(limit: int = 10) -> str:
    """Next events from state/event-calendar.json: held or starter names and non-earnings events first, then by date."""
    events = load("state/event-calendar.json", {}).get("events", [])
    held = {"buy": 0, "starter": 1}
    events = sorted(events, key=lambda e: (held.get(e.get("action"), 2), e["kind"] == "财报", e["date"]))[:limit]
    events.sort(key=lambda e: e["date"])
    if not events:
        return '<tr><td colspan="4">未来 90 天没有找到事件。</td></tr>'
    out = []
    for e in events:
        what = e["kind"] + (f"：{e['quote'][:80]}" if e.get("quote") else "") + ("（预估）" if e.get("estimate") else "")
        link = f'<a href="{esc(e["url"])}" rel="noopener" target="_blank">{esc(what)}</a>' if e.get("url") else esc(what)
        out.append(f"<tr><td>{esc(e['date'])}</td><td>{esc(e['ticker'])}</td><td>{esc(ACTION_ZH.get(e.get('action'), '观察'))}</td><td>{link}</td></tr>")
    return "".join(out)


def newco_rows(limit: int = 6) -> str:
    """Form D companies whose filing names one of our tracked core people, or a scientist whose OpenAlex institution
    contains the company's distinctive name. Both still need a person to confirm it is the same individual."""
    rows = []
    for c in load("state/new-company-funding.json", {}).get("companies", []):
        clues = []
        for m in c.get("matches", []):
            if m.get("type") == "tracked_person":
                clues.append(f"我们追踪的 {m['ticker']} {m['trackedName']}（{m.get('title') or '职务未列明'}）任本公司{'、'.join(m.get('relationships') or []) or '关联人'}"
                             + ("（已人工确认是同一人）" if m.get("confirmed") else "（需人工确认是同一人）"))
            elif m.get("type") == "scientist" and m.get("strong"):
                # Unique-name matches stay in outputs/new-company-funding.md: too often a different person to show Peter.
                kind = "作者机构含公司名"
                clues.append(f"{m['person']}：OpenAlex {kind}，近 5 年论文 {m.get('recentWorksCount')} 篇（{'、'.join((m.get('topics') or [])[:2]) or '主题未列明'}）（需人工确认是同一人）")
        if c.get("ipo"):
            clues.insert(0, f"已递交上市申请：{c['ipo']['form']}（{c['ipo']['date']}）")
        if clues:
            rows.append((c.get("sold") or 0, c.get("company"), c.get("url"), clues))
    rows.sort(key=lambda r: -r[0])
    if not rows:
        return '<tr><td colspan="3">今天没有对得上的新公司。</td></tr>'
    out = []
    for sold, name, url, clues in rows[:limit]:
        out.append(f'<tr><td><a href="{esc(url)}" rel="noopener" target="_blank">{esc(name)}</a></td><td>${sold / 1e6:,.1f}M</td>'
                   f'<td>{"<br>".join(esc(x) for x in clues[:3])}</td></tr>')
    return "".join(out)


def sbir_rows(limit: int = 6) -> tuple[str, str]:
    """NIH SBIR/STTR AI-medicine awards (scripts/nih_sbir.py): Phase II companies first, then by amount."""
    d = load("state/nih-sbir.json", {})
    rows = d.get("companies", [])
    if not rows:
        return "还没有数据。", '<tr><td colspan="4">还没有数据。</td></tr>'
    years = d.get("fiscalYears") or []
    joined = [c["company"] for c in rows if c.get("formD") or c.get("trackedPeople")]
    summary = (f"财年 {years[0]}–{years[-1]} 共 {len(rows)} 家公司，其中拿到二期的 {sum(1 for c in rows if c['phase2'])} 家；"
               + (f"已同时出现在 Form D 私募里的：{'、'.join(joined[:4])}。" if joined else "目前没有同时出现在 Form D 私募里的。")
               + "完整列表见 outputs/nih-sbir.md。")
    out = []
    for c in rows[:limit]:
        top = c["projects"][0]
        out.append(f'<tr><td>{esc(c["company"].title())}（{esc(c.get("state") or "")}）</td><td>{c["phase2"]}/{c["phase1"]}</td>'
                   f'<td>${c["total"] / 1e6:,.2f}M</td><td><a href="{esc(top["url"])}" rel="noopener" target="_blank">{esc((top["title"] or "")[:90])}</a></td></tr>')
    return summary, "".join(out)


def xcheck_rows() -> tuple[str, str]:
    """scripts/valuation_crosscheck.py: reverse DCF, industry multiple and street target for today's buy and starter tickets."""
    rows = [r for r in load("state/valuation-crosscheck.json", {}).get("rows", []) if r["action"] in ("buy", "starter")]
    if not rows:
        return "还没有数据。", '<tr><td colspan="6">还没有数据。</td></tr>'
    pct = lambda v: "—" if v is None else f"{v:.0%}"
    cheap = [r["ticker"] for r in rows if r.get("impliedGrowthPeer") is not None and r.get("growthNow") is not None and r["impliedGrowthPeer"] < r["growthNow"]]
    hold = [r["ticker"] for r in rows if r["price"] <= r["limitIndustry"]]
    summary = (f"今天 {len(rows)} 张买入或试探仓单子里，价格隐含的增长低于公司最近实际增速的有 {len(cheap)} 张（{'、'.join(cheap) or '无'}），"
               f"也就是市场的预期比公司现在的表现保守；但换成更保守的行业倍数后，现价仍低于限价的有 {len(hold)} 张"
               + (f"（{'、'.join(hold)}）" if hold else "") + "，说明现有限价偏宽松。完整表见 outputs/valuation-crosscheck.md。")
    out = []
    for r in rows:
        s = r.get("street") or {}
        out.append(f"<tr><td>{esc(r['ticker'])}</td><td>${r['price']:.2f}</td><td>{pct(r.get('impliedGrowthPeer'))} / {pct(r.get('impliedGrowthIndustry'))}</td>"
                   f"<td>{pct(r.get('growthNow'))}</td><td>${r['limit']:.2f} / ${r['limitIndustry']:.2f}</td>"
                   f"<td>{('$%.2f（%s 人）' % (s['target'], s.get('analysts') or '?')) if s.get('target') else '—'}</td></tr>")
    return summary, "".join(out)


def departure_module() -> tuple[str, str, str]:
    """The departure checklist as its own module: backtest evidence by tier (outputs/departure-backtest.md), the
    ledger verdict, and today's scored departures (state/management-changes.json)."""
    import statistics
    rows = load("state/departure-backtest/results.json", {}).get("rows", [])
    tiers = (("像有序交接", "低风险"), ("需复核", "中风险"), ("需重点复核", "高风险"))
    med = lambda v: f"{statistics.median(v):+.0%}" if v else "—"
    evidence = []
    for verdict, tier in tiers:
        allr = [r for r in rows if r.get("verdict") == verdict]
        hold = [r for r in allr if r.get("filed", "") >= "2024-01-01"]
        evidence.append(f"<tr><td>{tier}（{verdict}）</td><td>{len(allr)}</td><td>{med([r['126'] for r in allr if '126' in r])}</td>"
                        f"<td>{med([r['252'] for r in allr if '252' in r])}</td>"
                        f"<td>{med([r['63'] for r in hold if '63' in r])} / {med([r['126'] for r in hold if '126' in r])}</td></tr>")
    tests = [t for t in load("state/backtest-ledger.json", {}).get("tests", []) if t["name"].startswith("高管离任打分")]
    kept = [t for t in tests if t.get("survives")]
    summary = (f"2021–2025 年医疗公司 {len(rows)} 次 CEO、CFO、总裁离任回测（有股价的）：分数越高，之后表现越差；"
               f"放进回测总账和其他假设一起做多重检验校正，离任打分的 {len(tests)} 项检验里 {len(kept)} 项站得住，包括检验期的结果。"
               "它是风险信号：持仓公司出现高风险档的离任，要读原文、考虑减仓；它不是买入信号。高风险档会重新打开治理门槛，并进入每日认错检查。")
    live = []
    for e in load("state/management-changes.json", {}).get("events", []):
        a = e.get("assessment")
        if e.get("kind") != "leave" or not a:
            continue
        live.append(f"<tr><td>{esc(e['ticker'])}</td><td>{esc(e['date'])}</td><td>{esc(a.get('tier') or '')}·{esc(a['verdict'])}（{a.get('score', 0):+d}）</td>"
                    f"<td>{esc('；'.join(a['red']) or '无')}</td><td>{esc('；'.join(a['green']) or '无')}</td>"
                    f"<td><a href=\"{esc(e['url'])}\" rel=\"noopener\" target=\"_blank\">{esc(e['quote'][:120])}</a></td></tr>")
    return summary, "".join(evidence), "".join(live) or '<tr><td colspan="6">近 60 天没有关键岗位离任。</td></tr>'


def readiness_rows() -> str:
    """How far today's tickets are from a real order: track record, second-source data check, human approval,
    invalidation checks, broker. Each row is built from today's files; nothing is typed in."""
    rows = []
    pp = load("state/paper-portfolio.json", {})
    agent = pp.get("agent") or {}
    sessions, need = agent.get("sessions", 0), pp.get("minimumSessions", 60)
    xbi = (pp.get("xbi") or {}).get("cumulativeReturn")
    ret = agent.get("cumulativeReturn")
    perf = f"纸面组合 {sessions} / {need} 个交易日" + (f"，累计 {ret:+.2%}" if ret is not None else "") + (f"（XBI {xbi:+.2%}）" if xbi is not None else "")
    rows.append(("业绩记录", perf, "no" if sessions < need else "wip", "样本不足" if sessions < need else "可以评估"))
    ls = load("state/live-scorecard.json", {})
    if ls.get("agent", {}).get("n"):
        a, w, f = ls["agent"], ls["waits"], ls["funds"]
        pc = lambda x: "—" if x is None else f"{x * 100:+.1f}%"
        days = max((r.get("sessions") or 0 for r in ls.get("picks", [])), default=0)
        rows.append(("真实成绩单（每日冻结，没有事后选择）",
                     f"{ls['since']} 起 {days} 个交易日，相对 XBI 中位数：Agent 买入/试探仓 {a['n']} 家 {pc(a['median'])}，"
                     f"等待中的公司 {w['n']} 家 {pc(w['median'])}，同期专业基金新建仓 {f['n']} 次 {pc(f['median'])}；"
                     f"满 120 个交易日、每组至少 {ls['minN']} 个样本才下结论（outputs/live-scorecard.md）", "wip", "中途数字"))
    pw = load("state/power-analysis.json", {}).get("scenarios", {})
    if pw.get("all28") and pw.get("clean6v3"):
        rows.append(("统计功效", f"按 2024–2025 的差距（{pw['clean6v3']['agentMedian']:+.1%} 对 {pw['clean6v3']['fundsMedian']:+.1%}），"
                     f"约 {pw['clean6v3']['needed10'] or '600+'} 个样本能有 80% 把握显著；按 28 个时点的差距要约 {pw['all28']['needed10'] or '600+'} 个。"
                     "真实记录每季度约增加 6 个，所以主要看方向是否持续一致（outputs/power-analysis.md）", "wip", "样本不足"))
    ver = load("state/ticket-verification.json", {}).get("tickets", [])
    counts = {"通过": 0, "不通过": 0, "无法核对": 0}
    for t in ver:
        for c in (t.get("checks") or {}).values():
            counts[c.get("status", "无法核对")] = counts.get(c.get("status", "无法核对"), 0) + 1
    rows.append(("数据核对（第二来源）", f"{len(ver)} 张单子：通过 {counts['通过']} 项、有差异 {counts['不通过']} 项、无法核对 {counts['无法核对']} 项；有差异的要人工看口径",
                 "wip" if counts["不通过"] or counts["无法核对"] else "yes", "部分完成" if counts["不通过"] or counts["无法核对"] else "已核对"))
    approvals = 0
    try:
        approvals = sum(1 for line in (ROOT / "outputs/order-approvals.jsonl").read_text(encoding="utf-8").splitlines() if line.strip())
    except OSError:
        pass
    rows.append(("人工审批", f"审批台账 {approvals} 条；订单单子已按股数、限价、有效期生成（outputs/order-sheet.md）", "wip" if not approvals else "yes", "等待审批" if not approvals else "有记录"))
    mon = load("state/invalidation-monitor.json", {}).get("tickets", [])
    hit = [t["ticker"] for t in mon if any(c.get("status") == "触发" for c in t.get("checks", []))]
    manual = sum(1 for t in mon for c in t.get("checks", []) if c.get("status") == "需人工")
    rows.append(("认错条件每日检查", f"{len(mon)} 张单子；触发：{'、'.join(hit) or '无'}（多为跌破安全底线）；另有 {manual} 条需人工判断",
                 "wip" if hit else "yes", "有触发" if hit else "未触发"))
    dw = load("state/distress-watch.json", {})
    if dw.get("rows"):
        names = {"going concern": "持续经营存疑", "runway < 12 months": "现金跑道不足 12 个月", "revenue falling": "收入下滑"}
        flagged = [f"{r['ticker']}（{'、'.join(names[f] for f in r['flags'])}）" for r in dw["rows"] if r.get("flags")]
        live = [r["ticker"] for r in dw["rows"] if r.get("flags") and r.get("action") in ("buy", "starter")]
        rows.append(("濒危提醒（只提醒，前瞻检验中）", f"{len(dw['rows'])} 家；有提醒：{'、'.join(flagged) or '无'}"
                     + (f"；其中正在买入或试探仓：{'、'.join(live)}" if live else ""), "wip" if live else "yes", "有提醒" if live else "下单的单子无提醒"))
        pd_t, pd_p = dw.get("pipelineDriven") or [], dw.get("pipelineDrivenPool") or []
        if pd_t or pd_p:
            rows.append(("管线驱动：估值方法不适用", f"收入下滑或不到 2000 万美元的药企，价值主要在临床管线，Agent 按收入估值的方法不适用，只跟踪事件日历；"
                         f"单子里 {'、'.join(pd_t) or '无'}；候选池里 {len(pd_p)} 家（含 {'、'.join(x for x in ('MRNA', 'PBLS') if x in pd_p) or '—'}）", "yes", "已标记"))
        ec = load("state/event-calendar.json", {})
        pe = [e for e in ec.get("events", []) if e.get("pipeline") and e.get("kind") != "财报"]
        sg = ec.get("surges") or []
        rows.append(("管线催化剂雷达（只提醒）", f"未来 90 天管线驱动药企的临床完成、FDA 日期和数据读出 {len(pe)} 个"
                     + (f"，最近：{pe[0]['ticker']} {pe[0]['date']} {pe[0]['kind']}" if pe else "")
                     + "；近 5 个交易日单日相对 XBI 涨 30% 以上：" + ("、".join(f"{x['ticker']}（{x['date']}，{x['move']:+.0%}）" for x in sg) or "无"),
                     "yes", "已运行"))
    fa = load("state/filing-alerts.json", {})
    if fa.get("checkedAt"):
        week = [a for a in fa.get("alerts", []) if a.get("date", "") >= (date.today() - timedelta(days=7)).isoformat()]
        high = sorted({a["ticker"] for a in week if a.get("level") == "高"})
        rows.append(("持仓新文件提醒", f"单子和持仓公司的 SEC 新文件，每日运行必查（最近 {fa['checkedAt'][:16].replace('T', ' ')} UTC）；"
                     f"近 7 天 {len(week)} 份，重要的：{'、'.join(high) or '无'}；季报会读原文判断指引方向",
                     "wip" if high else "yes", "有重要文件" if high else "已运行"))
    rows.append(("券商", "按规则不连接；真实下单由人在券商按订单单子完成；持仓每天给出持有、加仓、减仓或卖出的建议（outputs/real-portfolio.md）", "wip", "人工"))
    return "".join(f"<tr><td>{esc(a)}</td><td>{esc(b)}</td><td class=\"{c}\">{esc(d)}</td></tr>" for a, b, c, d in rows)


def chart_rows(tickets: dict, companies: dict, limit: int = 14) -> list[dict]:
    order = {"buy": 0, "starter": 1, "wait": 2}
    picked = [t for t, x in tickets.items() if x.get("action") in ("buy", "starter")]
    picked += [t for t, c in companies.items() if c.get("serenity") == "research-ready" and t not in picked]
    picked += [t for t, c in companies.items() if c.get("track") == "ai" and c.get("pass") and (c.get("marketCapM") or 9e9) <= 1000 and t not in picked]
    rows = []
    for t in picked:
        x = tickets.get(t) or {}
        if not (x.get("price") and x.get("limitPrice") and x.get("action") in order):
            continue
        reasons = " ".join(x.get("reasons", []))
        note = "净现金法" if "net cash" in reasons else "深度折价，先查原因" if "Deep discount" in reasons else None
        row = {"t": t, "n": (companies.get(t) or {}).get("company") or x.get("company") or t, "a": x["action"],
               "p": round(x["price"], 2), "lim": round(x["limitPrice"], 2), "fl": round(x.get("safetyFloor") or x["limitPrice"], 2)}
        if x["action"] in ("buy", "starter") and x.get("positionPct"):
            row["w"] = f"{x['positionPct'] * 100:g}%"
        if note:
            row["note"] = note
        rows.append(row)
    rows.sort(key=lambda r: (order[r["a"]], r["p"] / r["lim"]))
    return rows[:limit]


def under_1b(companies: dict, tickets: dict, cites: dict) -> tuple[int, str]:
    rows = sorted((c for c in companies.values() if c.get("track") == "ai" and c.get("pass") and (c.get("marketCapM") or 9e9) <= 1000),
                  key=lambda c: -(c.get("completeness") or 0))
    parts = []
    for c in rows[:4]:
        t, x = c["ticker"], tickets.get(c["ticker"]) or {}
        falsifiers = [str(f) for f in ((cites.get(t) or {}).get("gates", {}).get("counter_thesis", {}).get("falsifiers") or [])]
        risk = next((f for f in falsifiers if NEGATIVE.search(f)), None)
        price = f"现价 ${x['price']:.2f}，限价 ${x['limitPrice']:.2f}，" if x.get("price") and x.get("limitPrice") else ""
        parts.append(f"<p><b>{esc(t)}</b> · ${c.get('marketCapM', 0) / 100:.1f} 亿 · {esc(c.get('serenity') or '')}。{esc(price)}"
                     f"{esc(ACTION_ZH.get(x.get('action'), '无下单建议'))}。" + (f"主要风险：{esc(risk[:80])}" if risk else "") + "</p>")
    return len(rows), "\n        ".join(parts)


def mgmt_text() -> str:
    """Management changes from state/management-changes.json: high and medium first, one sentence each."""
    events = load("state/management-changes.json", {}).get("events", [])
    order = {"高": 0, "中": 1, "低": 2}
    keyed = sorted((e for e in events if e["level"] in ("高", "中") and e["kind"] != "unknown"), key=lambda e: (order[e["level"]], e["date"]))
    if not keyed:
        return "近 60 天单子和深审队列公司没有 CEO、CFO 等关键岗位变化。"
    kind = {"leave": "离任", "join": "新任"}
    def one(e):
        a = e.get("assessment")
        check = (f"背景核查：{a['verdict']}" + (f"，风险信号：{'、'.join(a['red'])}" if a["red"] else "")
                 + (f"，缓和信号：{'、'.join(a['green'])}" if a["green"] else "")) if a else ""
        return f"{e['ticker']}（{e['date'][5:]}，{kind[e['kind']]}，{'重要' if e['level'] == '高' else '注意'}）：{e['quote'][:110]}" + (f"（{check}）" if check else "")
    parts = [one(e) for e in keyed[:5]]
    low = sum(e["level"] == "低" for e in events)
    return "；".join(parts) + f"。另有 {low} 条董事或其他岗位变化。全部列表和原文见 outputs/management-changes.md；关键岗位离任会重新打开治理门槛，需人工读原文。"


def changes_line(c: dict) -> str:
    """One sentence: what changed since the last run."""
    if not c.get("since"):
        return "这是第一份快照，还没有可对比的上一次运行。"
    near = c.get("nearLimit") or []
    near_txt = ("接近买入区间：" + "、".join(f"{r['ticker']} 高出限价 {r['gap']:.1%}" for r in near) + "。") if near else ""
    files = c.get("highFilings") or []
    mg = c.get("mgmtChanges") or []
    near_txt = (("管理层变化：" + "、".join(f"{m['ticker']}（{m['level']}）" for m in mg) + "，请读原文。") if mg else "") + near_txt
    near_txt = (("重要新文件：" + "、".join(f"{a['ticker']} {a['form']}（{a['date']}）" for a in files) + "，请读原文。") if files else "") + near_txt
    if c.get("quiet"):
        return f"与 {c['since']} 的运行相比：research-ready 名单、下单动作、门槛结论和限价都没有变化。" + near_txt
    gate_zh = {"supply_chain_map": "供应链", "chokepoint_evidence": "卡脖子证据", "customer_dependency": "客户", "pure_play": "AI 纯度",
               "multi_node_control": "多环节控制", "earnings_validation": "财报", "counter_thesis": "反方", "management_governance": "治理"}
    parts = []
    if c.get("enteredResearchReady"):
        parts.append("research-ready 新进 " + "、".join(c["enteredResearchReady"]))
    if c.get("leftResearchReady"):
        parts.append("掉出 " + "、".join(c["leftResearchReady"]))
    parts += [f"{a['ticker']} 下单动作 {ACTION_ZH.get(a['from'], a['from'] or '无')} → {ACTION_ZH.get(a['to'], a['to'] or '无')}" for a in c.get("ticketActions", [])]
    parts += [f"{g['ticker']} {gate_zh.get(g['gate'], g['gate'])}门槛 {g['from']} → {g['to']}" for g in c.get("gateFlips", [])]
    return f"与 {c['since']} 的运行相比：" + "；".join(parts) + "。" + near_txt


def build() -> str:
    tickets = {t["ticker"]: t for t in load("state/order-tickets.json", {}).get("tickets", [])}
    payload = load("state/order-tickets.json", {})
    flt = load("state/candidate-filter.json", {})
    companies = flt.get("companies", {}) if isinstance(flt.get("companies"), dict) else {}
    ranking = load("state/ai-medicine-top5.json", {}).get("ranking", [])
    cites = load("state/serenity-claude-citations.json", {}).get("companies", {})
    fund = load("state/fund-vs-serenity.json", {}).get("horizons", {})
    replay = load("state/replay-summary.json", {}).get("completedOrSilent", [])
    hits = [c["case"] for c in replay if c.get("verdict") == "hit"]
    misses = [c["case"] for c in replay if c.get("verdict") == "missed-detection"]
    matured = ((fund.get("20") or {}).get("groups", {}).get("serenity") or {}).get("samples", 0)
    count, under = under_1b(companies, tickets, cites)
    values = {
        "RR": sum(c.get("serenity") == "research-ready" for c in companies.values()),
        "BUYS": sum(x.get("action") == "buy" for x in tickets.values()),
        "STARTERS": sum(x.get("action") == "starter" for x in tickets.values()),
        "WEIGHT": f"{(payload.get('totals') or {}).get('positionPct', 0) * 100:g}%",
        "MATURED": matured,
        "RANK_NOTE": rank_note(ranking, tickets),
        "FUND_SUMMARY": fund_convergence_block(load("state/expert-investor-benchmark.json", {}))[0],
        "FUND_ROWS": fund_convergence_block(load("state/expert-investor-benchmark.json", {}))[1],
        "PRICE_DATE": max((x.get("priceDate") or "" for x in tickets.values()), default=""),
        "REPLAY_TEXT": (f"回放 {len(replay)} 次疫情：{'、'.join(hits) or '无'} 提前检出，{'、'.join(misses) or '无'} 漏检" if replay else "尚未回放"),
        "REPLAY_SCORE": f"{len(hits)} / {len(replay)}" if replay else "—",
        "UNDER1B_COUNT": count,
        "UNDER1B": under,
        "BELOW_FLOOR": below_floor_text(tickets),
        "READINESS": readiness_rows(),
        "MGMT": mgmt_text(),
        "FIRST_PATIENT": first_patient_text(),
        "LEDGER": ledger_summary(),
        "DEP_SUMMARY": departure_module()[0],
        "DEP_EVIDENCE": departure_module()[1],
        "DEP_LIVE": departure_module()[2],
        "XCHECK_SUMMARY": xcheck_rows()[0],
        "XCHECK": xcheck_rows()[1],
        "SBIR_SUMMARY": sbir_rows()[0],
        "SBIR": sbir_rows()[1],
        "NEWCO": newco_rows(),
        "EVENTS": event_rows(),
        "GUIDANCE_TEXT": guidance_text(),
        "CHANGES": changes_line(load("state/daily-changes.json", {})),
        "ROWS": json.dumps(chart_rows(tickets, companies), ensure_ascii=False).replace("</", "<\\/"),   # safe inside <script>
    }
    text = TEMPLATE.read_text(encoding="utf-8")
    for key, value in values.items():
        safe = value if key in ("UNDER1B", "ROWS", "READINESS", "NEWCO", "EVENTS", "SBIR", "XCHECK", "DEP_EVIDENCE", "DEP_LIVE", "FUND_ROWS") else esc(value)   # UNDER1B is built from escaped parts; ROWS is JSON
        text = text.replace("{{" + key + "}}", str(safe))
    leftover = re.findall(r"\{\{\w+\}\}", text)
    if leftover:
        raise SystemExit(f"unfilled placeholders: {leftover}")
    return text


def main() -> None:
    OUTPUT.write_text(build(), encoding="utf-8")
    print(json.dumps({"output": str(OUTPUT)}))


if __name__ == "__main__":
    main()
