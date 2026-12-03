#!/usr/bin/env bash
# The package's test. Usage: ./reproduce.sh [--gpu | --cpu]     (PYTHON=/path/to/python picks the interpreter)
# --cpu: Table 1 of the paper from the stored answers, every entry compared with what the paper states (expected/numbers.json). No model is loaded.
# --gpu, the default: the same, and then the stored answers made again by the model and compared with the stored ones character for character
#   (scripts/jobs.py, run.py, compare_answers.py). About 60 GB of GPU memory; the model is downloaded. Where no GPU is found it asks whether to run --cpu.
set -euo pipefail; cd "$(dirname "$0")"; PY="${PYTHON:-python3}"
MODE="${1:---gpu}"
if [ $# -gt 1 ] || { [ "$MODE" != --gpu ] && [ "$MODE" != --cpu ]; }; then echo "usage: ./reproduce.sh [--gpu | --cpu]"; exit 2; fi
if [ "$MODE" = --gpu ] && ! "$PY" -c "import sys, torch; sys.exit(0 if torch.cuda.is_available() else 1)" 2> /dev/null; then
  printf "GPU not found. Do you want to run on CPU instead (Table 1 from the stored answers; the model is not run)? (Y/n) "
  read -r A || [ -n "$A" ] || A=n          # no answer to read: stop
  case "$A" in ""|y|Y|yes|Yes) MODE=--cpu;; *) echo; echo "stopped: --gpu needs a GPU that PyTorch can use (environment.yml)"; exit 1;; esac
fi
mkdir -p out; echo "interpreter: $PY"
echo; echo "##### Table 1, Figure B10 and Table B1 (answers/answers.jsonl -> out/table_1.md) #####"
"$PY" scripts/score.py --answers answers/answers.jsonl --out out/table_1.md --expected expected/numbers.json
if [ "$MODE" = --cpu ]; then exit 0; fi
echo; echo "##### the stored answers made again by the model (out/answers.jsonl) and compared with answers/answers.jsonl #####"
"$PY" scripts/jobs.py --out out/jobs.jsonl --as-stored answers/answers.jsonl
"$PY" scripts/run.py --jobs out/jobs.jsonl --out out/answers.jsonl
"$PY" scripts/compare_answers.py --run out/answers.jsonl --stored answers/answers.jsonl
