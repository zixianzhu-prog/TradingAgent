import daily_changes as dc


def test_compare_lists_every_kind_of_change():
    old = {"date": "2026-11-30", "researchReady": ["CBLL", "TEM"],
           "tickets": {"SDGR": {"action": "buy", "limit": 27.93}, "CAI": {"action": "starter", "limit": 33.12}},
           "gates": {"CBLL": {"supply_chain_map": {"status": "pass", "reason": "a"}}}}
    new = {"date": "2026-12-01", "researchReady": ["TEM", "GRAL"],
           "tickets": {"SDGR": {"action": "wait", "limit": 27.93}, "CAI": {"action": "starter", "limit": 29.0}},
           "gates": {"CBLL": {"supply_chain_map": {"status": "partial", "reason": "按 Serenity 规则：缺少上游"}}}}
    c = dc.compare(old, new)
    assert c["enteredResearchReady"] == ["GRAL"] and c["leftResearchReady"] == ["CBLL"]
    assert c["ticketActions"] == [{"ticker": "SDGR", "from": "buy", "to": "wait"}]
    assert c["limitMoves"][0]["ticker"] == "CAI" and c["gateFlips"][0]["to"] == "partial" and not c["quiet"]
    text = dc.render(c)
    assert "SDGR 下单动作：模拟买入 → 等待" in text and "CBLL 供应链门槛：pass → partial" in text


def test_identical_snapshots_are_quiet():
    s = {"date": "d", "researchReady": ["A"], "tickets": {"A": {"action": "buy", "limit": 10}}, "gates": {}}
    c = dc.compare(s, {**s, "date": "e"})
    assert c["quiet"] and "没有变化" in dc.render(c)


def test_near_limit_lists_waiting_names_within_twenty_percent():
    old = {"tickets": {"CBLL": {"action": "wait", "limit": 25.0, "price": 30.0}}}
    new = {"researchReady": ["CBLL"], "tickets": {
        "CBLL": {"action": "wait", "limit": 25.0, "price": 28.75},
        "RDNT": {"action": "wait", "limit": 50.0, "price": 57.0},
        "HTFL": {"action": "wait", "limit": 30.0, "price": 40.0},
        "SOPH": {"action": "buy", "limit": 8.0, "price": 8.5}}}
    rows = dc.near_limit(old, new)
    assert [r["ticker"] for r in rows] == ["RDNT", "CBLL"]
    assert rows[1]["gap"] == 0.15 and rows[1]["gapBefore"] == 0.2 and rows[1]["researchReady"]
    assert "CBLL（research-ready） 高出限价 15.0%" in dc.near_text(rows)


def test_high_filings_are_reported_once():
    import daily_changes as dc
    a = {"ticker": "AAA", "form": "8-K", "date": "2026-12-08", "label": "高管或董事变动", "url": "u", "accession": "1"}
    b = dict(a, accession="0", date="2026-12-01")
    old = {"date": "2026-12-07", "tickets": {}, "researchReady": []}
    new = {"date": "2026-12-08", "tickets": {}, "researchReady": [], "highFilings": [a, b]}
    assert dc.compare(old, new)["highFilings"] == [a]                 # old snapshot without the field: by date
    assert dc.compare(dict(new, date="2026-12-08"), new)["highFilings"] == []
    assert "AAA" in dc.render(dict(dc.compare(old, new), since="2026-12-07", today="2026-12-08"))
