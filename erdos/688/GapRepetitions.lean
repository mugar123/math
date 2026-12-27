import GapPrices

/-!
# El exceso ponderado cuesta posiciones sin cubrir

Una asignación entera soporta la identidad exacta entre exceso y huecos.
El precio dual estricto permite transferirla a una subfamilia cualquiera.
-/

namespace Erdos688.Gap
open Finset Energy Sync Fractional Weighted Repair

theorem point_balance {P X : Finset ℕ} {a : ℕ → ℕ} {i : ℕ} (hi : i ∈ X)
    (w : ℝ) :
    w + w * charge P a i =
      w * (degree P a i : ℝ) + (if i ∈ missed X P a then w else 0) := by
  have he : Hit P a i ↔ 0 < degree P a i := by
    simp [Hit, degree, card_pos, Finset.Nonempty]
  unfold Sync.charge
  by_cases hh : Hit P a i
  · have hm : i ∉ missed X P a := fun h => (mem_missed.mp h).2 hh
    rw [ite_eq_right hm, Nat.cast_sub (he.mp hh), Nat.cast_one]
    ring
  · have hm := mem_missed.mpr ⟨hi,hh⟩
    have hz : degree P a i = 0 := Nat.eq_zero_of_not_pos (he.not.mp hh)
    simp [hz,hm]

theorem balance {P X : Finset ℕ} (a : ℕ → ℕ) {w : ℕ → ℝ} (hm : ∑ i ∈ X, w i = 1) :
    1 + ∑ i ∈ X, w i * charge P a i =
      (∑ i ∈ X, w i * (degree P a i : ℝ)) + ∑ i ∈ missed X P a, w i := by
  have hs : missed X P a ⊆ X := fun _ h => (mem_missed.mp h).1
  have he : X.filter (fun i => i ∈ missed X P a) = missed X P a := by
    ext x
    exact mem_filter.trans ⟨fun h => h.2, fun h => ⟨hs h,h⟩⟩
  have hu := sum_congr (s₁ := X) rfl fun i hi => point_balance (a := a) (P := P) hi (w i)
  rw [sum_add_distrib, hm, sum_add_distrib, ← sum_filter, he] at hu
  exact hu

theorem charge_le_holes {P X S : Finset ℕ} (pos : ∀ p ∈ P, 0 < p) (sub : S ⊆ P)
    {w M : ℕ → ℝ} (hc : Certificate P X 1 w M)
    {b : ℝ} (hu : ∀ i ∈ X, w i ≤ b) (a : ℕ → ℕ) :
    ∑ i ∈ X, w i * charge S a i < b * (missed X P a).card := by
  calc
    _ ≤ ∑ i ∈ X, w i * charge P a i :=
      sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (charge_mono sub a i) (hc.nonneg i hi)
    _ < ∑ i ∈ missed X P a, w i := by
      linarith only [balance (P := P) a hc.mass, charge_bounded pos hc a]
    _ ≤ ∑ _i ∈ missed X P a, b := sum_le_sum fun _ h => hu _ (mem_missed.mp h).1
    _ = _ := by rw [sum_const,nsmul_eq_mul,mul_comm]

#print axioms point_balance
#print axioms balance
#print axioms charge_le_holes

end Erdos688.Gap
