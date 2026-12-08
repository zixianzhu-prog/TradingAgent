import nih_sbir as ns


def row(appl, org, code, amount, pi="SMITH, JOHN A", year=2026):
    return {"appl_id": appl, "organization": {"org_name": org, "org_state": "CA"}, "activity_code": code, "award_amount": amount,
            "fiscal_year": year, "contact_pi_name": pi, "project_title": f"Project {appl}", "agency_ic_admin": {"abbreviation": "NCI"}}


def test_fetch_pages_and_dedupes_across_terms():
    calls = []
    def opener(req):
        calls.append(req)
        return {"results": [row(1, "Acme AI Inc", "R44", 100)], "meta": {"total": 1}}
    rows = ns.fetch([2026], opener)
    assert len(rows) == 1 and len(calls) == len(ns.TERMS)
    assert calls[0].get_header("User-agent") == ns.AGENT        # never the SEC contact


def test_group_counts_phases_and_join_matches_form_d_and_people():
    comps = ns.group([row(1, "Acme AI Inc", "R44", 100), row(2, "Acme AI Inc", "R43", 50), row(3, "Beta Labs LLC", "R43", 70)])
    assert comps[0]["company"] == "Acme AI Inc" and (comps[0]["phase2"], comps[0]["phase1"], comps[0]["total"]) == (1, 1, 150.0)
    people = {"TEM": {"people": [{"name": "John A. Smith", "title": "CSO"}]}}
    ns.join(comps, [{"company": "ACME AI, INC.", "sold": 2e6, "url": "u"}], people, {"beta"})
    assert comps[0]["formD"]["sold"] == 2e6 and comps[0]["trackedPeople"][0]["ticker"] == "TEM"
    assert ns.pi_key("SMITH, JOHN A") == ns.pi_key("John A. Smith") == "john smith"
