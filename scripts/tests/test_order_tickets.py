from datetime import date

import order_tickets as ot

CTX = {"risk": {}, "small": {}, "events": {}, "departures": {}, "deals": {}, "watch": {}, "bull": {}}


def row(**kw):
    base = {"ticker": "X", "company": "X Inc", "rank": 1, "gateDecision": "research-ready", "serenityReviewed": True, "openEvents": [],
            "lowEvidence": False, "falsifiers": ["growth below 15%"], "serenityVerdict": {"tier": "standard"},
            "orderRange": {"price": 10.0, "upper": 12.0, "floor": 8.0, "status": "in-range", "gapToUpper": -0.17,
                           "impliedGrowth": 0.1, "baseGrowth": 0.12}}
    base.update(kw)
    return base


def test_in_range_standard_name_gets_standard_size_and_falsifiers():
    t = ot.ticket(row(), CTX, 100_000, date(2026, 11, 17))
    assert t["action"] == "buy" and t["positionPct"] == 0.05 and t["limitPrice"] == 12.0
    assert "growth below 15%" in t["invalidation"]


def test_micro_cap_halves_position_ceiling_and_scale_target():
    t = ot.ticket(row(microCap=True), CTX, 100_000, date(2026, 11, 17))
    assert t["microCap"] and t["positionPct"] == 0.05
    assert "up to 5%" in t["scalePlan"]
    assert any("maximum position halved" in s for s in t["sizeAdjustments"])
    inferred = ot.ticket(row(), {**CTX, "small": {"X": {"marketCapM": 200}}}, 100_000, date(2026, 11, 17))
    assert inferred["microCap"] and "up to 5%" in inferred["scalePlan"]


def test_wait_when_above_range_or_evidence_pending_and_avoid_on_reject():
    above = row(orderRange={"price": 15.0, "upper": 12.0, "floor": 8.0, "status": "above", "gapToUpper": 0.25,
                            "impliedGrowth": 0.2, "baseGrowth": 0.12})
    assert ot.ticket(above, CTX, 100_000, date(2026, 11, 17))["positionPct"] == 0
    assert ot.ticket(row(lowEvidence=True), CTX, 100_000, date(2026, 11, 17))["action"] == "wait"
    watch = ot.ticket(row(gateDecision="watch"), CTX, 100_000, date(2026, 11, 17))
    assert watch["action"] == "starter" and 0 < watch["positionPct"] <= ot.STARTER
    unreviewed = ot.ticket(row(gateDecision="watch", serenityReviewed=False), CTX, 100_000, date(2026, 11, 17))
    assert unreviewed["action"] == "wait" and unreviewed["positionPct"] == 0
    assert ot.ticket(row(gateDecision="reject"), CTX, 100_000, date(2026, 11, 17))["action"] == "avoid"


def test_risk_caps_halve_on_drawdown_and_cap_short_runway_and_liquidity():
    ctx = {**CTX, "risk": {"X": {"worstDay": -0.3, "advUsd": 50e6, "price": 10.0}}}
    assert ot.ticket(row(), ctx, 100_000, date(2026, 11, 17))["positionPct"] == 0.025
    ctx = {**CTX, "small": {"X": {"marketCapM": 400, "runwayMonths": 6}}}
    assert ot.ticket(row(), ctx, 100_000, date(2026, 11, 17))["positionPct"] == 0.01
    ctx = {**CTX, "risk": {"X": {"worstDay": -0.05, "advUsd": 100_000, "price": 10.0}}}
    assert ot.ticket(row(), ctx, 100_000, date(2026, 11, 17))["positionPct"] == 0.02   # 2% of $100K a day = $2K


def test_slowing_growth_turns_a_price_buy_into_wait():
    ctx = {**CTX, "trends": {"X": {"fiscalEnd": "2025-12-31", "growth": 0.10, "previousGrowth": 0.20, "slowing": True}}}
    t = ot.ticket(row(), ctx, 100_000, date(2026, 11, 17))
    assert t["action"] == "wait" and any("slowed" in r for r in t["reasons"])
    ctx["trends"]["X"]["slowing"] = False
    assert ot.ticket(row(), ctx, 100_000, date(2026, 11, 17))["action"] == "buy"


