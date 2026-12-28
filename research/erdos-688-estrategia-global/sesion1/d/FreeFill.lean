import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

/-! Erdős 688. Finite accounting for the widened class of weights in D6.
    U is the high mask, D its degree, d the low degree, N the total.
    All Fourier estimates are external to these statements. -/

namespace Erdos688.FreeFill
open Finset

/-- D6 permits fractional weights below one also on high sites. -/
theorem point {U D d N Y : ℝ} (h : (U = 0 ∧ D = 0) ∨ (U = 1 ∧ 1 ≤ D))
    (hd : 0 ≤ d) (ht : D + d ≤ N) (hy : 0 ≤ Y) (hu : Y ≤ 1) :
    D - U + Y * d - (1 - U) * Y ≤ max (N - 1) 0 := by
  rcases h with ⟨h0, e⟩ | ⟨h1, _⟩
  · have hm : d - 1 ≤ max (N - 1) 0 := by
      linarith only [e, ht, le_max_left (N - 1) (0 : ℝ)]
    rw [h0, e]
    linarith only [mul_le_mul_of_nonneg_left hm hy,
      mul_le_mul_of_nonneg_left hu (le_max_right (N - 1) (0 : ℝ))]
  · rw [h1]
    linarith only [ht, mul_le_mul_of_nonneg_left hu hd, le_max_left (N - 1) (0 : ℝ)]

/-- If the spectral estimate supplies the raw lower bound R, the weight costs
    only its mass on the high holes. All sums are unnormalised. -/
theorem filled_loss {α : Type*} (t : Finset α) (U D d N Y : α → ℝ) (R : ℝ)
    (h : ∀ i ∈ t, (U i = 0 ∧ D i = 0) ∨ (U i = 1 ∧ 1 ≤ D i))
    (hd : ∀ i ∈ t, 0 ≤ d i) (ht : ∀ i ∈ t, D i + d i ≤ N i)
    (hy : ∀ i ∈ t, 0 ≤ Y i) (hu : ∀ i ∈ t, Y i ≤ 1)
    (hr : R ≤ ∑ i ∈ t, Y i * d i) :
    (∑ i ∈ t, (D i - U i)) + R - (∑ i ∈ t, (1 - U i) * Y i) ≤
      ∑ i ∈ t, max (N i - 1) 0 := by
  have hp : (∑ i ∈ t, (D i - U i + Y i * d i - (1 - U i) * Y i)) ≤
      ∑ i ∈ t, max (N i - 1) 0 :=
    sum_le_sum fun i hi => point (h i hi) (hd i hi) (ht i hi) (hy i hi) (hu i hi)
  rw [sum_sub_distrib, sum_add_distrib] at hp
  linarith only [hp, hr]

/-- At fixed mask U, a feasible weight is bounded above by each dual wave.
    The two sides can meet, as in D9. -/
theorem dual_point {U V Y a : ℝ} (hy : 0 ≤ Y) (hu : Y ≤ 1) :
    a * Y - (1 - U) * Y - Y * V ≤ max (U - (1 - a) - V) 0 := by
  have h := le_max_left (U - (1 - a) - V) (0 : ℝ)
  linarith only [mul_le_mul_of_nonneg_left h hy,
    mul_le_mul_of_nonneg_left hu (le_max_right (U - (1 - a) - V) (0 : ℝ))]

/-- A tested lower bound for the primal and an upper bound for the dual
    enclose the gain at every admissible scale. -/
theorem dual_fill {α : Type*} (t : Finset α) (U V Y : α → ℝ) (a B : ℝ)
    (hy : ∀ i ∈ t, 0 ≤ Y i) (hu : ∀ i ∈ t, Y i ≤ 1)
    (hb : ∑ i ∈ t, Y i * V i ≤ B) :
    (∑ i ∈ t, (a * Y i - (1 - U i) * Y i)) - B ≤
      ∑ i ∈ t, max (U i - (1 - a) - V i) 0 := by
  apply le_trans (sub_le_sub le_rfl hb)
  rw [← sum_sub_distrib]
  exact sum_le_sum fun i hi => dual_point (hy i hi) (hu i hi)

end Erdos688.FreeFill
