"""Emparejar contactos de una columna. Ensayos finitos de la cota para restos."""
import hashlib
from itertools import permutations
import json
from pathlib import Path
import random
import subprocess
import sys

def need(ok, reason):
    if not ok:
        print("VIOLATION: "+json.dumps({"case":reason},sort_keys=True))
        raise SystemExit(10)

def compatible(e,f):
    return not set(e).intersection(f) and ((e[0] < e[1]) == (f[0] < f[1]))

def assign(edges):
    g={}
    for e in edges:
        if e not in g:
            f=next((d for d in edges if d not in g and compatible(e,d)),e)
            g[e]=f
            g[f]=e
    return g

def test(t,edges,mutate=None):
    g=assign(edges)
    if mutate=="all":g={e:e for e in edges}
    if mutate=="reverse":g={e:e[::-1] for e in edges}
    if mutate=="partial":g[0,1]=(0,1)
    need(set(g)==set(edges)==set(g.values()),"bijection")
    for e in edges:
        need(g[g[e]]==e,"involution")
        need(g[e]==e or compatible(e,g[e]),"disjoint")
    rest=[e for e in g if g[e]==e]
    need(not any(compatible(e,d) for e in rest for d in rest),"maximal")
    need(len(rest)<=4*(t-1),"leftovers")
    m=len(edges)
    if m>7*(t-1):
        need(7*(m-len(rest))>3*m,"density")
    return len(rest)

def verify():
    cols=0
    for t in range(1,5):
        e=list(permutations(range(t),2))
        for mask in range(1<<len(e)):
            test(t,[p for i,p in enumerate(e) if mask>>(i)&1])
            cols+=1
    r=random.Random(688)
    dense=0
    for t in (8,9,10,12,16,24):
        e=list(permutations(range(t),2))
        for j in range(40):
            r.shuffle(e)
            k=r.randrange(7*(t-1)+1,len(e)+1)
            test(t,e[:k])
            dense+=1
    return {"exhaustive":cols,"dense":dense,"weight":"3/7"}

if __name__=="__main__":
    if sys.argv[1:]==["--self-test"]:
        for key,reason in (("all","maximal"),("reverse","disjoint"),("partial","bijection")):
            sub=subprocess.run([sys.executable,"-O",__file__,"--mutate",key],capture_output=True,text=True,timeout=4)
            msg="VIOLATION: "+json.dumps({"case":reason},sort_keys=True)
            if sub.returncode!=10 or sub.stdout.strip()!=msg:
                raise SystemExit("Incorrect control "+key)
            print(msg)
        test(8,list(permutations(range(8),2)))
        print("CONTROL_OK")
    elif sys.argv[1:2]==["--mutate"]:
        test(8,list(permutations(range(8),2)),sys.argv[2])
    else:
        values=verify()
        out={"script":"verify.py","script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             "constants":{k:str(v) for k,v in values.items()}}
        Path(__file__).with_name("constants.json").write_text(json.dumps(out,indent=2,sort_keys=True)+"\n")
        print(json.dumps(values,sort_keys=True))
