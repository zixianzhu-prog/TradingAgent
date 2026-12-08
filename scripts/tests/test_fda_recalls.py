from datetime import date

import fda_recalls as fr
import invalidation_monitor as im


def test_firm_name_drops_legal_and_generic_tail():
    assert fr.firm_name("GE HealthCare Technologies Inc.") == "GE HealthCare"
    assert fr.firm_name("Tempus AI, Inc.") == "Tempus"
    assert fr.firm_name("RECURSION PHARMACEUTICALS, INC.") == "RECURSION"
    assert fr.firm_name("Caris Life Sciences, Inc.") == "Caris Life Sciences"


def test_recalls_parse_class_and_date():
    def opener(req):
        assert req.get_header("User-agent") == fr.AGENT
        if "device" in req.full_url:
            return {"results": [{"report_date": "20261105", "classification": "Class I", "status": "Ongoing", "recalling_firm": "Acme",
                                 "product_description": "Pump", "reason_for_recall": "Occlusion", "recall_number": "Z-1-2027"}]}
        return {"results": []}
    rows = fr.recalls("Acme", date(2026, 1, 1), date(2026, 12, 8), opener)
    assert rows[0]["level"] == "高" and rows[0]["date"] == "2026-11-05" and rows[0]["kind"] == "device"


def test_invalidation_extra_checks_flag_class_one_recall_and_departure():
    row = {"ticker": "AAA", "checks": [], "status": "未触发"}
    recalls = {"AAA": [{"level": "高", "date": "2026-11-20", "product": "Pump", "reason": "Occlusion", "url": "u"}]}
    mgmt = [{"ticker": "AAA", "kind": "leave", "date": "2026-11-01", "url": "v",
             "assessment": {"verdict": "需重点复核", "red": ["立即生效"], "green": []}}]
    out = im.extra_checks(row, date(2026, 12, 8), recalls, mgmt)
    assert out["status"] == "需人工" and {c["type"] for c in out["checks"]} == {"FDA 召回", "高管离任背景"}
