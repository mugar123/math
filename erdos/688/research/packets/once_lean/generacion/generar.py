"""Datos del 13 en B-326. Los máximos se verifican en Lean."""
from math import isqrt,prod
import json,lzma
from pathlib import Path
import sys
def primes(a,b):
    return [p for p in range(a,b+1) if all(p%d for d in range(2,isqrt(p)+1))]
def as_nat(A):
    if any(v<0 or v>=(1<<32)for v in A):raise ValueError("cifra")
    return hex(int.from_bytes(b''.join(v.to_bytes(4,'little')for v in A),'little'))
def ticket(a,w,R,c=None):
    caps=c
    if len(c)!=len(R) or max(c)>=(1<<31):raise ValueError('máximos')
    if sum(caps)>=sum(w) or max(w)>=2**19 or len(w)>=4096:raise ValueError("margen")
    return f'⟨{len(w)},{as_nat(w)},{a},{as_nat(caps)}⟩'
def natlist(L):
    return '['+', '.join(map(str,L))+']'

PK=Path(__file__).resolve().parents[2]
ROOT=PK.parents[1]
def read(n):
    return json.loads((PK/n).read_bytes())

def entries():
    blocks0,_=json.loads(lzma.decompress((PK/"once_trece/datos.json.xz").read_bytes()))
    blocks=[z for z in blocks0 if z[0]==13 and z[1]>=1871]
    q,b,r,k,W=json.loads(lzma.decompress((PK/"cuatro_trece/datos.json.xz").read_bytes()))
    if r!=2477 or primes(2478,2502):raise ValueError("hueco")
    blocks.append((q,b,2502,k,W))
    return blocks

def prices(blocks):
    text="""import WidePrice

/-! Generado desde las listas enteras del 13 de B-313 y B-314. -/

namespace Erdos688.Wide
open CoverMask Price

set_option maxRecDepth 8192
set_option maxHeartbeats 13000000
"""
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
  apply exclude19 (S := {prod(F)}) (front := front{r}) (rest := rest{r}) (vs := table{r}) _ _ _ hb hr
  · unfold Prefix
    decide +kernel
  · apply complete_of_check (k := {isqrt(r)})
    decide +kernel
  · decide +kernel
"""
    return text+"\nend Erdos688.Wide\n"

def last(blocks):
    item=read("once_lean/2502.json")
    P=primes(11,2502)
    if (item['n'],item['q'],len(item["residuos"]))!=(2502,11,len(P)):raise ValueError("testigo")
    terms=[f"({p},{a})"for p,a in zip(P,item["residuos"])]
    inside=",\n   ".join(", ".join(terms[i:i+7])for i in range(0,len(P),7))
    text="""import WideThirteen
import WideMiddle
import WideLast
import SevenExact
import TableEleven

/-! Supremos exactos con corte 11. -/

namespace Erdos688.Wide
open CoverMask

set_option maxRecDepth 8192
set_option maxHeartbeats 3200000

private def ending : List (ℕ × ℕ) :=
  ["""+inside+"""]

theorem cover_2477_2502 (n : ℕ) (h : 2477 ≤ n) (hr : n ≤ 2502) : Feasible 11 n :=
  check_ok (q := 11) (b := 2477) (r := 2502) (k := 49) (ps := ending)
    (by decide +kernel) h hr

theorem cover_1871_2502 {n : ℕ} (h : 1871 ≤ n) (hr : n ≤ 2502) : Feasible 11 n := by
  by_cases hu : n ≤ 2477
  · exact Tables.cover_1871_2477 n h hu
  · exact cover_2477_2502 n (by omega) hr

theorem no_thirteen {n : ℕ} (h : 1871 ≤ n) (hr : n ≤ 2502) :
    ¬Feasible 13 n := by
"""
    s=1871
    for _,b,r,_,_ in blocks:
        if s!=b:raise ValueError("salto")
        s=r+1
        if r==2502:
            text+=f"  exact exclude_{b}_{r} n (by omega) hr\n"
        else:
            text+=f"  by_cases h{r} : n ≤ {r}\n"
            text+=f"  · exact exclude_{b}_{r} n (by omega) h{r}\n"
    if s!=2503:raise ValueError("extremo")
    return text+"""
theorem no_twelve {n : ℕ} (h : 1871 ≤ n) (hr : n ≤ 2502) : ¬Feasible 12 n := by
  rintro ⟨a,ha⟩
  apply no_thirteen h hr
  refine ⟨a,fun x hx hxn => ?_⟩
  obtain ⟨p,hp,h12,hpn,hm⟩ := ha x hx hxn
  have ha12 : p ≠ 12 := fun e => (by decide : ¬Nat.Prime 12) (e ▸ hp)
  exact ⟨p,hp,by omega,hpn,hm⟩

theorem exact_eleven {n : ℕ} (h : 1871 ≤ n) (hr : n ≤ 2502) :
    epsilonFunction n = Real.log 11 / Real.log n := by
  have hn : 1 < n := by omega
  simpa only [Nat.cast_ofNat] using exact_at hn (by decide) (cover_1871_2502 h hr) (no_twelve h hr)

theorem split_eleven {n : ℕ} (h : 1871 ≤ n) (hr : n ≤ 2502) {c : ℝ} :
    Erdos688Prop n c ↔ c < Real.log 11 / Real.log n := by
  have hn : 1 < n := by omega
  simpa only [Nat.cast_ofNat] using
    Seven.split_at (c := c) hn (by decide) (cover_1871_2502 h hr) (no_twelve h hr)

theorem exact_2477 : epsilonFunction 2477 = Real.log 11 / Real.log 2477 := by
  simpa only [Nat.cast_ofNat] using exact_eleven (n := 2477) (by decide) (by decide)

theorem split_2477 {c : ℝ} :
    Erdos688Prop 2477 c ↔ c < Real.log 11 / Real.log 2477 := by
  simpa only [Nat.cast_ofNat] using split_eleven (n := 2477) (c := c) (by decide) (by decide)

end Erdos688.Wide
"""
if __name__=="__main__":
    L=entries()
    for name,value in [("WideThirteen",prices(L[:9])),("WideMiddle",prices(L[9:-1])),
                       ("WideLast",prices(L[-1:])),("WideExact",last(L))]:
        p=ROOT/(name+".lean")
        if "--escribir" in sys.argv:p.write_text(value)
        if p.read_text()!=value:raise ValueError(name)
        print(name,len(value.encode()))