def test_small_cap_rows_need_memo_and_usable_rnpv(tmp_path, monkeypatch):
    import json
    (tmp_path / "state").mkdir()
    w = lambda name, obj: (tmp_path / "state" / name).write_text(json.dumps(obj))
    w("rnpv-valuations.json", {"companies": [
        {"ticker": "IRD", "rangeUsable": True, "phase": 3, "impliedPeakSalesM": 780, "orderRange": {"price": 3.9, "upper": 6.9, "floor": 2.2, "status": "in-range"}},
        {"ticker": "HURA", "rangeUsable": False, "phase": 3, "impliedPeakSalesM": 271, "orderRange": {"price": 1.4, "upper": 3.1, "floor": 0.4, "status": "in-range"}},
        {"ticker": "SGMT", "rangeUsable": True, "phase": 3, "impliedPeakSalesM": 318, "orderRange": {"price": 10, "upper": 8.5, "floor": 6, "status": "above"}}]})
    w("serenity-review-status.json", {"companies": {"IRD": {"claudeMemo": "citation-checked"}, "HURA": {"claudeMemo": "citation-checked"}}})
    w("serenity-auto-assessments.json", {"companies": [{"ticker": "IRD", "review_path": "state/serenity-reviews/IRD-claude-x.json"},
                                                        {"ticker": "HURA", "review_path": "state/serenity-reviews/HURA-claude-x.json"},
                                                        {"ticker": "SGMT", "review_path": "state/serenity-reviews/SGMT-claudecli-x.json"}]})
    w("serenity-gate-results.json", {"companies": [{"ticker": "IRD", "decision": "watch", "substantiatedScore": 52}]})
    w("serenity-claude-verdicts.json", {"companies": [{"ticker": "IRD", "tier": "starter until X"}]})
    w("small-cap-stage.json", {"companies": [{"ticker": t, "company": t} for t in ("IRD", "HURA", "SGMT")]})
    monkeypatch.setattr(ot, "ROOT", tmp_path)
    monkeypatch.setattr(ot, "SMALL_CAPS", tmp_path / "state/small-cap-stage.json")
    monkeypatch.setattr(ot, "EVENTS", tmp_path / "state/none.json")
    rows = ot.small_cap_rows(set())
    assert [r["ticker"] for r in rows] == ["IRD"]  # HURA range unusable, SGMT has no Claude memo
    t = ot.ticket(rows[0], {**CTX, "small": {"IRD": {"marketCapM": 380}}}, 100_000, date(2026, 11, 23))
    assert t["action"] == "starter" and 0 < t["positionPct"] <= ot.STARTER


def test_rnpv_range_above_gives_wait_with_peak_sales_reason():
    r = row(orderRange={"price": 4.0, "upper": 2.4, "floor": 0.7, "status": "above", "gapToUpper": 0.64, "method": "rNPV"},
            rnpv={"impliedPeakSalesM": 2162, "platform": False})
    t = ot.ticket(r, CTX, 100_000, date(2026, 11, 23))
    assert t["action"] == "wait" and "rNPV base value" in t["reasons"][0]


def test_deep_discount_waits():
    r = row(orderRange={"price": 10.0, "upper": 20.0, "floor": 15.0, "status": "below-floor", "gapToUpper": -0.5,
                        "impliedGrowth": 0.02, "baseGrowth": 0.30})
    t = ot.ticket(r, CTX, 100_000, date(2026, 11, 23))
    assert t["action"] == "wait" and t["reasons"][-1].startswith("Deep discount")


def test_flip_points_state_the_room_left():
    pts = ot.flip_points({"price": 50.0, "upper": 62.5, "impliedGrowth": 0.10, "baseGrowth": 0.12}, None)
    assert "2.0 points" in pts[0] and "20%" in pts[1]
    assert "1,000M" in ot.flip_points({"price": 4, "upper": 3, "method": "rNPV"}, {"impliedPeakSalesM": 1000})[0]


