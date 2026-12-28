import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Erdős 688, deterministic transport. Real part of the phase inequality D16.
Weights here are arbitrary nonnegative real weights. On an actual progression
the fraction r is 1/D and the weights are the reciprocal of its length. -/

namespace Erdos688.PhaseRows
open Finset

/-- A global bound using the local cubic and the full range of the sine. -/
theorem sine_lower (x : ℝ) : x - x ^ 2 / 2 ≤ Real.sin x := by
  by_cases hn : x ≤ 0
  · have h : |Real.sin x| ≤ |x| := Real.abs_sin_le_abs
    rw [abs_of_nonpos hn] at h
    linarith only [h, neg_le_abs (Real.sin x), sq_nonneg x]
  by_cases hs : x ≤ 3
  · have h := Real.sin_ge_sub_cube (le_of_not_ge hn)
    linarith only [h, mul_le_mul_of_nonneg_right hs (sq_nonneg x)]
  · have h : 0 ≤ x - 3 := sub_nonneg.mpr (le_of_not_ge hs)
    linarith only [h, sq_nonneg (x - 3), Real.neg_one_le_sin x]

/-- At one point keep the linear term for the fraction that owns the site. -/
theorem owner_point (x r s : ℝ) (hr : 0 ≤ r) (hu : r ≤ 1) (hs : 0 < s) :
    r * x - (s / 2) * (r * x ^ 2) - (1 / s) * (1 - r) - x ≤
      Real.sin (s * x) / s - x := by
  have h₁ := mul_le_mul_of_nonneg_left (sine_lower (s*x)) hr
  have h₂ := mul_le_mul_of_nonneg_left (Real.neg_one_le_sin (s*x)) (sub_nonneg.mpr hu)
  have he : (1 / s) * (1 - r) * s = 1 - r := by
    rw [mul_right_comm, one_div, inv_mul_cancel₀ hs.ne', one_mul]
  refine sub_le_sub ?_ le_rfl
  apply (le_div_iff₀ hs).mpr
  linarith only [h₁, h₂, he]

/-- Lower bound for the real residual, summed over a row. -/
theorem row_remainder {α : Type*} (X : Finset α) (m r W : α → ℝ)
    {s : ℝ} (hs : 0 < s) (hm : ∀ i ∈ X, 0 ≤ m i)
    (hr : ∀ i ∈ X, 0 ≤ r i) (hu : ∀ i ∈ X, r i ≤ 1) :
    (∑ i ∈ X, m i * (r i * W i)) -
      s / 2 * (∑ i ∈ X, m i * (r i * W i ^ 2)) -
      1 / s * (∑ i ∈ X, m i * (1 - r i)) - (∑ i ∈ X, m i * W i) ≤
      ∑ i ∈ X, m i * (Real.sin (s * W i) / s - W i) := by
  simp only [Finset.mul_sum, ← Finset.sum_sub_distrib]
  refine Finset.sum_le_sum fun i hi => ?_
  have h := mul_le_mul_of_nonneg_left (owner_point (W i) (r i) s (hr i hi) (hu i hi) hs) (hm i hi)
  linarith only [h]

/-- Upper bound for the real residual over the ambient interval. -/
theorem global_remainder {α : Type*} (I : Finset α) (m W : α → ℝ)
    {s : ℝ} (hs : 0 < s) (hm : ∀ i ∈ I, 0 ≤ m i) :
    (∑ i ∈ I, m i * (Real.sin (s * W i) / s - W i)) ≤
      s / 2 * (∑ i ∈ I, m i * W i ^ 2) := by
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum fun i hi => ?_
  rw [mul_left_comm (s / 2)]
  apply mul_le_mul_of_nonneg_left _ (hm i hi)
  have h := sine_lower (-(s * W i))
  rw [Real.sin_neg] at h
  apply sub_le_iff_le_add.mpr
  apply (div_le_iff₀ hs).mpr
  linarith only [h]

/-- The real bias on every scale satisfying the displayed costs in D16. -/
theorem phase_row_bias {α : Type*} (X I : Finset α) (m a r W : α → ℝ)
    {s κ : ℝ} (hs : 0 < s) (hk : 0 < κ)
    (hm : ∀ i ∈ X, 0 ≤ m i) (ha : ∀ i ∈ I, 0 ≤ a i)
    (hr : ∀ i ∈ X, 0 ≤ r i) (hu : ∀ i ∈ X, r i ≤ 1)
    (hd : κ / 8 ≤ ∑ i ∈ X, m i * (r i * W i))
    (hf : (∑ i ∈ X, m i * W i) ≤ κ / 128)
    (he : s / 2 * (∑ i ∈ X, m i * (r i * W i ^ 2)) ≤ κ / 128)
    (hg : 1 / s * (∑ i ∈ X, m i * (1 - r i)) ≤ κ / 128)
    (hi : s / 2 * (∑ i ∈ I, a i * W i ^ 2) ≤ κ / 128) :
    κ / 16 ≤ (∑ i ∈ X, m i * (Real.sin (s * W i) / s - W i)) -
      ∑ i ∈ I, a i * (Real.sin (s * W i) / s - W i) := by
  linarith only [hk, hd, hf, he, hg, hi, row_remainder X m r W hs hm hr hu,
    global_remainder I a W hs ha]

end Erdos688.PhaseRows
