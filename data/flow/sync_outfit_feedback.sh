#!/bin/bash
# Thin wrapper: pull Yidan's 采纳/换一套 clicks into /workspace/data/flow/outfit_feedback.csv (idempotent). Args pass through.
exec python3 "$(dirname "$0")/sync_outfit_feedback.py" "$@"
