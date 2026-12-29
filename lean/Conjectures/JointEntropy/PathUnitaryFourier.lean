import Conjectures.JointEntropy.PathUnitaryBasic

/-!
Physical Fourier transformation on Schwartz space with momentum variable p.
The normalized argument is p/(2π). In these variables the rotation has
exactly the coefficients +1 and -1.
-/

open Real MeasureTheory FourierTransform LineDeriv
open Complex (I)
open scoped SchwartzMap
noncomputable section
namespace JointEntropy.Path
open Quantum Quantum.Mixed Cov

private theorem X_line (f : S) :
    SchwartzMap.smulLeftCLM ℂ (inner ℝ · (1 : ℝ)) f = X f := by
  have ht : (inner ℝ · (1 : ℝ)).HasTemperateGrowth := by fun_prop
  ext x
  rw [SchwartzMap.smulLeftCLM_apply_apply ht, Real.inner_apply, mul_one, Complex.real_smul,
    X_apply]

private theorem P_line (f : S) : P f = -I • ∂_{(1:ℝ)} f := by
  ext x
  rw [P_apply, smul_apply, smul_eq_mul, SchwartzMap.lineDerivOp_apply_eq_fderiv]
  rfl

theorem fourier_P (f : S) : 𝓕 (P f) = (↑(2*π) : ℂ) • X (𝓕 f) := by
  rw [P_line, fourier_smul, SchwartzMap.fourier_lineDerivOp_eq, X_line, smul_smul]
  congr 1
  push_cast
  ring_nf
  rw [Complex.I_sq]
  ring

theorem P_fourier (f : S) : P (𝓕 f) = -(↑(2*π) : ℂ) • 𝓕 (X f) := by
  rw [P_line, SchwartzMap.lineDerivOp_fourier_eq, X_line, fourier_smul, smul_smul]
  congr 1
  push_cast
  ring_nf
  rw [Complex.I_sq]
  ring

/-- The unitary Fourier transform with angular frequency as variable. -/
def physical : S ≃L[ℂ] S :=
  (fourierCLE ℂ S).trans (tri (by positivity : 0 < (2*π)⁻¹) 0)

theorem physical_toLp (f : S) : (physical f).toLp 2 = momentumRep (f.toLp 2) := by
  rw [physical, ContinuousLinearEquiv.trans_apply, fourierCLE_apply, tri_toLp,
    ← SchwartzMap.toLp_fourier_eq]
  rfl

theorem X_physical (f : S) : X (physical f) = physical (P f) := by
  simp only [physical, ContinuousLinearEquiv.trans_apply, fourierCLE_apply, X_tri,
    inv_inv, fourier_P]

theorem P_physical (f : S) : P (physical f) = -physical (X f) := by
  simp only [physical, ContinuousLinearEquiv.trans_apply, fourierCLE_apply, P_tri,
    Complex.ofReal_zero, zero_smul, zero_add, P_fourier, Complex.ofReal_inv, neg_smul,
    smul_neg, inv_smul_smul₀ (Complex.ofReal_ne_zero.mpr (by positivity : (2*π : ℝ) ≠ 0)), map_neg]





end JointEntropy.Path
