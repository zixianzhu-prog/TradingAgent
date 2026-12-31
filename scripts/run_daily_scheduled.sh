#!/bin/sh
# Daily run started by macOS launchd (docs/launchd/com.serenity.daily.plist), so it no longer depends on an open
# Claude session. Secrets never live in a file: SEC_USER_AGENT and USPTO_API_KEY are read at run time from the
# user's login Keychain, where the user stores them once by hand:
#   security add-generic-password -a "$USER" -s serenity-sec-user-agent -w 'Name email'
#   security add-generic-password -a "$USER" -s serenity-uspto-api-key -w '<key>'
# Without the SEC contact the run stops (the daily script refuses too), so nothing is overwritten.
set -eu
PROJECT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
cd "$PROJECT_DIR"
# launchd starts with a bare PATH; use the same order as the interactive runs (project venv first, then the claude CLI).
PATH="$PROJECT_DIR/ai-fund-lab/.venv/bin:$HOME/.local/bin:/opt/anaconda3/bin:$HOME/.nvm/versions/node/v20.19.0/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"
export PATH
LOG_DIR="$HOME/Library/Logs/serenity-daily"
mkdir -p "$LOG_DIR"
LOG="$LOG_DIR/daily-$(date +%Y-%m-%d).log"
if pgrep -f run-daily-investment-agent.sh >/dev/null 2>&1; then
  echo "$(date): another daily run is in progress; not starting a second one" >> "$LOG"
  exit 0
fi
SEC_USER_AGENT=$(security find-generic-password -a "$USER" -s serenity-sec-user-agent -w 2>/dev/null || true)
USPTO_API_KEY=$(security find-generic-password -a "$USER" -s serenity-uspto-api-key -w 2>/dev/null || true)
case "$SEC_USER_AGENT" in
  *@*) ;;
  *) echo "$(date): no SEC contact in the Keychain (serenity-sec-user-agent); nothing was run" >> "$LOG"; exit 2 ;;
esac
export SEC_USER_AGENT USPTO_API_KEY
AGENT_MODE=deep EXTRACT_BACKEND="${EXTRACT_BACKEND:-claude}" sh run-daily-investment-agent.sh >> "$LOG" 2>&1
