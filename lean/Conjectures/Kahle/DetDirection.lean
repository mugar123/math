import Mathlib.LinearAlgebra.Matrix.Charpoly.Coeff
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.Topology.Algebra.Polynomial
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith

/-! A determinant maximum on a segment gives the one-sided trace inequality.
We use the exact polynomial expansion at the identity, so neither symmetry
nor nonsingularity of the other endpoint is needed. -/

namespace Kahle.Optimal
open Matrix Filter
open scoped Topology

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- After subtracting the constant and dividing by positive t, the remainder
in the determinant expansion tends to zero from the right. -/
private theorem trace_nonpos {D : Matrix ι ι ℝ}
    (h : ∀ t : ℝ, 0 < t → t ≤ 1 → (1 + t • D).det ≤ 1) : D.trace ≤ 0 := by
  let p := (1 + (Polynomial.X : Polynomial ℝ) • D.map Polynomial.C).det.divX.divX
  have hc : Continuous (fun t : ℝ => D.trace + p.eval t * t) :=
    continuous_const.add (p.continuous.mul continuous_id)
  have htend : Tendsto (fun t : ℝ => D.trace + p.eval t * t) (𝓝[>] 0) (𝓝 D.trace) := by
    simpa using (hc.continuousWithinAt (x := (0 : ℝ)) (s := Set.Ioi 0)).tendsto
  refine le_of_tendsto htend ?_
  filter_upwards [Ioc_mem_nhdsGT (show (0 : ℝ) < 1 from zero_lt_one)] with t ht
  have hdet := h t ht.1 ht.2
  rw [det_one_add_smul] at hdet
  change 1 + D.trace * t + p.eval t * t ^ 2 ≤ 1 at hdet
  apply le_of_mul_le_mul_right _ ht.1
  linarith only [hdet]

/-- If M has positive determinant and maximizes determinant on the segment
from M to N, the trace of the relative information matrix is at most the
dimension. -/
theorem trace_le_of_max {M N : Matrix ι ι ℝ} (hM : 0 < M.det)
    (h : ∀ t : ℝ, 0 ≤ t → t ≤ 1 → ((1 - t) • M + t • N).det ≤ M.det) :
    (M⁻¹ * N).trace ≤ (Fintype.card ι : ℝ) := by
  have hu : IsUnit M.det := isUnit_iff_ne_zero.mpr hM.ne'
  have he (t : ℝ) : M * (1 + t • (M⁻¹ * N - 1)) = (1 - t) • M + t • N := by
    rw [mul_add, mul_one, Matrix.mul_smul, mul_sub, ← mul_assoc, mul_nonsing_inv M hu,
      one_mul, mul_one, sub_smul, one_smul, smul_sub]
    abel
  rw [← sub_nonpos, ← trace_one, ← trace_sub]
  apply trace_nonpos
  intro t ht ht'
  apply le_of_mul_le_mul_left _ hM
  rw [← det_mul, he, mul_one]
  exact h t ht.le ht'

end Kahle.Optimal
