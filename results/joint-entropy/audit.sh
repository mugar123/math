#!/usr/bin/env bash
# After scripts/verify_lean.sh, audit each JointEntropy declaration,
# compare the full exports with those roots and run both independent checkers.
set -euo pipefail
umask 077
export LEAN_NUM_THREADS=1
if [[ $# -ne 1 ]]; then
  echo 'Usage: bash results/joint-entropy/audit.sh NEW_OUTPUT_DIRECTORY' >&2
  exit 2
fi
mkdir -- "$1"
D=$(cd "$1" && pwd -P)
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)
cd "$HERE/../../lean"
PKG=$PWD
function run_joint_job() { nice -n 19 ionice -c3 "$@"; }
python3 -I -B "$HERE/check.py" > "$D/check.log"
{
  grep '^import Conjectures.JointEntropy' Conjectures.lean
  cat <<'LEAN'
import Lean.Util.CollectAxioms
import Lean.PrivateName
open Lean Elab Command in
run_cmd do
  let env ← getEnv
  let allowed : Array Name := #[`propext, `Classical.choice, `Quot.sound]
  for (name, info) in env.constants.toList do
    let some idx := env.getModuleIdxFor? name | continue
    let some mod := env.header.modules[idx]? | continue
    let moduleName := mod.module.toString
    unless moduleName.startsWith "Conjectures.JointEntropy." do continue
    if let .axiomInfo _ := info then throwError "Project axiom {name}"
    let axs ← collectAxioms name
    for ax in axs do
      unless allowed.contains ax do throwError "Unexpected dependency {ax} in {name}"
    IO.println s!"DECL\t{moduleName}\t{name}\t{info.isTheorem}\t{axs.toList}"
LEAN
} > "$D/Enumerate.lean"
run_joint_job lake env lean -j1 -M12288 -DmaxRecDepth=65536 "$D/Enumerate.lean" >"$D/audit.log" 2>&1
awk -F '\t' '$1=="DECL" {print $3}' "$D/audit.log" | sort -u > "$D/all"
grep '^JointEntropy\.' "$D/all" | grep -v '\._' > "$D/pub"
grep '^import Conjectures.JointEntropy' Conjectures.lean > "$D/Check.lean"
sed 's/^/#print axioms /' "$D/pub" >> "$D/Check.lean"
run_joint_job lake env lean -j1 -M12288 -DmaxRecDepth=65536 "$D/Check.lean" > "$D/print.log" 2>&1
mapfile -t MODS < <(grep '^import Conjectures.JointEntropy' Conjectures.lean |cut -d' ' -f2)
mapfile -t NAMES < "$D/all"
run_joint_job lake env leanexport "${MODS[@]}" -- "${NAMES[@]}" > "$D/export.ndjson" 2> "$D/export.log"
wc -l "$D"/{all,pub,print.log,export.log}
tail -c200 "$D/export.log"
du -h "$D/export.ndjson"
test "$(wc -l < "$D/pub")" -eq "$(grep -c 'axiom' "$D/print.log")"
cd "$D"
run_joint_job lean4lean --import "$D/export.ndjson" > "$D/l4l.log" 2>&1
tail -n 1 l4l.log
mkdir nanoda
python3 -I -B - <<'PY'
import json
from pathlib import Path
opts = {
    "export_file_path": str(Path("nanoda/export.ndjson").resolve()),
    "permitted_axioms": ["propext", "Classical.choice", "Quot.sound"],
    "unpermitted_axiom_hard_error": True,
    "nat_extension": True,
    "string_extension": True,
    "print_success_message": True,
    "pp_declars": ["JointEntropy.He.cubic_identity"],
    "pp_to_stdout": True,
}
Path("nanoda.json").write_text(json.dumps(opts, indent=2))
PY
cd "$PKG"
grep -v '\._unsafe_rec$' "$D/all" > "$D/nanoda/all"
mapfile -t NAMES < "$D/nanoda/all"
run_joint_job lake env leanexport "${MODS[@]}" -- "${NAMES[@]}" > "$D/nanoda/export.ndjson" 2> "$D/nanoda/export.log"
cd "$D"
python3 -I -B "$HERE/verify_exports.py" "$D" "$PKG/Conjectures/JointEntropy" | tee counts.log
run_joint_job nanoda_bin "$PWD/nanoda.json" > nanoda/nano.log 2>&1
grep -E '^Checked [0-9]+ declarations with no errors' nanoda/nano.log
sha256sum audit.log print.log l4l.log nanoda/nano.log check.log
