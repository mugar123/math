"""Tablas de B-322 a partir de las listas de B-316, B-308 y B-313."""
from math import isqrt,prod
import json,lzma
from pathlib import Path
import sys
def primes(a,b):
    return [p for p in range(a,b+1) if all(p%d for d in range(2,isqrt(p)+1))]
def as_nat(A):
    if any(v<0 or v>=(1<<32)for v in A):raise ValueError("cifra")
    return hex(sum(v<<(i*32)for i,v in enumerate(A)))
def ticket(a,w,R,c=None):
    caps=[max(sum(w[j::p])for j in range(p))for p in R]
    if c is not None and c!=caps:raise ValueError("máximos")
    if sum(caps)>=sum(w) or max(w)>=2**20 or len(w)>=2048:raise ValueError("margen")
    return f'⟨{len(w)},{as_nat(w)},{a},{as_nat(caps)}⟩'
def natlist(L):
    return '['+', '.join(map(str,L))+']'

PK=Path(__file__).resolve().parents[2]
ROOT=PK.parents[1]
def read(n):
    return json.loads((PK/n).read_bytes())

def merge(parts,q,depth=2):
    if len(parts)==1:
        return f"b{q}_{parts[0][1]}"
    i=len(parts)//2
    b=parts[i-1][1]
    if parts[i][0]!=b+1:raise ValueError("hueco")
    ind="\n"+" "*(depth+2)
    return "(join (b := "+str(b)+")"+ind+merge(parts[:i],q,depth+2)+ind+merge(parts[i:],q,depth+2)+")"

def declare(data,q,start,end):
    bases={}
    for row in data:
        if row["q"]!=q:raise ValueError("corte")
        n=row["n"]
        if not start<=n<=end:continue
        pos=primes(q,n)[-1]
        if pos not in bases or n>bases[pos]["n"]:bases[pos]=row
    s=""
    parts=[]
    for b,item in sorted(bases.items()):
        r,A=item["n"],item["residuos"]
        P=primes(q,r)
        if len(P)!=len(A)or b!=P[-1]:raise ValueError("lista")
        terms=[f"({p},{a})"for p,a in zip(P,A)]
        inside=",\n   ".join(", ".join(terms[i:i+7])for i in range(0,len(P),7))
        s+=f"""
private def w{q}_{r} : List (ℕ × ℕ) :=
  [{inside}]

private theorem b{q}_{r} : ∀ n : ℕ, {b} ≤ n → n ≤ {r} → Feasible {q} n :=
  fun _ ha hb => check_ok (q := {q}) (b := {b}) (r := {r}) (k := {isqrt(r)-1}) (ps := w{q}_{r})
    (by decide +kernel) ha hb
"""
        parts.append((b,r))
    if parts[0][0]!=start or parts[-1][1]!=end:raise ValueError('intervalo')
    return s+f"""
theorem cover_{start}_{end} : ∀ n : ℕ, {start} ≤ n → n ≤ {end} → Feasible {q} n :=
  {merge(parts,q)}
"""

def covers(source,q,start,end):
    text="""import CoverMask

/-! Generado desde las listas de B-316 y B-308. -/

namespace Erdos688.Tables
open CoverMask

set_option maxRecDepth 8192
set_option maxHeartbeats 3200000

private theorem join {q a b c : ℕ}
    (left : ∀ n : ℕ, a ≤ n → n ≤ b → Feasible q n)
    (right : ∀ n : ℕ, b+1 ≤ n → n ≤ c → Feasible q n) :
    ∀ n : ℕ, a ≤ n → n ≤ c → Feasible q n := by
  intro n ha hc
  by_cases h : n ≤ b
  · exact left n ha h
  · exact right n (by omega) hc
"""
    text+=declare(read(source+"/testigos.json"),q,start,end)
    return text+"\nend Erdos688.Tables\n"
def entries():
    blocks=[]
    for b,r in [(907,936),(937,946),(947,952)]:
        W=[]
        for a in range(11):
            w=[0 if x%11==a else min(x,b+1-x,b//3) for x in range(1,b+1)]
            W.append((a,w,None))
        blocks.append((11,b,r,11,W))
    blocks0,_=json.loads(lzma.decompress((PK/"once_trece/datos.json.xz").read_bytes()))
    blocks.extend(z for z in blocks0 if z[0]==11)
    return blocks

def prices():
    text="""import PriceCover

/-! Exclusión del 11 en los primeros tamaños desde 907. -/

namespace Erdos688.Tables
open CoverMask Price

set_option maxRecDepth 8192
set_option maxHeartbeats 4300000
"""
    blocks=entries()
    for q,b,r,k,W in blocks:
        F,R=primes(q,k),primes(k+1,r)
        tt=",\n   ".join(ticket(a,w,R,c) for a,w,c in W)
        text+=f"""
private def front{r} : List ℕ := {natlist(F)}
private def rest{r} : List ℕ := {natlist(R)}
private def table{r} : List Ticket :=
  [{tt}]

theorem exclude_{b}_{r} (n : ℕ) (hb : {b} ≤ n) (hr : n ≤ {r}) :
    ¬Feasible {q} n := by
  apply exclude (S := {prod(F)}) (front := front{r}) (rest := rest{r}) (vs := table{r}) _ _ _ hb hr
  · unfold Prefix
    decide +kernel
  · apply complete_of_check (k := {isqrt(r)})
    decide +kernel
  · decide +kernel
"""
    text+="""
theorem no_eleven_1290 {n : ℕ} (h : 907 ≤ n) (hr : n ≤ 1290) :
    ¬Feasible 11 n := by
"""
    s=907
    for _,b,r,_,_ in blocks:
        if s!=b:raise ValueError("salto")
        s=r+1
        if r==1290:
            text+=f"  exact exclude_{b}_{r} n (by omega) hr\n"
        else:
            text+=f"  by_cases h{r} : n ≤ {r}\n"
            text+=f"  · exact exclude_{b}_{r} n (by omega) h{r}\n"
    if s!=1291:raise ValueError("extremo")
    return text+"\nend Erdos688.Tables\n"

if __name__=="__main__":
    for name,value in [("TableSeven",covers("puente_siete",7,907,1870)),
                       ("TableEleven",covers("testigos_once",11,1871,2477)),
                       ("TablePrices",prices())]:
        p=ROOT/(name+".lean")
        if "--escribir" in sys.argv:p.write_text(value)
        if p.read_text()!=value:raise ValueError(name)
        print(name,len(value.encode()))
