import build_talk_page as tp


def test_section_cut_keeps_nested_sections():
    page = ('<main class="page"><section class="section" id="a"><h2 id="a-h">A</h2><section class="x">in</section>tail</section>'
            '<section class="section" id="b"><h2 id="b-h">B</h2></section></main>')
    s = tp.section(page, "a")
    assert s.startswith('<section class="section" id="a"') and s.endswith("tail</section>")
    assert tp.section(page, "missing") == ""
