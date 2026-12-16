import build_peter_brief as bpb


def test_rank_note_explains_why_the_top_name_is_not_a_buy():
    ranking = [{"ticker": "CAI"}]
    below = {"CAI": {"action": "starter", "reasons": ["Price $18 is below the safety floor $23.38: cheaper than the bear case"]}}
    above = {"CAI": {"action": "wait", "price": 40.0, "limitPrice": 32.0, "reasons": ["Price $40 is 25% above $32"]}}
    assert "熊市底价" in bpb.rank_note(ranking, below)
    assert "高 25%" in bpb.rank_note(ranking, above)
    assert "模拟买入" in bpb.rank_note(ranking, {"CAI": {"action": "buy"}})


def test_chart_rows_order_and_skip_names_without_a_range():
    tickets = {"A": {"action": "wait", "price": 12, "limitPrice": 10, "safetyFloor": 6},
               "B": {"action": "buy", "price": 9, "limitPrice": 10, "safetyFloor": 7, "positionPct": 0.01},
               "C": {"action": "wait", "price": 5, "limitPrice": None}}
    companies = {"A": {"serenity": "research-ready", "company": "Aco"}, "C": {"serenity": "research-ready"}}
    rows = bpb.chart_rows(tickets, companies)
    assert [r["t"] for r in rows] == ["B", "A"] and rows[0]["w"] == "1%"


def test_fund_convergence_block_keeps_overlap_separate_from_ranking():
    data = {"topChoiceConvergence": {"summary": {"rankedResearchReady": 2, "withAnySpecialist": 1,
                                                   "withPriorityFund": 1},
            "choices": [{"rank": 1, "ticker": "AAA", "action": "buy",
                         "convergenceLevel": "priority-fund-overlap",
                         "fundMatches": [{"expert": "RA Capital", "sourceUrl": "https://sec.gov/a"}]},
                        {"rank": 2, "ticker": "BBB", "action": "wait",
                         "convergenceLevel": "independent-agent-only", "fundMatches": []}]}}
    summary, rows = bpb.fund_convergence_block(data)
    assert "2 家" in summary and "1 家与预先选定" in summary
    assert "RA Capital" in rows and "顶级基金独立印证" in rows and "暂无基金重合" in rows
