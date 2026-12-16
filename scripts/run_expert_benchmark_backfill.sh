#!/bin/sh
# One-off historical backfill for the specialist-investor benchmark.
#
# This is intentionally not part of every daily run: it downloads multiple
# years of SEC index files and market history.  It never prints the SEC contact
# value and refuses to run without the caller supplying it in the environment.
set -eu

ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
cd "$ROOT"

case "${SEC_USER_AGENT:-}" in
  *"@"*) ;;
  *) echo "SEC_USER_AGENT is required; no backfill was run." >&2; exit 2 ;;
esac

PYTHON=${PYTHON:-"$ROOT/ai-fund-lab/.venv/bin/python"}
[ -x "$PYTHON" ] || PYTHON=python3

PYTHONPATH=scripts "$PYTHON" scripts/fund_stake_study.py
PYTHONPATH=scripts python3 scripts/opinion_benchmark.py --no-market
PYTHONPATH=scripts python3 scripts/expert_investor_benchmark.py
PYTHONPATH=scripts "$PYTHON" scripts/build_top5_brief.py
PYTHONPATH=scripts "$PYTHON" scripts/translate_page.py

echo "Expert benchmark backfill complete."
echo "Report: outputs/expert-investor-benchmark.md"
echo "Page: dashboard/dist/top5.zh.html"
