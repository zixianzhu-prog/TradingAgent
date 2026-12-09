import build_talk_page as tp


def test_sections_split_script_into_parts_with_qa_bullets():
    md = "# T\n\n> 注意事项\n\n## 开场（30 秒）\n\n第一段。\n\n## 备用：追问\n\n- **\"能买吗？\"** 先等。\n"
    head, parts = tp.sections(md)
    assert head == ["注意事项"]
    assert [p["title"] for p in parts] == ["开场（30 秒）", "备用：追问"]
    assert parts[0]["paras"] == ["第一段。"] and parts[1]["bullets"] == ['**"能买吗？"** 先等。']
    assert tp.inline("**粗体** & 其他") == "<b>粗体</b> &amp; 其他"
