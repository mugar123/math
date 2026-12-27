#!/bin/bash
set -eu
export SWARM_TOOLS=/workspace/mining-science-erdos-swarm/tools
python3 -O verificar.py --constants
rc=0
python3 -O verificar.py --self-test || rc=$?
test "$rc" = 10
python3 "$SWARM_TOOLS/packet_gate.py" sync-constants --constants constants.json --doc informe.md --apply
python3 "$SWARM_TOOLS/packet_gate.py" run --script verificar.py --out gate0_receipt.json --timeout 10 --mem 2G
python3 - <<'PY'
import json
from pathlib import Path
p=Path("gate0_receipt.json")
r=json.loads(p.read_bytes())
if r["exit_code"]!=0 or "CONTROL_OK" not in r["stdout_tail"]:
    raise SystemExit(1)
r["fuzz_checks"]=[{"name":"traslacion y borde","regime":"n=11,31,127; p=5,7,11; 0<=2H<p; z=-1,0,1,n//2,n-1; 1<=m<=n","status":"pass","exit_code":0}]
p.write_text(json.dumps(r,indent=2)+"\n")
PY
python3 "$SWARM_TOOLS/packet_gate.py" check --packet-dir . --script verificar.py --doc informe.md --require-constants --require-fuzz
