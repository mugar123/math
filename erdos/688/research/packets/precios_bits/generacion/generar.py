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
def block(b,r,m,P,L):
    S=prod(P)
    end=P[-1]
    R=primes(end+1,r)
    entries=',\n   '.join(ticket(a,w,R) for a,w in L)
    return f"""
private def front{r} : List ℕ := {natlist(P)}
private def rest{r} : List ℕ := {natlist(R)}
private def table{r} : List Ticket :=
  [{entries}]

theorem exclude_{b}_{r} (n : ℕ) (hb : {b} ≤ n) (hr : n ≤ {r}) :
    ¬Feasible 7 n := by
  apply exclude (S := {S}) (front := front{r}) (rest := rest{r}) (vs := table{r}) _ _ _ hb hr
  · unfold Prefix
    decide +kernel
  · apply complete_of_check (k := {isqrt(r)})
    decide +kernel
  · decide +kernel
"""
def build(rows):
    return """import PriceCover

/-! Generado desde las hojas de B-307. Se comprueban los precios,
los topes por clase, todas las fases y la lista de primos en el núcleo. -/

namespace Erdos688.Price
open CoverMask

set_option maxRecDepth 8192
set_option maxHeartbeats 1300000
"""+"".join(block(*row)for row in rows)+"\nend Erdos688.Price\n"
def combined(L):
    start="""import PriceBlocks
import CoverData

/-!
# Valores exactos del supremo en la primera parte de la tabla del 5
-/

namespace Erdos688.Price
open CoverMask

theorem no_seven {n : ℕ} (h : 1 ≤ n) (hr : n ≤ 598) :
    ¬Feasible 7 n := by
  by_cases h0 : n < 7
  · rintro ⟨a,ha⟩
    obtain ⟨p,_,hq,hp,_⟩ := ha 1 le_rfl h
    omega
"""
    for b,r,m,P,rows in L:
        if r==598:
            start+=f"  exact exclude_{b}_{r} n (by omega) hr\n"
        else:
            start+=f"  by_cases h{r} : n ≤ {r}\n"
            start+=f"  · exact exclude_{b}_{r} n (by omega) h{r}\n"
    return start+"""
/-- En el umbral exacto el primo 5 ya no está disponible. -/
theorem exact_239_598 {n : ℕ} (h : 239 ≤ n) (hr : n ≤ 598) :
    epsilonFunction n = Real.log 5 / Real.log n := by
  exact exact_five (by omega) (cover_239_682 n h (by omega)) (no_seven (by omega) hr)

theorem split_239_598 {n : ℕ} (h : 239 ≤ n) (hr : n ≤ 598) {c : ℝ} :
    Erdos688Prop n c ↔ c < Real.log 5 / Real.log n := by
  have hn : 1 < n := by omega
  constructor
  · intro hc
    have ht := admissible_lt_sup hn hc
    rwa [exact_239_598 h hr] at ht
  · intro hc
    obtain ⟨a,ha⟩ := cover_239_682 n h (by omega)
    refine ⟨a,fun x hx hxn => ?_⟩
    obtain ⟨p,hp,h5,hpn,hm⟩ := ha x hx hxn
    have h5' : (5 : ℝ) ≤ p := by exact_mod_cast h5
    have hl : (n : ℝ)^c < (5 : ℝ) := by
      simpa only [Nat.cast_ofNat] using
        (log_cut_iff hn (q := 5) (by decide)).mpr (by simpa only [Nat.cast_ofNat] using hc)
    exact ⟨p,hp,hl.trans_le h5',hpn,hm⟩

end Erdos688.Price
"""

if __name__=="__main__":
    root=Path(__file__).resolve().parents[4]
    L=json.loads((root/"research/packets/tabla_fija/exclusiones.json").read_text())
    for name,src in (("PriceBlocks",build(L)),("PriceExact",combined(L))):
        target=root/(name+".lean")
        if "--escribir" in sys.argv:
            target.write_text(src,encoding="utf-8")
        if target.read_text(encoding="utf-8")!=src:
            raise ValueError(name)
        print(name,len(src.encode("utf-8")))
