#!/usr/bin/env bash
# The CPU part of the package: Table 1 of the paper from the stored answers, every entry compared with what the paper states (expected/numbers.json).
# No model is loaded.
# The model runs are scripts/jobs.py and run.py (README.md). Usage: bash reproduce.sh     (PYTHON=/path/to/python picks the interpreter)
set -euo pipefail; cd "$(dirname "$0")"; PY="${PYTHON:-python3}"
mkdir -p out; echo "interpreter: $PY"
echo; echo "##### Table 1, Figure B10 and Table B1 (answers/answers.jsonl -> out/table_1.md) #####"
"$PY" scripts/score.py --answers answers/answers.jsonl --out out/table_1.md --expected expected/numbers.json
