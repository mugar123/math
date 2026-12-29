import Mathlib.Analysis.Matrix.Order
import Mathlib.Analysis.MeanInequalities

/-!
A determinant comparison for the sufficiency direction of Kiefer–Wolfowitz.
The competitor may be singular, so we apply AM–GM to nonnegative eigenvalues.
-/

namespace Kahle.Optimal
open Matrix
open scoped MatrixOrder

variable {ι : Type*} [Fintype ι] [DecidableEq ι] [Nonempty ι]

/-- A positive semidefinite matrix whose average eigenvalue is at most one
has determinant at most one. -/
theorem det_le_one_of_trace_le {A : Matrix ι ι ℝ} (hA : A.PosSemidef)
    (ht : A.trace ≤ (Fintype.card ι : ℝ)) : A.det ≤ 1 := by
  let z := hA.isHermitian.eigenvalues
  have hz : ∀ i ∈ Finset.univ, 0 ≤ z i := fun i _ => hA.eigenvalues_nonneg i
  have hn : (0 : ℝ) < Fintype.card ι := by exact_mod_cast Fintype.card_pos
  have ham := Real.geom_mean_le_arith_mean Finset.univ (fun _ => 1) z
    (fun _ _ => zero_le_one) (by simpa using hn) hz
  simp only [Real.rpow_one, one_mul, Finset.sum_const, nsmul_eq_mul, mul_one,
    Finset.card_univ] at ham
  have hsum : ∑ i, z i ≤ (Fintype.card ι : ℝ) := by
    simpa [hA.isHermitian.trace_eq_sum_eigenvalues, z] using ht
  have hgm := ham.trans ((div_le_one hn).mpr hsum)
  have hp := pow_le_pow_left₀ (Real.rpow_nonneg (Finset.prod_nonneg hz) _) hgm
    (Fintype.card ι)
  rw [Real.rpow_inv_natCast_pow (Finset.prod_nonneg hz) Fintype.card_pos.ne', one_pow] at hp
  simpa [hA.isHermitian.det_eq_prod_eigenvalues, z] using hp

/-- Compare a candidate M with an arbitrary positive semidefinite competitor N.
The symmetric conjugate has the trace of the relative matrix and determinant
equal to the determinant ratio. -/
theorem det_le_of_trace_le {M N : Matrix ι ι ℝ} (hM : M.PosSemidef) (hu : IsUnit M)
    (hN : N.PosSemidef) (h : (M⁻¹ * N).trace ≤ (Fintype.card ι : ℝ)) : N.det ≤ M.det := by
  let S := CFC.sqrt M⁻¹
  have hS : S.PosSemidef := (CFC.sqrt_nonneg M⁻¹).posSemidef
  have hs : S * S = M⁻¹ := by
    rw [← sq]
    exact CFC.sq_sqrt M⁻¹ hM.inv.nonneg
  have hA : (S * N * S).PosSemidef := by
    simpa only [hS.isHermitian.eq] using hN.mul_mul_conjTranspose_same S
  have hd : (S * N * S).det ≤ 1 := by
    apply det_le_one_of_trace_le hA
    rwa [trace_mul_cycle, hs]
  have hunit := (Matrix.isUnit_iff_isUnit_det M).mp hu
  calc
    N.det = (S * N * S).det * M.det := by
      rw [det_mul, det_mul, mul_right_comm S.det N.det S.det, ← det_mul, hs,
        mul_right_comm _ N.det, det_nonsing_inv_mul_det _ hunit, one_mul]
    _ ≤ 1 * M.det := mul_le_mul_of_nonneg_right hd hM.det_nonneg
    _ = M.det := one_mul _

end Kahle.Optimal
