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
