import management_changes as mc


def test_ceo_departure_is_high_and_segment_ceo_is_not():
    e = mc.events_from_text("On May 1, 2026, Jane Roe notified the Company that she will resign as Chief Executive Officer effective June 1.")
    assert e[0]["kind"] == "leave" and e[0]["level"] == "高"
    seg = mc.events_from_text("On October 22, 2026, Ann Lee notified the company that she will resign as President and CEO, Patient Care Solutions.")
    assert seg[0]["level"] == "低"


def test_award_terms_and_signatures_are_not_events():
    assert mc.events_from_text("If the Co-CEO's employment is terminated by the Company without cause prior to the end of a performance period, awards vest.") == []
    assert mc.events_from_text("By: /s/ Ben Taylor Ben Taylor Chief Financial Officer appointed.") == []


def test_one_leave_and_one_join_per_filing_and_interim_is_high():
    text = ("John Doe resigned as Chief Financial Officer on March 3, 2026. The Board appointed Mary Major as interim Chief Financial Officer. "
            "The Board also appointed Sam Poe as a director of the Company.")
    e = mc.events_from_text(text)
    assert sorted(x["kind"] for x in e) == ["join", "leave"]
    assert next(x for x in e if x["kind"] == "join")["level"] == "高"


def test_form3_officer_is_a_join_and_ten_percent_owner_is_not():
    xml = "<rptOwnerName>Smith Ann</rptOwnerName><isOfficer>1</isOfficer><officerTitle>Chief Financial Officer</officerTitle>"
    assert mc.form3_event(xml)["level"] == "中"
    assert mc.form3_event("<rptOwnerName>Fund LP</rptOwnerName><isTenPercentOwner>1</isTenPercentOwner>") is None


def test_segment_ceo_form3_is_low():
    xml = "<rptOwnerName>Sandy Neal</rptOwnerName><isOfficer>1</isOfficer><officerTitle>CEO, Patient Care Solutions</officerTitle>"
    assert mc.form3_event(xml)["level"] == "低"


def test_wording_checks_reason_timing_successor():
    w = mc.wording_checks("John Doe will retire as CFO effective March 31, 2027. The Board appointed Ann Lee to succeed him. "
                          "His decision is not the result of any disagreement with the Company.", "2026-11-01")
    assert w["reason"] == "退休" and w["timing"].startswith("提前") and w["successor"] == "已有继任安排" and w["disagreement"]
    w2 = mc.wording_checks("The Board terminated the CEO effective immediately and named Sam Roe interim CEO.", "2026-11-01")
    assert w2 == {"reason": "被解职", "timing": "立即生效", "successor": "临时接任"}
    assert "reason" not in mc.wording_checks("Hinge Health announced that the President will resign.", "2026-11-01") or \
        mc.wording_checks("Hinge Health announced that the President will resign.", "2026-11-01")["reason"] == "辞职"


def test_form4_codes_separate_planned_sales():
    assert mc.form4_codes("<transactionCode>S</transactionCode> 10b5-1 plan adopted") == ["S10b5"]
    assert mc.form4_codes("<transactionCode>S</transactionCode><transactionCode>P</transactionCode><transactionCode>M</transactionCode>") == ["S", "P"]


def test_assess_orderly_vs_serious():
    calm = {"wording": {"reason": "退休", "timing": "提前 90 天宣布", "successor": "已有继任安排"}, "nearby": [], "sells": 0}
    assert mc.assess({"level": "高"}, calm, [], 0)["verdict"] == "像有序交接"
    bad = {"wording": {"reason": "辞职", "timing": "立即生效", "successor": "临时接任"}, "person": "Jane Roe",
           "nearby": [{"date": "2026-11-02", "what": "重组或裁员", "bad": True}], "sells": 0}
    out = mc.assess({"level": "中"}, bad, [{"name": "Jane Roe", "founder": True}], 1)
    assert out["verdict"] == "需重点复核" and out["score"] == 5 and any(r.startswith("离任者是创始人") for r in out["red"])
    assert any("另有 1 人" in r for r in out["red"])
    assert mc.departing_name("On May 1, 2026, Jane Roe notified the Company that she will resign.") == "Jane Roe"


def test_form4_checkbox_wins_over_footnote_text():
    assert mc.form4_codes("<aff10b5One>1</aff10b5One><transactionCode>S</transactionCode>") == ["S10b5"]
    assert mc.form4_codes("<aff10b5One>false</aff10b5One><transactionCode>S</transactionCode> plan adopted under Rule 10b5-1 in 2024") == ["S"]


def test_points_and_tiers():
    calm = {"wording": {"reason": "退休", "timing": "提前 120 天宣布", "successor": "已有继任安排"}, "nearby": []}
    assert mc.assess({"level": "高"}, calm, [], 0)["tier"] == "低风险"
    mid = {"wording": {"reason": "辞职", "timing": "立即生效", "successor": "已有继任安排"},
           "nearby": [{"what": "发行或注册（可能融资）", "bad": True}]}
    out = mc.assess({"level": "高"}, mid, [], 0)
    assert (out["score"], out["tier"], out["verdict"]) == (1, "中风险", "需复核")
    severe = {"wording": {"reason": "辞职"}, "nearby": [{"what": "退市通知", "bad": True}]}
    assert mc.assess({"level": "高"}, severe, [], 0)["tier"] == "高风险"
    noted = {"wording": {"reason": "辞职", "disagreement": "公司称没有分歧"}, "nearby": []}
    assert mc.assess({"level": "高"}, noted, [], 0)["score"] == 1          # the boilerplate is not a calming signal
