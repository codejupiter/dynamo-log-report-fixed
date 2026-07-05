#!/bin/bash
set -uo pipefail

LOG_DIR="/logs/verifier"
mkdir -p "$LOG_DIR"

# pytest and pytest-json-ctrf are baked into the environment image.
if pytest /tests/test_outputs.py -rA --ctrf "$LOG_DIR/ctrf.json"; then
  echo 1 > "$LOG_DIR/reward.txt"
else
  echo 0 > "$LOG_DIR/reward.txt"
fi
