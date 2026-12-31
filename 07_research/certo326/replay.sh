#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
certo --version
while read -r key primal;do
  opts=()
  if [[ ${1:-} == --write ]];then opts=(--cert "$key.json");fi
  certo opt "$key.py" --exact-required --self-check --oneline --primal "$primal" "${opts[@]}"
  certo verify "$key.json" --spec "$key.py" --oneline
  certo verify "$key.json" --spec "$key.py" --tamper --oneline
done <primal.txt
