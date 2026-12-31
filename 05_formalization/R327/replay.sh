#!/usr/bin/env bash
# Rebuild the original library and the PL extension in temporary space.
set -euo pipefail
cd "$(dirname "$0")"
here="$PWD"
if [[ -f ../R326/surface-fillings-lean-R326.zip ]]; then
  archive="$(realpath ../R326/surface-fillings-lean-R326.zip)"
elif [[ -f ../05_formalization/R326/surface-fillings-lean-R326.zip ]]; then
  archive="$(realpath ../05_formalization/R326/surface-fillings-lean-R326.zip)"
else
  archive="$(realpath ../portable/05_formalization/R326/surface-fillings-lean-R326.zip)"
fi
echo "9dc36b24ec4dd7850d8adf2bb8ac5d21a158b676c5e19bf8813210be787a9c72  $archive" | sha256sum -c -
dir=$(mktemp -d)
echo "Replay directory $dir"
mkdir -p "$dir/portable/05_formalization/R326" "$dir/proof" "$dir/extension"
cp "$archive" "$dir/portable/05_formalization/R326/"
cp ./*.lean modules.txt check_pl.py "$dir/extension/"
unzip -q "$archive" -d "$dir/proof"
cd "$dir/proof/surface-fillings-lean-R326"
python3 verify_freeze.py
base="$PWD"
cd src
prefix="$(lean --print-prefix)"
export PATH="$prefix/bin:$PATH"
lean --version | grep -F 470d5ce1400764999581fd26d5d72b00d990b0f4
cp lake-manifest.json "$dir/pinned.json"
if [[ -z "${EXTERNAL_LEAN_PATH:-}" ]]; then
  lake exe cache get
  cmp lake-manifest.json "$dir/pinned.json"
  mv .lake "$dir/deps"
  EXTERNAL_LEAN_PATH=$(python3 -c 'import json,os,pathlib,sys;root=pathlib.Path(sys.argv[1]); print(os.pathsep.join(str(root/"deps/packages"/p["name"]/".lake/build/lib/lean") for p in json.load(open("lake-manifest.json"))["packages"]))' "$dir")
  export EXTERNAL_LEAN_PATH
fi
cd "$base"
mkdir "$dir/reference"
mv audit raw "$dir/reference/"
python3 - <<'PY'
import os,pathlib
for path in os.environ["EXTERNAL_LEAN_PATH"].split(os.pathsep):
    d=pathlib.Path(path)
    assert d.is_absolute() and d.is_dir(),d
    for n in pathlib.Path("modules.txt").read_text().splitlines():
        assert not d.joinpath(*n.split(".")).with_suffix(".olean").exists(),n
PY
python3 compile.py | tee "$dir/build327.log"
cd "$dir/extension"
python3 check_pl.py
LEAN_PATH="$PWD/check:$base/build:$EXTERNAL_LEAN_PATH" lean -j1 -DwarningAsError=true CensusPL.lean > check/census.tsv
cmp check/census.tsv "$here/check/census.tsv"
LEAN_PATH="$PWD/check:$base/build:$EXTERNAL_LEAN_PATH" lean -j1 -DwarningAsError=true CheckSavings.lean > check/savings.log
cmp check/savings.log "$here/check/savings.log"
cd "$base"
bash run_audit.sh
LEAN_PATH="$base/build:$EXTERNAL_LEAN_PATH" lean -j2 -DwarningAsError=true Endpoints.lean > raw/statements.txt
diff -ru "$dir/reference/audit" audit
cmp "$dir/reference/raw/statements.txt" raw/statements.txt
mkdir -p "$dir/verified"
cp "$dir/extension"/check/*.log "$dir/extension/check/full.json" "$dir/extension/check/census.tsv" "$dir/verified/"
echo "PASS R326, PL integration and foundation-only checks"
