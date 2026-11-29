import conference_signals as cs


def test_name_pattern_tolerates_middle_names_and_degrees():
    pat = cs.name_pattern("Carl L. G. Hansen")
    assert pat.search("Carl Hansen, Ph.D., Chief Executive Officer, will present")
    assert not pat.search("Carlos Hansen will present")
    assert cs.name_pattern("Madonna") is None


def test_build_keeps_covered_companies_and_names_key_people(monkeypatch):
    monkeypatch.setattr(cs, "covered", lambda: {"ABCL": [{"name": "Carl L. G. Hansen", "title": "Chief Executive Officer", "founder": True}]})
    hit = lambda t, cik: {"_id": "0001-26-000001:ex99.htm", "_source": {"display_names": [f"Acme  ({t})  (CIK {cik})"], "file_date": "2026-11-20"}}

    def fetch(url, agent):
        if "J.P.+Morgan" in url or "J.P. Morgan" in url:
            return {"hits": {"hits": [hit("ABCL", "0001703057"), hit("ZZZZ", "0000000001")], "total": {"value": 2}}}
        return {"hits": {"hits": [], "total": {"value": 0}}}

    text = ("AbCellera announced today that Carl Hansen, Ph.D., President and CEO, will present at the 45th Annual "
            "J.P. Morgan Healthcare Conference on January 12, 2027. A webcast will be available.")
    out = cs.build(cs.date(2026, 11, 29), "agent x@y.z", fetch=fetch, text_of=lambda url: text)
    assert out["summary"]["events"] == 1 and out["events"][0]["ticker"] == "ABCL"
    ev = out["events"][0]
    assert ev["kind"] == "investor" and ev["presentation"] and ev["people"][0]["name"] == "Carl L. G. Hansen"
