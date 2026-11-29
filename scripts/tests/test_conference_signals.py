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
    monkeypatch.setattr(cs, "company_names", lambda: {})
    out = cs.build(cs.date(2026, 11, 29), "agent x@y.z", fetch=fetch, text_of=lambda url: text, feed=lambda phrase: [])
    assert out["summary"]["events"] == 1 and out["events"][0]["ticker"] == "ABCL"
    ev = out["events"][0]
    assert ev["kind"] == "investor" and ev["presentation"] and ev["people"][0]["name"] == "Carl L. G. Hansen"


def test_newswire_needs_the_full_company_name_and_skips_meetings_already_in_an_8k():
    names = {"CAI": "Caris Life Sciences", "GENB": "Generate Biomedicines", "ABCL": "AbCellera Biologics"}
    def feed(phrase):
        if phrase != "J.P. Morgan Healthcare Conference":
            return []
        return [{"title": "Caris Life Sciences to Present at the 45th Annual J.P. Morgan Healthcare Conference - PR Newswire",
                 "url": "https://example.com/caris", "published_at": "2026-12-02T13:00:00"},
                {"title": "Generate a plan for the J.P. Morgan Healthcare Conference - Fierce", "url": "u2", "published_at": "2026-12-01"},
                {"title": "AbCellera Biologics to present at the J.P. Morgan Healthcare Conference - GlobeNewswire", "url": "u3",
                 "published_at": "2026-12-01"}]
    rows = cs.newswire_events(names, {("ABCL", "J.P. Morgan Healthcare Conference")}, feed)
    assert [r["ticker"] for r in rows] == ["CAI"]          # GENB: only a common word; ABCL: already in an 8-K
    assert "not SEC-verified" in rows[0]["source"] and rows[0]["people"] == []


def test_headline_abbreviation_and_rfc822_date():
    names = {"SDGR": "Schrodinger"}
    feed = lambda q: [{"title": "Schrodinger to Present New Data at ASH 2026 - Business Wire", "url": "u",
                       "published_at": "Tue, 17 Nov 2026 13:00:00 GMT"}] if q == "ASH 2026" else []
    rows = cs.newswire_events({"SDGR": "Schrodinger"}, set(), feed)
    assert rows and rows[0]["conference"] == "ASH Annual Meeting" and rows[0]["filed"] == "2026-11-17"