def test_patent_liens_keep_latest_date_per_lender():
    from order_tickets import patent_liens
    u = {"companies": [{"ticker": "IRD", "securityInterests": [
        {"assignee": "OPCM SA LLC", "recordedAt": "2026-04-21T00:00:00"}, {"assignee": "OPCM SA LLC", "recordedAt": "2025-01-01"}]},
        {"ticker": "ALEC", "securityInterests": []}]}
    assert patent_liens(u) == {"IRD": [("OPCM SA LLC", "2026-04-21")]}


def test_heavy_dilution_is_flagged_without_changing_size():
    ctx = {**CTX, "small": {"X": {"marketCapM": 400}}, "raises": {"X": {"totalUsdM": 200}}}
    t = ot.ticket(row(), ctx, 100_000, date(2026, 11, 17))
    assert any("50% of today's market value" in a for a in t["sizeAdjustments"])
    base = ot.ticket(row(), {**CTX, "small": {"X": {"marketCapM": 400}}}, 100_000, date(2026, 11, 17))
    assert t["positionPct"] == base["positionPct"]
    ctx["raises"]["X"]["totalUsdM"] = 40
    assert not any("new shares" in a for a in ot.ticket(row(), ctx, 100_000, date(2026, 11, 17))["sizeAdjustments"])


def test_heavy_fda_rejection_turns_ticket_to_wait_light_is_a_note():
    ctx = {**CTX, "crls": {"X": [{"issued": "2026-10-01", "severity": "heavy", "drug": "D1", "quote": "conduct a new trial"}]}}
    t = ot.ticket(row(), ctx, 100_000, date(2026, 11, 17))
    assert t["action"] == "wait" and any("new trial" in r for r in t["reasons"])
    ctx = {**CTX, "crls": {"X": [{"issued": "2026-10-01", "severity": "light", "drug": "D1", "quote": None}]}}
    t = ot.ticket(row(), ctx, 100_000, date(2026, 11, 17))
    assert t["action"] == "buy" and any("FDA rejection letter 2026-10-01 (light)" in i for i in t["invalidation"])


def test_recent_crls_window():
    crl = {"rows": [{"listed": {"ticker": "A"}, "issued": "2026-01-01", "severity": "heavy", "drug": "x"},
                    {"listed": {"ticker": "B"}, "issued": "2024-01-01", "severity": "heavy", "drug": "y"},
                    {"listed": None, "issued": "2026-05-01", "severity": "light"}]}
    assert list(ot.recent_crls(crl, date(2026, 11, 17))) == ["A"]


def test_refresh_range_uses_newer_price():
    import order_tickets as ot
    o = {"price": 57.42, "upper": 62.92, "floor": 45.44, "status": "in-range", "gapToUpper": -0.087}
    newer = ot.refresh_range(o, {"price": 64.0, "priceDate": "2026-11-24"}, "2026-11-23")
    assert newer["price"] == 64.0 and newer["status"] == "above" and newer["priceDate"] == "2026-11-24"
    same = ot.refresh_range(o, {"price": 64.0, "priceDate": "2026-11-23"}, "2026-11-23")
    assert same["price"] == 57.42 and same["priceDate"] == "2026-11-23"
    assert ot.refresh_range({}, {"price": 1, "priceDate": "2026-11-24"}, None) == {}


def test_platform_note_states_what_price_implies():
    import order_tickets as ot
    fin = {"shares": 600e6, "cash_and_securities_m": 750.0, "quarterly_revenue_m": 18.6, "quarterly_operating_cash_flow_m": -119.0}
    note = ot.platform_note(fin, 3.0)
    assert "$1,050M paid for the platform" in note and "14x annualized partner revenue" in note and "1.6 years" in note
    assert ot.platform_note({}, 3.0) is None


