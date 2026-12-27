import FirstCost
import FirstLoss

/-!
# Un solo coeficiente de comparación para las tres regiones

Para β=min(1,r²), la desigualdad da β·W ≤ C·M + error/2, donde
C=r²+r+1 para r≤1, C=3 entre 1 y 2, C=r+1 en adelante.
-/
namespace Erdos688.First
open Finset Sync Bands Redundancy Filter Topology

noncomputable def factor (r : ℝ) : ℝ :=
  if r ≤ 1 then r^2+r+1 else if r ≤ 2 then 3 else r+1

theorem factor_pos {r : ℝ} (hr : 0 ≤ r) : 0 < factor r := by
  unfold factor
  split_ifs <;> positivity

theorem low_rule {r : ℝ} (hr : 0 ≤ r) (hr' : r ≤ 1) : Rule r (2*r^2) (2*r^2) := by
  have he : r^2 ≤ 1 := by nlinarith only [hr,hr']
  refine ⟨by linarith only [he], fun f g => ?_⟩
  linarith only [small_gap f g hr hr']

theorem mid_rule {r : ℝ} (hr : 1 ≤ r) (hr' : r ≤ 2) : Rule r (4-2*r) 2 := by
  refine ⟨le_rfl, fun f g => ?_⟩
  linarith only [mid_gap f g hr hr']

theorem compare_loss {A T : Finset ℕ} (n : ℕ) (a : ℕ → ℕ) {r : ℝ}
    (h : Disjoint A T) (ha : ∀ p ∈ A, p.Prime) (ht : ∀ q ∈ T, q.Prime)
    (hr : 0 ≤ r) :
    min 1 (r^2) * lost n (A ∪ T) a ≤ factor r * fee n A T a + toll n A T r/2 := by
  unfold factor
  by_cases h₁ : r ≤ 1
  · rw [ite_eq_left h₁, min_eq_right (by nlinarith only [hr,h₁] : r^2 ≤ 1)]
    linarith only [rule_loss n a h ha ht hr (low_rule hr h₁)]
  have he : 1 ≤ r := le_of_not_ge h₁
  rw [ite_eq_right h₁, min_eq_left (by nlinarith only [he] : 1 ≤ r^2), one_mul]
  by_cases h₂ : r ≤ 2
  · rw [ite_eq_left h₂]
    linarith only [rule_loss n a h ha ht hr (mid_rule he h₂)]
  rw [ite_eq_right h₂]
  exact sharp_loss n a h ha ht (le_of_not_ge h₂)

theorem compare_barrier {n : ℕ} {A T : Finset ℕ} {r d : ℝ} (hd : Disjoint A T)
    (ha : ∀ p ∈ A, p.Prime) (ht : ∀ q ∈ T, q.Prime) (hr : 0 ≤ r)
    (h : Waste n (A ∪ T) d) :
    Barrier n A T ((min 1 (r^2)*d-toll n A T r/2)/factor r) := by
  intro a _
  rw [div_le_iff₀ (factor_pos hr)]
  have hc : 0 ≤ min 1 (r^2) := le_min (by norm_num) (sq_nonneg _)
  linarith only [mul_le_mul_of_nonneg_left (h a) hc, compare_loss n a hd ha ht hr]

#print axioms factor_pos
#print axioms low_rule
#print axioms mid_rule
#print axioms compare_loss
#print axioms compare_barrier
end Erdos688.First
