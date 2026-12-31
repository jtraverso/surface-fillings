#!/usr/bin/env bash
# Run from the repository root on a fresh Linux runner with elan on PATH.
set -euo pipefail
sha256sum -c --quiet 04_integrity/SHA256SUMS
python3 -B 03_reproducibility/verify_pl.py
root=$PWD
work=$(mktemp -d)
cd "$work"
unzip -q "$root/05_formalization/surface-fillings-lean-1.0.zip"
unzip -q R326/surface-fillings-lean-R326.zip
cd surface-fillings-lean-R326/src
export MATHLIB_NO_CACHE_ON_UPDATE=1
lean --version
cp lake-manifest.json "$work/pins.json"

# Request only the transitive external imports. No project objects are restored.
mapfile -t imports < <(grep -hrE --include='*.lean' '^(public )?import Mathlib\.' . "$work/R327" |
    sed -E 's/^(public )?import (Mathlib\.[[:alnum:]_.]+).*/\2/' | sort -u)
test "${#imports[@]}" -gt 0
for attempt in 1 2 3; do
  if lake exe cache get "${imports[@]}"; then break; fi
  test "$attempt" != 3 || exit 1
  sleep 15
done
cmp lake-manifest.json "$work/pins.json"
EXTERNAL_LEAN_PATH=$(python3 - <<'PY'
import json, os, pathlib, subprocess
paths = []
for package in json.loads(pathlib.Path('lake-manifest.json').read_text())['packages']:
    repo = pathlib.Path('.lake/packages', package['name']).resolve()
    rev = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=repo, text=True).strip()
    assert rev == package['rev'], repo
    lib = repo / '.lake/build/lib/lean'
    if lib.is_dir():
        paths.append(str(lib))
assert paths
print(os.pathsep.join(paths))
PY
)
export EXTERNAL_LEAN_PATH
df -h .
cd "$work"
bash R327/replay.sh