def test_queue_rows_bring_deep_review_companies_into_the_tickets(monkeypatch, tmp_path):
    import json
    import order_tickets as ot
    files = {
        "state/candidate-filter.json": {"deepReview": ["CARL", "TEM"], "companies": {"CARL": {"company": "Carlsmed"}}},
        "state/rnpv-valuations.json": {"companies": []},
        "state/serenity-review-status.json": {"companies": {"CARL": {"claudeMemo": "citation-checked"}}},
        "state/serenity-auto-assessments.json": {"companies": [{"ticker": "CARL", "review_path": "state/serenity-reviews/CARL-claude-x.json"}]},
        "state/serenity-gate-results.json": {"companies": [{"ticker": "CARL", "decision": "watch", "substantiatedScore": 80}]},
        "state/serenity-claude-verdicts.json": {"companies": []},
    }
    for rel, data in files.items():
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / rel).write_text(json.dumps(data))
    monkeypatch.setattr(ot, "ROOT", tmp_path)
    monkeypatch.setattr(ot, "EVENTS", tmp_path / "state/none.json")
    rows = ot.queue_rows({"TEM"}, {})   # TEM is already ranked; CARL has no scenario model here
    assert [r["ticker"] for r in rows] == ["CARL"]
    assert rows[0]["gateDecision"] == "watch" and rows[0]["serenityReviewed"] and rows[0]["orderRange"] is None


def test_net_cash_pipeline_value_follows_the_new_price():
    import order_tickets as ot
    o = {"price": 9.0, "upper": 6.76, "floor": 2.94, "status": "above", "method": "net cash", "gapToUpper": 0.331,
         "pipelineValueM": 191, "pipelineBurnYears": 1.2, "sharesM": 85.5, "burnPerYearM": 163.3}
    out = ot.refresh_range(o, {"price": 10.0, "priceDate": "2026-12-01"}, "2026-11-28")
    assert out["price"] == 10.0 and out["pipelineValueM"] == round((10.0 - 6.76) * 85.5)


def test_below_floor_market_context_and_recent_sources(tmp_path, monkeypatch):
    import sqlite3
    import pandas as pd
    dates = pd.date_range('2026-08-01', periods=70, freq='B')
    def series(last):
        return pd.Series([100.0] * 69 + [last], index=dates)
    prices = {'X': series(75), 'XBI': series(80), 'P': series(85)}
    market = ot.market_context('X', ['X', 'P'], prices)
    assert market['20']['assessment'] == '与板块同跌'
    assert abs(market['60']['peerMedianReturn'] + .15) < 1e-8
    prices['X'] = series(65)
    assert ot.market_context('X', ['X', 'P'], prices)['20']['assessment'] == '个股单独下跌'
    db = tmp_path / 'news.db'
    with sqlite3.connect(db) as conn:
        conn.execute('CREATE TABLE articles (title, url, published_at)')
        conn.executemany('INSERT INTO articles VALUES (?, ?, ?)', [('X Inc announces results', 'https://example.test', '2026-12-01'), ('unrelated text', 'https://example.test/2', '2026-12-01')])
    news, status = ot.recent_company_news('X Inc', 'X', date(2026, 12, 7), db)
    assert status == 'ok' and len(news) == 1
    monkeypatch.setenv('SEC_USER_AGENT', 'test agent')
    monkeypatch.setattr(ot, 'read', lambda *args: {'0': {'ticker': 'X', 'cik_str': 123}})
    import beneficiary_mapper
    monkeypatch.setattr(beneficiary_mapper, 'http_json', lambda *args: {'filings': {'recent': {'form': ['8-K'], 'filingDate': ['2026-12-01'], 'accessionNumber': ['0001-26-000001'], 'primaryDocument': ['doc.htm'], 'items': ['2.02, 9.01']}}})
    filings, status = ot.recent_8k('X', date(2026, 12, 7))
    assert status == 'ok' and filings[0]['items'] == '2.02, 9.01' and filings[0]['url'].endswith('/doc.htm')
    assert '近45天' in ot.context_summary({'market': market, 'filings': filings, 'news': news, 'filingsStatus': 'ok', 'newsStatus': 'ok'})


