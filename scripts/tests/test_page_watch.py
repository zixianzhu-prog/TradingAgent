import page_watch as pw


def test_extraction_excludes_chrome():
    assert pw.sentences('<nav>Menu</nav><main><h2>Jane Doe</h2><p>Chief Executive Officer.</p><script>bad</script><footer>footer</footer></main>') == ['Jane Doe', 'Chief Executive Officer.']


def test_person_removed():
    old = ['Jane Doe', 'Chief Executive Officer', 'Team overview', 'Our mission', 'Our values']
    result = pw.compare(old, old[1:], 'leadership')
    assert result['status'] == 'changed' and result['removed'] == ['Jane Doe']


def test_pipeline_phase_change():
    old = ['ABC-123 Phase 1', 'Project B preclinical', 'Our pipeline', 'Our mission']
    result = pw.compare(old, ['ABC-123 Phase 2'] + old[1:], 'pipeline')
    assert result['added'][0] == 'ABC-123 Phase 2'
    assert result['removed'][0] == 'ABC-123 Phase 1'
    assert pw.GATES['pipeline'] == ['counter_thesis', 'earnings_validation']


def test_redesign_not_event():
    result = pw.compare(['old one', 'old two'], ['new one', 'new two'], 'leadership')
    assert result['status'] == 'redesign' and not result['added'] and not result['removed']


def test_first_run_and_failure_preserves_snapshot(tmp_path):
    watch = {'companies': [{'ticker': 'TEST', 'pages': [{'type': 'leadership', 'url': 'https://example.org'}]}]}
    first = pw.run(watch, tmp_path, lambda _: '<main><p>Jane Doe, CEO.</p></main>')
    assert first[0]['status'] == 'baseline' and not first[0]['added']
    files = list(tmp_path.iterdir())
    before = files[0].read_text()
    failed = pw.run(watch, tmp_path, lambda _: '<script>empty</script>')
    assert failed[0]['status'] == 'error' and files[0].read_text() == before
    assert pw.run(watch, tmp_path, lambda _: '<p>Jane Doe, CEO.</p>')[0]['status'] == 'unchanged'
