import translate_page as tp


def test_numbers_are_placeholders_and_refilled_in_order():
    table = {"Q{n} {n} revenue grew {n}% to ${n}M.": "Q{n} {n} 收入增长 {n}% 至 ${n}M。"}
    html, missing = tp.translate("<p>Q3 2026 revenue grew 27% to $275.4M.</p>", table)
    assert html == "<p>Q3 2026 收入增长 27% 至 $275.4M。</p>" and not missing


def test_unknown_text_stays_english_and_entities_round_trip():
    table = {"AI drug discovery & protein design": "AI 药物研发与蛋白质设计"}
    html, missing = tp.translate("<td>AI drug discovery &amp; protein design</td><a href='x'>Some headline</a>", table)
    assert "<td>AI 药物研发与蛋白质设计</td>" in html
    assert "Some headline" in html and "link: Some headline" in missing


def test_style_blocks_and_mismatched_placeholders_are_left_alone():
    table = {"color": "颜色", "Top {n}": "前 {n} {n}"}
    html, _ = tp.translate("<style>.a{color:red}</style><p>Top 5</p>", table)
    assert "<style>.a{color:red}</style>" in html and "<p>Top 5</p>" in html


def test_indexed_placeholders_reorder_numbers():
    import translate_page as tp
    assert tp.fill("价格 ${n:1} 比基准 ${n:3} 高 {n:2}%", ["19.35", "481", "3.33"]) == "价格 $19.35 比基准 $3.33 高 481%"
    assert tp.fill("{n:1} {n:1}", ["1", "2"]) == ""


def test_piecewise_translates_sentences_and_lists_or_nothing():
    import translate_page as tp
    table = {"close review": "需重点复核", "successor named": "已有继任安排", "offsetting: announced {n} days ahead": "缓和信号：提前 {n} 天宣布",
             "chokepoint evidence": "卡脖子证据", "pure play": "AI 纯度"}
    assert tp.piecewise("close review. offsetting: announced 63 days ahead; successor named", table) == "需重点复核。缓和信号：提前 63 天宣布；已有继任安排。"
    assert tp.piecewise("chokepoint evidence, pure play", table) == "卡脖子证据、AI 纯度"
    assert tp.piecewise("chokepoint evidence, unknown thing", table) == ""


def test_toc_lists_section_headings_before_main():
    import translate_page as tp
    page = '<title>X</title><style>a{}</style><main class="page"><h2 id="a-h">第一节</h2><p>x</p><h2 id="b-h">第二 <em>节</em></h2></main>'
    out = tp.add_toc(page)
    assert out.startswith('<title>X</title>')
    assert out.index('<nav class="toc"') < out.index('<main class="page">')
    assert '<a href="#a-h">第一节</a>' in out and '<a href="#b-h">第二 节</a>' in out
    assert out.rstrip().endswith('</script>')