def test_guidance_direction_from_release_wording():
    import order_tickets as o
    headline = ("EX-99.1 Exhibit 99.1 Acme Reports Third Quarter Results and Increases 2026 Revenue Guidance. "
                "Acme now expects full year 2026 revenue in the range of $1.04 to $1.05 billion and reaffirms its volume guidance.")
    g = o.guidance_from_text(headline)
    assert g["direction"] == "raised" and "Exhibit" not in g["quote"]
    assert o.guidance_from_text("We are narrowing our 2026 full year revenue growth range to 2% to 3%.")["direction"] == "narrowed"
    assert o.guidance_from_text("Acme raises sales targets. Acme lowers its full-year outlook to $10 million.")["direction"] == "lowered"
    assert o.guidance_from_text("This press release contains forward-looking statements regarding our guidance, which may increase.") is None
    assert o.guidance_from_text("Revenue increased 27% over the prior year period.") is None


def test_next_earnings_falls_back_to_calendar_estimate():
    import order_tickets as o
    from datetime import date
    watch = {"companies": [{"ticker": "AAA", "events": [{"type": "earnings", "date": "2027-01-10"}]}]}
    assert o.next_earnings("AAA", watch, date(2026, 12, 7), {"AAA": "2027-02-01"}) == "2027-01-10"
    assert o.next_earnings("BBB", watch, date(2026, 12, 7), {"BBB": "2027-02-23"}) == "2027-02-23"
    assert o.next_earnings("CCC", watch, date(2026, 12, 7), {"CCC": "2026-11-01"}) is None


def test_chase_warning_on_raised_guidance_run_up(monkeypatch):
    import order_tickets as o
    import pandas as pd
    from datetime import date
    idx = pd.date_range("2026-10-01", periods=30, freq="B")
    prices = {"AAA": pd.Series([10.0] * 15 + [12.5] * 15, index=idx), "XBI": pd.Series([100.0] * 30, index=idx)}
    monkeypatch.setenv("SEC_USER_AGENT", "test")
    monkeypatch.setattr(o, "recent_8k", lambda t, d: ([{"items": "2.02", "date": "2026-11-01", "title": "8-K", "url": "u/x.htm"}], "ok"))
    monkeypatch.setattr(o, "earnings_guidance", lambda f: {"direction": "raised", "quote": "raises", "date": "2026-11-01", "url": "u"})
    tickets = [{"ticker": "AAA", "action": "wait"}, {"ticker": "BBB", "action": "starter"}]
    o.chase_check(tickets, date(2026, 11, 12), prices)
    assert tickets[0]["chaseWarning"]["move20"] == 0.25 and "chaseWarning" not in tickets[1]


def test_guidance_direction_ignores_words_that_are_not_about_guidance():
    import order_tickets as o
    g = lambda t: (o.guidance_from_text(t) or {}).get("direction")
    assert g("Despite the challenges, we delivered revenues within the lower end of our guidance.") is None
    assert g("Raising 2024 Total Revenue Growth Guidance to 30%-32% at CER. Reducing non-GAAP Operating Expense Guidance to $340M to $350M.") == "raised"
    assert g("Full year 2024 R&D expense guidance range lowered to $210 to $230 million.") is None
    assert g("Raises 2021 guidance range for revenue growth to 8.5% to 9.75%. Lowers 2021 guidance range for GAAP diluted EPS.") == "raised"
    assert g("For 2021, we are lowering our constant currency revenue guidance range and raising the adjusted EPS guidance range.") == "lowered"
    assert g("Artivion is raising the lower end of its revenue guidance and now expects growth of 9% to 11%.") == "raised"
    assert g("Lowered fiscal year 2024 Core Illumina revenue guidance to decline about 3%.") == "lowered"
    assert g("Significantly lowered Adjusted EBITDA loss by 21% versus the same quarter last year, as cost reduction initiatives achieved desired outcomes Full Year 2024 Financial Guidance") is None


