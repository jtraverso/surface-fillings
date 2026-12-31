#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../07_research"
for n in 324 325 326;do
  echo "R$n"
  bash "certo$n/replay.sh"
done
