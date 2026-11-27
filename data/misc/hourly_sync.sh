#!/bin/bash
# Hourly: (1) pull clicks  (2) photo_to_wear_log.py (review diary)  (3) sync_flow.py.
# Prints CONFLICTS=<n> then CHANGED=1|0 as the last two lines. Never deploys, never prints secrets.
set -o pipefail
D=/workspace/data; LOG=$D/misc/logs/photo_conflicts.log; mkdir -p "$D/misc/logs"
bash "$D/flow/sync_outfit_feedback.sh" || echo "WARN: sync_outfit_feedback.sh failed (exit $?); continuing with existing CSV" >&2
P=$(python3 "$D/flow/photo_to_wear_log.py" 2>&1); PRC=$?
printf '%s\n' "$P"
NC=$(printf '%s\n' "$P" | grep -c ' conflict(')
if [ "$NC" -gt 0 ]; then TS=$(TZ=America/Los_Angeles date '+%Y-%m-%d %H:%M:%S %Z')
  printf '%s\n' "$P" | grep ' conflict(' | sed "s/^ */[$TS] /" >> "$LOG"; fi
if [ $PRC -ne 0 ]; then echo "ERROR: photo_to_wear_log.py exit $PRC - stopping" >&2; echo "CONFLICTS=$NC"; echo CHANGED=0; exit $PRC; fi
OUT=$(python3 "$D/misc/sync_flow.py" "$@" 2>&1); RC=$?
printf '%s\n' "$OUT"
echo "CONFLICTS=$NC"
if [ $RC -ne 0 ]; then echo "ERROR: sync_flow.py exit $RC" >&2; echo CHANGED=0; exit $RC; fi
if printf '%s\n' "$OUT" | grep -qx 'WROTE=1'; then echo CHANGED=1; else echo CHANGED=0; fi
