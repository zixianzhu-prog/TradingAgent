#!/bin/sh
# Rebuild from saved reviews; run from any working directory.
set -eu
cd "$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)"

case "${1:-}" in
  '') start=all ;;
  --from) [ "$#" -eq 2 ] && [ "$2" = tickets ] || { echo 'Usage: rebuild_pages.sh [--from tickets]' >&2; exit 2; }; start=tickets ;;
  *) echo 'Usage: rebuild_pages.sh [--from tickets]' >&2; exit 2 ;;
esac
[ "$#" -le 2 ] || { echo 'Usage: rebuild_pages.sh [--from tickets]' >&2; exit 2; }
[ -n "${SEC_USER_AGENT:-}" ] || { echo 'SEC_USER_AGENT is required; nothing was run.' >&2; exit 2; }

run_step() {
  step=$1
  shift
  echo "Running: $step"
  "$@" || { status=$?; echo "Failed: $step (exit $status)" >&2; exit "$status"; }
}

if [ "$start" = all ]; then
  # Valuation inputs (trend-agent/ai-medicine-financials.json) feed the order ranges, so a full rebuild regenerates them.
  run_step build_financial_scenarios trend-agent/.venv/bin/python scripts/build_financial_scenarios.py \
    --financials trend-agent/ai-medicine-financials.json --multiples state/multiple-calibration.json \
    --growth state/growth-calibration.json --dilution state/dilution-calibration.json \
    --json-output state/ai-medicine-financial-scenarios.json --markdown-output outputs/ai-medicine-financial-scenarios.md
  run_step prepare_claude_review env PYTHONPATH=scripts python3 scripts/prepare_claude_review.py
  run_step finalize_codex_serenity ./scripts/finalize_codex_serenity.sh state/serenity-claude-response.json
  run_step serenity_review_status trend-agent/.venv/bin/python scripts/serenity_review_status.py
  run_step build_top5_brief trend-agent/.venv/bin/python scripts/build_top5_brief.py
fi
run_step order_tickets env PYTHONPATH=scripts ai-fund-lab/.venv/bin/python scripts/order_tickets.py
run_step portfolio_risk env PYTHONPATH=scripts ai-fund-lab/.venv/bin/python scripts/portfolio_risk.py
run_step paper_portfolio env PYTHONPATH=scripts ai-fund-lab/.venv/bin/python scripts/paper_portfolio.py
run_step ticket_verification env PYTHONPATH=scripts ai-fund-lab/.venv/bin/python scripts/ticket_verification.py
run_step invalidation_monitor env PYTHONPATH=scripts ai-fund-lab/.venv/bin/python scripts/invalidation_monitor.py
run_step order_sheet env PYTHONPATH=scripts ai-fund-lab/.venv/bin/python scripts/order_sheet.py
run_step event_calendar env PYTHONPATH=scripts ai-fund-lab/.venv/bin/python scripts/event_calendar.py
run_step candidate_filter env PYTHONPATH=scripts ai-fund-lab/.venv/bin/python scripts/candidate_filter.py --no-model
run_step daily_changes python3 scripts/daily_changes.py
run_step data_freshness python3 scripts/data_freshness.py
run_step expert_investor_benchmark env PYTHONPATH=scripts python3 scripts/expert_investor_benchmark.py
run_step build_top5_brief trend-agent/.venv/bin/python scripts/build_top5_brief.py
run_step translate_page python3 scripts/translate_page.py
run_step build_peter_brief python3 scripts/build_peter_brief.py
