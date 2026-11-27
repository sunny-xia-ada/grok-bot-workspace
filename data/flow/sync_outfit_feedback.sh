#!/bin/bash
# Thin wrapper: pull Yidan’s Adopt/Try another look clicks into /workspace/data/flow/outfit_feedback.csv (idempotent). Args pass through.
exec python3 "$(dirname "$0")/sync_outfit_feedback.py" "$@"
