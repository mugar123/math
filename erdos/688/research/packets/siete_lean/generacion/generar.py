"""Lista de los testigos de 5 y 7 y construcción directa de los precios de 11."""
from math import isqrt,prod
import json
from pathlib import Path
import sys
def primes(a,b):
    return [p for p in range(a,b+1) if all(p%d for d in range(2,isqrt(p)+1))]
def as_nat(A):
    if any(v<0 or v>=(1<<32)for v in A):raise ValueError("cifra")
    return hex(sum(v<<(i*32)for i,v in enumerate(A)))
def ticket(a,w,R):
    caps=[max(sum(w[j::p])for j in range(p))for p in R]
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

def covers():
    text="""import CoverData

/-! Generado desde las listas de B-306 y B-315. -/

namespace Erdos688.Seven
open CoverMask

set_option maxRecDepth 8192
set_option maxHeartbeats 1700000

private theorem join {q a b c : ℕ}
    (left : ∀ n : ℕ, a ≤ n → n ≤ b → Feasible q n)
    (right : ∀ n : ℕ, b+1 ≤ n → n ≤ c → Feasible q n) :
    ∀ n : ℕ, a ≤ n → n ≤ c → Feasible q n := by
  intro n ha hc
  by_cases h : n ≤ b
  · exact left n ha h
  · exact right n (by omega) hc
"""
    text+=declare(read("intermedio_siete/cinco.json"),5,683,738)
    text+=declare([read("intermedio_siete/734.json")],7,733,734)
    text+=declare(read("testigos_siete/testigos.json"),7,739,906)
    return text+"""
theorem cover_239_738 : ∀ n : ℕ, 239 ≤ n → n ≤ 738 → Feasible 5 n :=
  join (b := 682) cover_239_682 cover_683_738

theorem cover_734 : Feasible 7 734 := cover_733_734 734 (by decide) (by decide)

end Erdos688.Seven
"""
def prices():
    text="""import PriceCover

/-! Los precios son triangulares y se anulan en la clase del 11. -/

namespace Erdos688.Seven
open CoverMask Price

set_option maxRecDepth 8192
set_option maxHeartbeats 1800000
"""
    for b,r in [(733,838),(839,886),(887,906)]:
        R=primes(12,r)
        T=[]
        for a in range(11):
            w=[0 if x%11==a else min(x,b+1-x,b//3) for x in range(1,b+1)]
            T.append(ticket(a,w,R))
        entries=",\n   ".join(T)
        text+=f"""
private def ps{r} : List ℕ := {natlist(R)}
private def rows{r} : List Ticket :=
  [{entries}]

theorem exclude_{b}_{r} (n : ℕ) (hb : {b} ≤ n) (hr : n ≤ {r}) :
    ¬Feasible 11 n := by
  apply exclude (S := 11) (front := [11]) (rest := ps{r}) (vs := rows{r}) _ _ _ hb hr
  · unfold Prefix
    decide +kernel
  · apply complete_of_check (k := {isqrt(r)})
    decide +kernel
  · decide +kernel
"""
    return text+"""
theorem no_eleven {n : ℕ} (h : 733 ≤ n) (hr : n ≤ 906) : ¬Feasible 11 n := by
  by_cases hu : n ≤ 838
  · exact exclude_733_838 n h hu
  by_cases hv : n ≤ 886
  · exact exclude_839_886 n (by omega) hv
  exact exclude_887_906 n (by omega) hr

end Erdos688.Seven
"""

if __name__=="__main__":
    for name,value in [("SevenCovers",covers()),("SevenPrices",prices())]:
        p=ROOT/(name+".lean")
        if "--escribir" in sys.argv:p.write_text(value)
        if p.read_text()!=value:raise ValueError(name)
        print(name,len(value.encode()))
