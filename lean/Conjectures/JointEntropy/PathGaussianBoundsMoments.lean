import Conjectures.JointEntropy.PathGaussianBoundsCompact

/-! The two Gaussian profile parameters are the actual first and
centered second moments after division by the column mass. -/

open Real MeasureTheory
open scoped SchwartzMap
noncomputable section
namespace JointEntropy.Path.Gaussian

variable {f : S} {B : ℝ}

private theorem integrable_square (g : S) : Integrable (fun y => ‖g y‖^2) :=
  (memLp_two_iff_integrable_sq_norm g.continuous.aestronglyMeasurable).mp
    (g.memLp 2 volume)

private theorem integrable_moments (g : S) (m : ℝ) :
    Integrable (fun y => (y-m) * ‖g y‖^2) ∧
    Integrable (fun y => (y-m)^2 * ‖g y‖^2) := by
  let v := X g - (m:ℂ) • g
  have he (y : ℝ) : ‖v y‖ = |y-m| * ‖g y‖ := by
    rw [show v y = ((y-m : ℝ):ℂ) * g y by
      simp only [v, sub_apply, X_apply, smul_apply, smul_eq_mul, Complex.ofReal_sub, sub_mul]]
    rw [norm_mul, Complex.norm_real, Real.norm_eq_abs]
  constructor
  · have hc : Continuous (fun y => (y-m) * ‖g y‖^2) := by fun_prop
    apply (integrable_norm_iff hc.aestronglyMeasurable).mp
    refine ((v.memLp 2 volume).norm.integrable_mul
      (g.memLp 2 volume).norm).congr (ae_of_all _ fun y => ?_)
    rw [Pi.mul_apply, he]
    dsimp only
    rw [Real.norm_eq_abs, abs_mul, abs_of_nonneg (sq_nonneg ‖g y‖), sq, mul_assoc]
  · refine (integrable_square v).congr (ae_of_all _ fun y => ?_)
    dsimp only
    rw [he, mul_pow, sq_abs]

theorem density_deriv (hf : IsGaussian f) (y : ℝ) :
    HasDerivAt (fun x => ‖f x‖^2) (-(variance f)⁻¹ * ((y-center f) * ‖f y‖^2)) y := by
  have h := density_profile hf
  rw [funext h, h y]
  refine (((((hasDerivAt_id' y).sub_const (center f)).pow 2).neg.div_const
    (2 * variance f)).exp.const_mul (‖f (center f)‖^2)).congr_deriv ?_
  norm_num
  ring

def weight (f : S) := ∫ y, ‖f y‖^2

theorem weight_pos (hf : IsGaussian f) : 0 < weight f := by
  apply (integral_pos_iff_support_of_nonneg (fun _ => sq_nonneg _) (integrable_square f)).mpr
  rw [Function.support_eq_univ (fun y => (hf.density_pos y).ne')]
  simp

def normalizedMean (f : S) := (∫ y, y * ‖f y‖^2) / weight f

def normalizedVariance (f : S) := (∫ y, (y-normalizedMean f)^2 * ‖f y‖^2) / weight f

/-- Integrating the derivative of the density identifies its center. -/
theorem mean_eq (hf : IsGaussian f) : normalizedMean f = center f := by
  have hi := integrable_square f
  have h := integral_eq_zero_of_hasDerivAt_of_integrable (density_deriv hf)
    ((integrable_moments f (center f)).1.const_mul _) hi
  rw [integral_const_mul] at h
  have hz := (mul_eq_zero.mp h).resolve_left (neg_ne_zero.mpr (inv_ne_zero (variance_pos hf).ne'))
  have hy : Integrable (fun y => y * ‖f y‖^2) := by
    simpa only [sub_zero] using (integrable_moments f 0).1
  simp only [sub_mul] at hz
  rw [integral_sub hy (hi.const_mul _), integral_const_mul, sub_eq_zero] at hz
  exact (div_eq_iff (weight_pos hf).ne').mpr hz

/-- Integrating the derivative of (y − center) times the density identifies
the variance, for any nonzero weight. -/
theorem variance_eq (hf : IsGaussian f) : normalizedVariance f = variance f := by
  have hd (y : ℝ) : HasDerivAt (fun x => (x-center f) * ‖f x‖^2)
      (‖f y‖^2 - (variance f)⁻¹ * ((y-center f)^2 * ‖f y‖^2)) y := by
    refine (((hasDerivAt_id' y).sub_const _).fun_mul (density_deriv hf y)).congr_deriv ?_
    ring
  obtain ⟨hi, hj⟩ := integrable_moments f (center f)
  have h := integral_eq_zero_of_hasDerivAt_of_integrable hd
    ((integrable_square f).sub (hj.const_mul _)) hi
  rw [integral_sub (integrable_square f) (hj.const_mul _), integral_const_mul, sub_eq_zero] at h
  rw [normalizedVariance, mean_eq hf, div_eq_iff (weight_pos hf).ne', weight, h,
    mul_inv_cancel_left₀ (variance_pos hf).ne']

theorem Bounds.moments (h : Bounds f B) :
    |normalizedMean f| ≤ B ∧ B⁻¹ ≤ normalizedVariance f ∧ normalizedVariance f ≤ B := by
  rw [mean_eq h.gaussian, variance_eq h.gaussian]
  exact ⟨h.center_le, h.variance_ge, h.variance_le⟩






end JointEntropy.Path.Gaussian
