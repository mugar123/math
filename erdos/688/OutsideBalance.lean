import OutsideSieve

/-!
# Balance finito bajo las dos estimaciones de criba

Para cada cofactor se controla la suma principal y se asigna
un presupuesto a cada subconjunto no vacío de bandas. Las estimaciones
de distribución de primos son datos de entrada explícitos.
-/
namespace Erdos688.Outside
open Finset Sieve

variable {ι : Type*} [DecidableEq ι] {r : Bool} {n a Z : ℕ} {P K : Finset ℕ}
    {c : ℕ → ℕ} {s : Finset ι} {band : ℕ → ι} {A : ℕ → Finset ℕ}

structure Budget (r : Bool) (n a Z : ℕ) (P K : Finset ℕ) (c : ℕ → ℕ)
    (s : Finset ι) (band : ℕ → ι) (A : ℕ → Finset ℕ) (R : ℝ) where
  levels : ℕ → ι → ℕ
  minor : ℕ → ℕ → ℝ
  estimate : ℕ → ℝ
  costs : ℕ → Finset ι → ℝ
  signed : ∀ k ∈ K, ∀ l ∈ A k, minor k l ≤ if l.Prime then (1:ℝ) else 0
  lower : ∀ k ∈ K, estimate k ≤
    mainSum (A k) s (levels k) (hits r n a Z P c band k) (minor k)
  upper : ∀ k ∈ K, ∀ J ∈ s.powerset.erase ∅,
    classCost (A k) s (levels k) (hits r n a Z P c band k) J ≤ costs k J
  surplus : ∀ k ∈ K, R*(1/(k:ℝ)) ≤
    estimate k - ∑ J ∈ s.powerset.erase ∅, costs k J

theorem balance (data : Cofactors r n a Z P K c s band A) {R : ℝ}
    (b : Budget r n a Z P K c s band A R) :
    R*weight K - 2*n*weight (exceptions r n a Z P c) ≤ (holes n P c).card := by
  rw [sub_le_iff_le_add,weight,mul_sum]
  apply reach data (fun k => R*(1/(k:ℝ)))
  intro k hk
  exact (b.surplus k hk).trans
    (transfer (A k) s (b.levels k) (hits r n a Z P c band k)
      (b.minor k) (b.estimate k) _ (b.costs k) (b.signed k hk)
      (b.lower k hk) (b.upper k hk) le_rfl)

theorem hole_of_surplus (data : Cofactors r n a Z P K c s band A) {R : ℝ}
    (b : Budget r n a Z P K c s band A R)
    (h : 2*n*weight (exceptions r n a Z P c) < R*weight K) :
    ∃ x ∈ Icc 1 n, ∀ p ∈ P, x%p ≠ c p%p := by
  have ht := (sub_pos.mpr h).trans_le (balance data b)
  have hc : 0 < (holes n P c).card := Nat.cast_pos.mp ht
  obtain ⟨x,hx⟩ := card_pos.mp hc
  exact ⟨x, (mem_filter.mp hx).1, (mem_filter.mp hx).2⟩

#print axioms balance
#print axioms hole_of_surplus
end Erdos688.Outside
