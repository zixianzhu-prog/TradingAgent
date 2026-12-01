import claude_customer_review as ccr


def test_rubric_applied_mechanically():
    assert ccr.serenity_status(1, 0)[0] == "pass"
    assert ccr.serenity_status(0, 2)[0] == "partial"   # partnership alone
    assert ccr.serenity_status(0, 0)[0] == "unknown"


def test_to_gate_verifies_quotes_and_keeps_risks_out_of_grade(monkeypatch):
    text = "Ceribell is used in over 500 hospitals. Our top three customers accounted for 30% of revenue. We partner with Xylo Health on stroke care."
    monkeypatch.setattr(ccr.pcr, "filing_text", lambda url, allow_fetch=True: text)
    passages = [{"id": "cu_1", "url": "https://www.sec.gov/10k.htm", "title": "10-K", "text": text}]
    answer = {"adoption": [{"id": "cu_1", "quote": "Ceribell is used in over 500 hospitals", "kind": "site_count"},
                           {"id": "cu_1", "quote": "invented 900 hospitals", "kind": "site_count"}],
              "partnership": [{"id": "cu_1", "quote": "We partner with Xylo Health on stroke care"}],
              "otherRisks": [{"id": "cu_1", "quote": "Our top three customers accounted for 30% of revenue", "note": "客户集中"}],
              "reason": "r"}
    gate, dropped = ccr.to_gate(answer, passages)
    assert gate["status"] == "pass" and dropped == 1 and gate["counter"] == [] and gate["missing"] == []
    assert gate["otherRisks"][0]["note"] == "客户集中"
    only_partner = {**answer, "adoption": []}
    assert ccr.to_gate(only_partner, passages)[0]["status"] == "partial"


def test_short_quotes_are_dropped_before_import(monkeypatch):
    text = "CEO and Chairman of the company since 2015."
    monkeypatch.setattr(ccr.pcr, "filing_text", lambda url, allow_fetch=True: text)
    passages = [{"id": "cu_1", "url": "https://www.sec.gov/f4.xml", "title": "4", "text": text}]
    gate, dropped = ccr.to_gate({"adoption": [{"id": "cu_1", "quote": "CEO and Chairman", "kind": "site_count"}],
                                 "partnership": [], "otherRisks": [], "reason": "r"}, passages)
    assert dropped == 1 and gate["support"] == []


def test_customer_adoption_quote_is_carried_while_the_filing_is_current(monkeypatch):
    import claude_customer_review as ccr2
    text = "Our tests are ordered by more than 7,000 oncologists at over 2,000 hospitals in the United States."
    monkeypatch.setattr(ccr2.pcr, "filing_text", lambda url, allow_fetch=True: text)
    prev = {"adoption": [{"url": "10k", "quote": "Our tests are ordered by more than 7,000 oncologists"}], "partnership": []}
    new = {"status": "unknown", "reason": "按 Serenity 规则：一手文件中未找到客户采用或使用的披露。x", "adoption": [], "partnership": [], "support": []}
    out = ccr2.carry_customer(new, prev, {"10k"})
    assert out["status"] == "pass" and "沿用" in out["reason"]
    assert ccr2.carry_customer(new, prev, {"another-10k"})["status"] == "unknown"
