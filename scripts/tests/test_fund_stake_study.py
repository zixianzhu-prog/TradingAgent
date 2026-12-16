import fund_stake_study as fs
from fund_stake_study import events, events_by_fund, pairs


def test_pairs_match_filer_and_subject_by_accession_and_skip_amendments():
    lines = [
        "1224962|PERCEPTIVE ADVISORS LLC|SC 13D|2023-02-02|edgar/data/1224962/0001193125-23-022824.txt",
        "1300699|Athenex, Inc.|SC 13D|2023-02-02|edgar/data/1300699/0001193125-23-022824.txt",
        "1000097|KINGDON CAPITAL|SC 13G|2023-01-25|edgar/data/1000097/0000919574-23-000469.txt",
        "1300699|Athenex, Inc.|SC 13G|2023-01-25|edgar/data/1300699/0000919574-23-000469.txt",
        "1224962|PERCEPTIVE ADVISORS LLC|SC 13D/A|2023-03-02|edgar/data/1224962/0001193125-23-099999.txt",
        "1300699|Athenex, Inc.|SC 13D/A|2023-03-02|edgar/data/1300699/0001193125-23-099999.txt",
    ]
    got = sorted(pairs(lines, {"1300699"}), key=lambda r: r["filed"])
    assert [(r["filer"], r["specialist"]) for r in got] == [("KINGDON CAPITAL", None), ("PERCEPTIVE ADVISORS LLC", "Perceptive")]


def test_events_one_per_company_and_group_within_30_days():
    rows = [{"cik": "1", "filed": "2023-01-01", "form": "SC 13G", "filer": "A", "specialist": "RA Capital", "accession": "a"},
            {"cik": "1", "filed": "2023-01-10", "form": "SC 13D", "filer": "B", "specialist": "Perceptive", "accession": "b"},
            {"cik": "1", "filed": "2023-01-12", "form": "SC 13G", "filer": "C", "specialist": None, "accession": "c"}]
    e = events(rows)
    assert [(x["group"], x["kind"]) for x in e] == [("specialist fund", "13G"), ("other institution", "13G")]


def test_individual_fund_events_do_not_collapse_different_specialists():
    rows = [{"cik": "1", "filed": "2023-01-01", "form": "SC 13G", "filer": "A", "specialist": "RA Capital", "accession": "a"},
            {"cik": "1", "filed": "2023-01-10", "form": "SC 13D", "filer": "B", "specialist": "Perceptive", "accession": "b"},
            {"cik": "1", "filed": "2023-01-20", "form": "SC 13G", "filer": "A", "specialist": "RA Capital", "accession": "c"}]
    got = events_by_fund(rows)
    assert sorted((row["specialist"], row["accession"]) for row in got) == [("Perceptive", "b"), ("RA Capital", "a")]


def test_study_by_fund_preserves_name_and_event_details(monkeypatch):
    monkeypatch.setattr(fs.ibs, "forward", lambda stock, bench, day, sessions: 0.2 if sessions == 126 else 0.1)
    rows = [{"cik": "1", "filed": "2023-01-01", "kind": "13G", "specialist": "RA Capital", "accession": "a"},
            {"cik": "2", "filed": "2023-02-01", "kind": "13G", "specialist": "Perceptive", "accession": "b"}]
    funds, details = fs.study_by_fund(rows, {"XBI": [("2023-01-01", 10)], "AAA": [("2023-01-01", 10)],
                                                "BBB": [("2023-01-01", 10)]}, {"1": "AAA", "2": "BBB"})
    assert funds["RA Capital"]["6m"]["n"] == 1
    assert details[0]["fund"] == "RA Capital" and details[0]["ticker"] == "AAA"
