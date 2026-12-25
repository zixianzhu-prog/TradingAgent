import gate_reliability as gr


def test_kappa_and_compare():
    assert gr.kappa([("a", "a"), ("b", "b")]) == 1.0
    rows = [{"first": {"decision": "research-ready", "gates": {"counter_thesis": {"status": "pass"}}},
             "second": {"decision": "watch", "gates": {"counter_thesis": {"status": "partial"}}}},
            {"first": {"decision": "watch", "gates": {}}, "second": {"decision": "watch", "gates": {}}}]
    c = gr.compare(rows)
    assert c["n"] == 2 and c["agree"] == 0.5 and c["readyOut"] == 1 and c["readyIn"] == 0
    assert c["gates"]["counter_thesis"]["agree"] == 0.0


def test_sample_is_fixed_and_stratified():
    snaps = [{"as_of": f"2020-0{i}-30", "companies": [{"ticker": f"T{i}{j}", "gates": {"decision": d}}
             for j, d in enumerate(["research-ready", "watch", "reject", "watch"])]} for i in range(1, 7)]
    a, b = gr.sample(snaps, n=8), gr.sample(snaps, n=8)
    assert [(x, c["ticker"]) for x, c in a] == [(x, c["ticker"]) for x, c in b]
    assert sum(c["gates"]["decision"] == "watch" for _, c in a) == 4
