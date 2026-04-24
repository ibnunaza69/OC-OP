#!/usr/bin/env bash
set -u

export PATH="/home/msppmh/.nvm/versions/node/v22.22.0/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
WORKSPACE="/home/msppmh/.openclaw/workspace"
PY_SCRIPT="$WORKSPACE/operator_MA/shared/scripts/send_emisgtk_insentif_non_asn_report.py"
LOG_DIR="$WORKSPACE/operator_MA/EMISGTK/logs"
RUN_LOG="$LOG_DIR/insentif_non_asn_cron.log"
STATUS_LOG="$LOG_DIR/insentif_non_asn_cron_status.log"

mkdir -p "$LOG_DIR"

start_utc="$(date -u '+%Y-%m-%d %H:%M:%S UTC')"
start_wib="$(TZ=Asia/Jakarta date '+%Y-%m-%d %H:%M:%S WIB')"

{
  echo "============================================================"
  echo "START UTC: $start_utc"
  echo "START WIB: $start_wib"
  echo "CMD: /usr/bin/env python3 $PY_SCRIPT"
  echo "PATH: $PATH"
} >> "$RUN_LOG"

/usr/bin/env python3 "$PY_SCRIPT" >> "$RUN_LOG" 2>&1
rc=$?

end_utc="$(date -u '+%Y-%m-%d %H:%M:%S UTC')"
end_wib="$(TZ=Asia/Jakarta date '+%Y-%m-%d %H:%M:%S WIB')"

{
  echo "END UTC: $end_utc"
  echo "END WIB: $end_wib"
  echo "EXIT CODE: $rc"
  echo
} >> "$RUN_LOG"

printf '%s | %s | exit=%s\n' "$end_utc" "$end_wib" "$rc" >> "$STATUS_LOG"

exit $rc
