import WeightedRows

/-!
# Suma de defectos y excesos de la carga

La comparación preserva simultáneamente ambas cantidades.
-/
namespace Erdos688.Weighted
open Finset
noncomputable section

def surplus (X : Finset ℕ) (d : ℕ → ℝ) := ∑ x ∈ X, max (d x - 1) 0
def deficit (X : Finset ℕ) (d : ℕ → ℝ) := ∑ x ∈ X, max (1 - d x) 0

theorem point_balance {lo hi w : ℝ} (hle : lo ≤ w) (hge : w ≤ hi) (d : ℝ) :
    w + lo * max (d-1) 0 - hi * max (1-d) 0 ≤ w*d := by
  rcases le_total d 1 with h|h
  · rw [max_eq_right (sub_nonpos.mpr h), max_eq_left (sub_nonneg.mpr h)]
    nlinarith [mul_le_mul_of_nonneg_right hge (sub_nonneg.mpr h)]
  · rw [max_eq_left (sub_nonneg.mpr h), max_eq_right (sub_nonpos.mpr h)]
    nlinarith [mul_le_mul_of_nonneg_right hle (sub_nonneg.mpr h)]

theorem balance {P X : Finset ℕ} {μ : ℕ → ℕ → ℝ} {w M : ℕ → ℝ} {lo hi : ℝ}
    (u : Mixture P μ) (cap : ∀ p ∈ P, ∀ a ∈ range p, row X w p a ≤ M p)
    (bounds : ∀ x ∈ X, lo ≤ w x ∧ w x ≤ hi) :
    (∑ x ∈ X, w x) + lo * surplus X (load P μ) - hi * deficit X (load P μ)
      ≤ ∑ p ∈ P, M p := by
  apply le_trans _ (sum_price u cap)
  simp only [surplus, deficit, mul_sum, ← sum_add_distrib, ← sum_sub_distrib]
  exact sum_le_sum fun x hx => point_balance (bounds x hx).1 (bounds x hx).2 _

theorem profile_balance {P X : Finset ℕ} {μ : ℕ → ℕ → ℝ} {w M : ℕ → ℝ}
    (u : Mixture P μ) (cap : ∀ p ∈ P, ∀ a ∈ range p, row X w p a ≤ M p)
    (bounds : ∀ x ∈ X, 715 / 10000 ≤ w x ∧ w x ≤ 14321 / 10000)
    {Q ξ J E : ℝ} (cost : (∑ p ∈ P, M p) ≤ (∑ x ∈ X, w x) + (J-ξ+E)*Q) :
    ξ*Q + (715 / 10000) * surplus X (load P μ) -
      (14321 / 10000) * deficit X (load P μ) ≤ (J+E)*Q := by
  linarith only [balance u cap bounds, cost]

theorem price_cover {P X : Finset ℕ} {μ : ℕ → ℕ → ℝ} {w M : ℕ → ℝ}
    (u : Mixture P μ) (cap : ∀ p ∈ P, ∀ a ∈ range p, row X w p a ≤ M p)
    (pos : ∀ x ∈ X, 0 ≤ w x) (cov : ∀ x ∈ X, 1 ≤ load P μ x) :
    ∑ x ∈ X, w x ≤ ∑ p ∈ P, M p := by
  apply le_trans _ (sum_price u cap)
  exact sum_le_sum fun x hx => le_mul_of_one_le_right (pos x hx) (cov x hx)

end
end Erdos688.Weighted

