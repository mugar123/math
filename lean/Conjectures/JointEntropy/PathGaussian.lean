import Conjectures.JointEntropy.PathUnitaryFourier

/-! A Gaussian Schwartz amplitude can be characterized by a first-order
relation between position and momentum. Integrating that relation fixes the
amplitude everywhere from its value at zero. No choice of complex square root
or global phase is required. -/

open Real MeasureTheory
open Complex (I)
open scoped SchwartzMap
noncomputable section
namespace JointEntropy.Path
open Quantum High

/-- A nonzero amplitude with an affine logarithmic derivative. The intercept
incorporates both the position and momentum translations. -/
def IsGaussian (f : S) : Prop :=
  f ≠ 0 ∧ ∃ z w : ℂ, z.im ≠ 0 ∧ P f = z • X f + w • f

variable {f : S} {z w : ℂ}

/-- The conventional centered form of the position-momentum relation. -/
theorem gaussian_of_centered (hf : f ≠ 0) (hz : z.im ≠ 0) {q p : ℝ}
    (h : P f - (p:ℂ) • f = z • (X f - (q:ℂ) • f)) : IsGaussian f := by
  refine ⟨hf, z, p - z*q, hz, ?_⟩
  rw [sub_eq_iff_eq_add.mp h, smul_sub, smul_smul, sub_smul]
  abel

theorem affine_deriv (h : P f = z • X f + w • f) (x : ℝ) :
    HasDerivAt f (I * (z*x + w) * f x) x := by
  have he := congrArg (fun g : S => g x) h
  simp only [P_apply, add_apply, smul_apply, smul_eq_mul, X_apply] at he
  refine (f.differentiable x).hasDerivAt.congr_deriv ?_
  calc
    deriv f x = I * (-I * deriv f x) := by rw [← mul_assoc, mul_neg,
      Complex.I_mul_I, neg_neg, one_mul]
    _ = _ := by rw [he]; ring

/-- Exact solution of the first-order equation, including the zero solution. -/
theorem gaussian_formula (h : P f = z • X f + w • f) (x : ℝ) :
    f x = Complex.exp (I * (z * x^2 / 2 + w*x)) * f 0 := by
  let g (t : ℝ) := Complex.exp (-(I * (z * t^2 / 2 + w*t))) * f t
  have hg (t : ℝ) : HasDerivAt g 0 t := by
    have d : HasDerivAt (fun y : ℝ => (y : ℂ)) 1 t := by
      simpa using (hasDerivAt_id' t).ofReal_comp
    have e := ((((d.pow 2).const_mul z).div_const 2).add (d.const_mul w)).const_mul I
    refine (e.neg.cexp.fun_mul (affine_deriv h t)).congr_deriv ?_
    norm_num
    ring
  have he := is_const_of_deriv_eq_zero (fun t => (hg t).differentiableAt)
    (fun t => (hg t).deriv) x 0
  have hz : g 0 = f 0 := by simp [g]
  rw [hz] at he
  simp only [g, Complex.exp_neg] at he
  rw [← he, mul_inv_cancel_left₀ (Complex.exp_ne_zero _)]

theorem IsGaussian.ne_zero (hf : IsGaussian f) (x : ℝ) : f x ≠ 0 := by
  obtain ⟨hne, z, w, _, h⟩ := hf
  have h0 : f 0 ≠ 0 := by
    intro he
    apply hne
    ext y
    rw [gaussian_formula h y, he, mul_zero, zero_apply]
  rw [gaussian_formula h x]
  exact mul_ne_zero (Complex.exp_ne_zero _) h0

theorem IsGaussian.density_pos (hf : IsGaussian f) (x : ℝ) : 0 < ‖f x‖^2 :=
  sq_pos_of_pos (norm_pos_iff.mpr (hf.ne_zero x))

theorem IsGaussian.smul (hf : IsGaussian f) {c : ℂ} (hc : c ≠ 0) : IsGaussian (c • f) := by
  obtain ⟨hne, z, w, hz, h⟩ := hf
  refine ⟨smul_ne_zero hc hne, z, w, hz, ?_⟩
  rw [map_smul, map_smul, h, smul_add, smul_comm c z, smul_comm c w]

/-- The oscillator vacuum obeys the annihilation equation. -/
theorem vacuum_annihilation : P (Fock.levelSchwartz 0) = I • X (Fock.levelSchwartz 0) := by
  have h : ⇑(Fock.levelSchwartz 0) = vacuum.ψ := by
    funext x
    rw [Fock.levelSchwartz_apply, level_zero]
  ext x
  rw [P_apply, smul_apply, X_apply, h, smul_eq_mul]
  have d : HasDerivAt vacuum.ψ (↑(-x * v0 x) : ℂ) x := by
    have hd : HasDerivAt v0 (-x * v0 x) x := by simpa [phi] using phi_deriv 0 x
    exact hd.ofReal_comp
  rw [d.deriv]
  simp only [vacuum, normalized]
  push_cast
  ring

theorem gaussian_vacuum : IsGaussian (Fock.levelSchwartz 0) := by
  refine ⟨?_, I, 0, by simp, by rw [vacuum_annihilation, zero_smul, add_zero]⟩
  intro h
  have e := congrArg (fun g : S => g 0) h
  simp only [Fock.levelSchwartz_apply, level_zero, vacuum, normalized, zero_apply,
    Complex.ofReal_eq_zero] at e
  exact (v0_pos 0).ne' e







end JointEntropy.Path
