import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def python_steps(path):
    text = path.read_text()
    return re.findall(r'(?<![\w/.-])(python3|[\w./-]+/bin/python)\s+scripts/([\w]+\.py)', text)


def test_interpreters_match_daily_script():
    rebuild = python_steps(ROOT / 'scripts/rebuild_pages.sh')
    daily = python_steps(ROOT / 'run-daily-investment-agent.sh')
    expected = ['build_financial_scenarios.py', 'prepare_claude_review.py', 'serenity_review_status.py',
                'build_top5_brief.py', 'order_tickets.py', 'portfolio_risk.py',
                'paper_portfolio.py', 'ticket_verification.py', 'invalidation_monitor.py', 'order_sheet.py', 'event_calendar.py',
                'candidate_filter.py', 'daily_changes.py',
                    'data_freshness.py', 'expert_investor_benchmark.py', 'build_top5_brief.py', 'translate_page.py',
                'build_peter_brief.py']
    assert [script for _, script in rebuild] == expected
    for interpreter, script in rebuild:
        assert (interpreter, script) in daily
        assert {i for i, s in daily if s == script} == {interpreter}


def test_missing_sec_user_agent_stops_before_running():
    import os
    env = os.environ.copy()
    env.pop('SEC_USER_AGENT', None)
    result = subprocess.run(['sh', str(ROOT / 'scripts/rebuild_pages.sh')],
                            env=env, capture_output=True, text=True)
    assert result.returncode != 0
    assert 'SEC_USER_AGENT' in result.stderr
    assert 'Running:' not in result.stdout
