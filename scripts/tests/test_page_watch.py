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
    failed = pw.run(watch, tmp_path, lambda _: '<script>empty</script>', sleep=lambda _: None)
    assert failed[0]['status'] == 'error' and files[0].read_text() == before
    assert pw.run(watch, tmp_path, lambda _: '<p>Jane Doe, CEO.</p>')[0]['status'] == 'unchanged'



def test_retry_and_fallback(tmp_path):
    calls, waits = [], []
    def fetch(url):
        calls.append(url)
        if url == 'primary':
            raise ValueError('blocked')
        return '<p>Example content</p>'
    watch = {'companies': [{'ticker': 'T', 'pages': [{'type': 'pipeline', 'url': 'primary', 'fallback': 'backup'}]}]}
    result = pw.run(watch, tmp_path, fetch, sleep=waits.append)
    assert calls == ['primary'] * 3 + ['backup']
    assert waits == [1, 2] and result[0]['fetchedUrl'] == 'backup'


def test_three_consecutive_failure_days(tmp_path):
    from datetime import date
    watch = {'companies': [{'ticker': 'T', 'pages': [{'type': 'pipeline', 'url': 'primary'}]}]}
    def fail(_):
        raise ValueError('blocked')
    for day in (1, 2, 3):
        result = pw.run(watch, tmp_path, fail, sleep=lambda _: None, today=date(2026, 12, day))[0]
        assert result['consecutiveFailureDays'] == day
    assert result['needsReplacement']
    assert pw.run(watch, tmp_path, lambda _: '<p>Working page</p>', today=date(2026, 12, 3))[0]['status'] == 'baseline'


def test_filing_check_latest_and_unknown():
    filings = [('10-K', '2026-01-01', 'annual', 'IRAK4 mentioned'),
               ('10-Q', '2026-11-04', 'quarterly', 'Other programs')]
    check = pw.check_change('IRAK4 Scaffolding Inhibitor', 'removed', 'pipeline', filings)
    assert check['status'] == '文件已反映' and check['url'] == 'quarterly'
    filings[1] = ('10-Q', '2026-11-04', 'quarterly', 'IRAK4 remains')
    assert pw.check_change('IRAK4 Scaffolding Inhibitor', 'removed', 'pipeline', filings)['status'] == '新信息，建议复核'
    assert pw.check_change('Jane Doe', 'removed', 'leadership', [], '未设置 SEC_USER_AGENT')['status'] == '待核实'
    assert pw.check_change('Unknown program', 'removed', 'pipeline', filings)['status'] == '待核实'