def test_guidance_direction_cases_from_codex_t40_t42():
    import order_tickets as o
    g = lambda t: (o.guidance_from_text(t) or {}).get("direction")
    assert g("We did not lower our full-year revenue guidance.") is None
    assert g("We raised our quarterly revenue guidance.") is None
    assert g("Company raises full-year base revenue guidance, enabling investments while absorbing lower COVID-only diagnostic testing revenue.") == "raised"
    assert g("This guidance takes into account the impact of market challenges that we are facing and reduced DTC marketing spend from earlier this year.") is None
    assert g("We are reducing our original net cash spend guidance of $220-250 million down to a lower range of $190-220 million.") is None
    assert g("We are maintaining our full-year outlook of $35-38 million of revenue while lowering our free cash outflow outlook.") in (None, "reaffirmed")
    assert g("Although we anticipated increased salaries, benefits, and wages in our initial guidance, the labor market has been more challenging.") is None
    assert g("Pulmonx is updating its full year 2021 revenue guidance to be in the range of $49 to $51 million, which represents 50% growth. "
             "This compares to prior 2021 revenue guidance of $48 to $50 million.") == "raised"
    assert g("Updating 2024 Guidance Drive full year 2024 revenues between $235 to $245 million (previously $220-230 million)") == "raised"
    assert g("Revenue guidance range narrowed and lowered to $6.15 billion to $6.25 billion.") == "lowered"


def test_guidance_direction_cases_from_codex_t43():
    import order_tickets as o
    g = lambda t: (o.guidance_from_text(t) or {}).get("direction")
    assert g("The company has elected to withdraw its guidance at this time.") == "withdrawn"
    assert g("The company raised $0.5 million under its ATM and continues to expect full year revenue guidance of $10 million.") != "raised"
    assert g("We reduced our total leverage ratio to 3.0x and our outlook for adjusted EBITDA is unchanged.") != "lowered"
    assert g("What are you assuming at the lower and upper end of your guidance?") is None
    assert g("Raises full-year 2026 revenue guidance to $78 million to $80 million.") == "raised"


def test_small_cap_net_cash_row_without_peak_sales(tmp_path, monkeypatch):
    import json
    (tmp_path / "state").mkdir()
    w = lambda name, obj: (tmp_path / "state" / name).write_text(json.dumps(obj))
    w("rnpv-valuations.json", {"companies": [{"ticker": "IAM", "rangeUsable": True, "netCashOnly": True, "platform": True, "phase": None,
                                              "orderRange": {"price": 17.9, "upper": 3.58, "floor": 1.2, "status": "above", "gapToUpper": 4.0, "method": "net cash"}}]})
    w("serenity-review-status.json", {"companies": {"IAM": {"claudeMemo": "citation-checked"}}})
    w("serenity-auto-assessments.json", {"companies": [{"ticker": "IAM", "review_path": "state/serenity-reviews/IAM-claude-x.json"}]})
    w("serenity-gate-results.json", {"companies": []})
    w("serenity-claude-verdicts.json", {"companies": []})
    w("small-cap-stage.json", {"companies": [{"ticker": "IAM", "company": "Iambic"}]})
    monkeypatch.setattr(ot, "ROOT", tmp_path)
    monkeypatch.setattr(ot, "SMALL_CAPS", tmp_path / "state/small-cap-stage.json")
    monkeypatch.setattr(ot, "EVENTS", tmp_path / "state/none.json")
    rows = ot.small_cap_rows(set())
    assert [r["ticker"] for r in rows] == ["IAM"] and rows[0]["rnpv"]["impliedPeakSalesM"] is None
    t = ot.ticket(rows[0], {**CTX, "small": {"IAM": {"marketCapM": 877}}}, 100_000, date(2026, 12, 30))
    assert t["action"] == "wait" and t["limitPrice"] == 3.58
