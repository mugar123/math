from math import isqrt,prod
import json,lzma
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
def block(b,r,start,levels):
    src=""
    order=[]
    S=1
    allp=primes(7,r)
    src+=f"""
private def primes{r} : List ℕ := {natlist(allp)}
"""
    for p,L in levels:
        F=primes(7,p)
        S=prod(F)
        R=primes(p+1,r)
        lab=f"{r}p{p}"
        entries=',\n   '.join(ticket(a,w,R) for a,w in L)
        src+=f"""
private def front{lab} : List ℕ := {natlist(F)}
private def rest{lab} : List ℕ := {natlist(R)}
private def table{lab} : List Ticket :=
  [{entries}]
"""
        order.append((p,lab,S))
    src+=f"""
theorem exclude_{b}_{r} (n : ℕ) (hb : {b} ≤ n) (hr : n ≤ {r}) :
    ¬Feasible 7 n := by
  have hc : Complete 7 {r} primes{r} := by
    apply complete_of_check (k := {isqrt(r)})
    decide +kernel
"""
    for j,(p,lab,S) in enumerate(order):
        src+=f"""  have hs{p} : Prefix {S} front{lab} := by
    unfold Prefix
    decide +kernel
  have base{p} := ban_rows (rest := rest{lab}) table{lab} hb hs{p}
"""
        if j==0:
            src+=f"  have ht{p} := base{p}\n"
        else:
            prev=order[j-1][0]
            src+=f"""  have ht{p} := ban_union (ban_parent (p := {p}) hs{prev} ht{prev}) base{p}
"""
    src+=f"""  apply ban_close hr hs{p} hc ht{p}
  decide +kernel
"""
    return src
def build(rows):
    return """import PriceLift

/-! Generado desde las hojas de B-309. Las coberturas de cada nivel
solo se descartan con la prueba de pesos o con la prueba del padre. -/

namespace Erdos688.Price
open CoverMask

set_option maxRecDepth 8192
set_option maxHeartbeats 6000000
"""+"".join(block(*row)for row in rows)+"\nend Erdos688.Price\n"
def combined(L):
    start="""import PriceBranch
import PriceExact

/-! Cortes exactos de los exponentes para 239–630. -/

namespace Erdos688.Price
open CoverMask

theorem no_seven_630 {n : ℕ} (h : 1 ≤ n) (hr : n ≤ 630) :
    ¬Feasible 7 n := by
  by_cases h598 : n ≤ 598
  · exact no_seven h h598
"""
    for b,r,_,_ in L:
        if r==630:
            start+=f"  exact exclude_{b}_{r} n (by omega) hr\n"
        else:
            start+=f"  by_cases h{r} : n ≤ {r}\n"
            start+=f"  · exact exclude_{b}_{r} n (by omega) h{r}\n"
    return start+"""
/-- En el umbral exacto el primo 5 ya no está disponible. -/
theorem exact_239_630 {n : ℕ} (h : 239 ≤ n) (hr : n ≤ 630) :
    epsilonFunction n = Real.log 5 / Real.log n := by
  exact exact_five (by omega) (cover_239_682 n h (by omega)) (no_seven_630 (by omega) hr)

theorem split_239_630 {n : ℕ} (h : 239 ≤ n) (hr : n ≤ 630) {c : ℝ} :
    Erdos688Prop n c ↔ c < Real.log 5 / Real.log n := by
  have hn : 1 < n := by omega
  constructor
  · intro hc
    have ht := admissible_lt_sup hn hc
    rwa [exact_239_630 h hr] at ht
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
    L=json.loads(lzma.decompress((root/"research/packets/ramas_cortas/datos.json.xz").read_bytes()))
    for name,src in (("PriceBranch",build(L)),("PriceMore",combined(L))):
        target=root/(name+".lean")
        if "--escribir" in sys.argv:
            target.write_text(src,encoding="utf-8")
        if target.read_text(encoding="utf-8")!=src:
            raise ValueError(name)
        print(name,len(src.encode("utf-8")))
