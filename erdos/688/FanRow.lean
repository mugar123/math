import FanLower
import FanTotals
import FanSparse
import TripleRow

/-!
# Coste de una fila con seis índices estrictamente positivos

Por cada paso admitido en una clase p y cada segundo primo r que acierta
en el origen, se separan los pasos por su residuo módulo r. La cota de
proyecciones se aplica dentro de cada una de esas clases de pasos.
-/

namespace Erdos688.AP
open Finset PrimeBridge Energy

theorem fan_row (D : ℕ) :
    ∃ B M J : ℕ, ∀ {n H W b q : ℕ} (a : ℕ → ℕ) (A S : Finset ℕ),
      let K := H^4*W
      let R := H^5*W^4
      0 < H → 0 < W → S.card ≤ H*W^3 → B*(K+1)*S.card ≤ R →
      (∑ p ∈ S, R/p) ≤ R → (∀ p ∈ S, Admissible n p) → (∀ p ∈ S, M < p) →
      Admissible n q → M < q → A ⊆ Ico b (b+R*q) →
      (∀ m ∈ A, m ≤ n ∧ a q % q = m % q) →
      D * (∑ m ∈ A, degree S a m) ≤ 2*R + J*W*A.card := by
  obtain ⟨B,M,hb⟩ := fan_sparse D
  obtain ⟨C,hc⟩ := fan_fiber M
  refine ⟨B+1,M, (fanFactor C M+3)*D,?_⟩
  intro n H W b q a A S K R hh hw hs hcost hdiv hS hM hq hq' hA hm
  refine row_transfer (L:=H^5*W^3) (C:=B) (F:=fanFactor C M)
    (fun m p => fanSteps A m p M) hw (by unfold R; exact le_of_eq (by ring))
    hcost hdiv hS hq hA hm ?_ ?_
  · intro U t r p ht hd hsub ht'
    exact hb A U K b (R*q) t r p ht hd hsub hA ht'
  intro ha
  let P := S.erase q
  let T := fun m => P.filter fun p => a p % p = m % p ∧ K ≤ (fanSteps A m p M).card
  have hp (p : ℕ) (h : p ∈ P) := hS p (mem_erase.mp h).2
  have hp' (p : ℕ) (h : p ∈ P) : p.Prime ∧ M < p :=
    ⟨(prime_iff_isPrime p).mpr (hp p h).1,hM p (mem_erase.mp h).2⟩
  have hl := fan_lower A P a M K T (fun p h => (hp' p h).1.pos)
    (fun _ _ _ h => mem_filter.mp h)
  have he := fan_total A P a M C H W (fanCount A P a M) hp' (row_uniq hS hq hm)
    (fun r hr _ => hc a A P hq hq' hp hr (notMem_erase _ _) hm) hh
    (card_erase_le.trans hs) ha
  have ht := fan_absorb A (fun m => (T m).card) (K:=K) (by unfold K; positivity) hw (hl.trans he)
  have heq : (∑ p ∈ S.erase q, (A.filter fun m =>
      a p % p = m % p ∧ K ≤ (fanSteps A m p M).card).card) = ∑ m ∈ A, (T m).card := by
    simp only [T,P,card_filter]
    rw [sum_comm]
  rw [heq]
  exact ht.trans (Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ (by omega)))

#print axioms fan_row
end Erdos688.AP
