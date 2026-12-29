import Conjectures.JointEntropy.PathGaussianAffine

/-! Quadratic logarithms of Gaussian columns. The affine momentum
parameters can be read from two point evaluations. In particular these
parameters vary continuously in the Schwartz topology, without making
a choice of phase along a path. -/

open Real MeasureTheory Set
open scoped SchwartzMap
noncomputable section
namespace JointEntropy.Path.Gaussian

variable {f : S}

/-- Intercept in the relation P f = z • X f + w • f. -/
def offset (f : S) : ℂ := P f 0 / f 0

/-- Slope in the same relation. -/
def slope (f : S) : ℂ := P f 1 / f 1 - offset f

theorem parameters (hf : IsGaussian f) {z w : ℂ}
    (h : P f = z • X f + w • f) : slope f = z ∧ offset f = w := by
  have hp (x : ℝ) : P f x / f x = z*x+w := by
    rw [div_eq_iff (hf.ne_zero x), h, add_apply, smul_apply, smul_apply, X_apply,
      smul_eq_mul, smul_eq_mul]
    ring
  simp [slope, offset, hp]

theorem relation (hf : IsGaussian f) :
    P f = slope f • X f + offset f • f ∧ (slope f).im ≠ 0 := by
  obtain ⟨z, w, hz, h⟩ := hf.2
  obtain ⟨hs, ho⟩ := parameters hf h
  rw [hs, ho]
  exact ⟨h, hz⟩

theorem log_density (hf : IsGaussian f) (y : ℝ) :
    log (‖f y‖^2) = log (‖f 0‖^2) - (slope f).im * y^2 - 2*(offset f).im*y := by
  rw [gaussian_formula (relation hf).1 y, norm_mul, Complex.norm_exp, mul_pow,
    log_mul (by positivity) (hf.density_pos 0).ne', log_pow, log_exp,
    Complex.I_mul_re, Complex.add_im, Complex.div_ofNat_im, ← Complex.ofReal_pow]
  simp only [Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im, Nat.cast_ofNat]
  ring

/-- A nonzero Schwartz Gaussian must have a positive quadratic decay
coefficient. Adding the log densities at opposite arguments eliminates
the linear term. -/
theorem slope_pos (hf : IsGaussian f) : 0 < (slope f).im := by
  by_contra! h
  have hs : 0 < -(slope f).im := neg_pos.mpr (lt_of_le_of_ne h (relation hf).2)
  let M := (SchwartzMap.seminorm ℝ 0 0 f)^2
  have hb (x : ℝ) : log (‖f x‖^2) ≤ M-1 :=
    (log_le_sub_one_of_pos (hf.density_pos x)).trans (sub_le_sub
      (pow_le_pow_left₀ (norm_nonneg _) (SchwartzMap.norm_le_seminorm ℝ f x) 2) le_rfl)
  let y := √((M - log (‖f 0‖^2)) / (-(slope f).im))
  have he : y^2 * (-(slope f).im) = M - log (‖f 0‖^2) := by
    unfold y
    rw [Real.sq_sqrt (div_nonneg (by linarith only [hb 0]) hs.le), div_mul_cancel₀ _ hs.ne']
  have h₁ := hb y
  have h₂ := hb (-y)
  rw [log_density hf] at h₁ h₂
  linarith only [h₁, h₂, he]

def center (f : S) : ℝ := -(offset f).im / (slope f).im

def variance (f : S) : ℝ := (2 * (slope f).im)⁻¹

theorem variance_pos (hf : IsGaussian f) : 0 < variance f :=
  inv_pos.mpr (mul_pos (by norm_num) (slope_pos hf))

/-- This density profile includes the actual column weight. -/
theorem density_profile (hf : IsGaussian f) (y : ℝ) :
    ‖f y‖^2 = ‖f (center f)‖^2 * exp (-(y - center f)^2 / (2 * variance f)) := by
  rw [← exp_log (hf.density_pos y), ← exp_log (hf.density_pos (center f)), ← exp_add,
    log_density hf y, log_density hf (center f), center, variance]
  congr 1
  have h := (slope_pos hf).ne'
  field_simp
  ring

/-- A continuous coefficient for quadratic growth of the log density. -/
def logSize (f : S) : ℝ :=
  |log (‖f 0‖^2)| + |(slope f).im| + |(offset f).im|

theorem log_bound (hf : IsGaussian f) (y : ℝ) :
    |log (‖f y‖^2)| ≤ logSize f * (1+y^2) := by
  rw [log_density hf]
  refine (abs_sub _ _).trans ((add_le_add_left (abs_sub _ _) _).trans ?_)
  rw [abs_mul, abs_mul, abs_mul, abs_of_nonneg (sq_nonneg y), abs_of_pos (by norm_num : (0:ℝ) < 2)]
  have hy : 2*|y| ≤ 1+y^2 := by linarith only [sq_nonneg (|y|-1), sq_abs y]
  unfold logSize
  linarith only [mul_nonneg (abs_nonneg (log (‖f 0‖^2))) (sq_nonneg y),
    abs_nonneg (slope f).im, mul_le_mul_of_nonneg_left hy (abs_nonneg (offset f).im)]







end JointEntropy.Path.Gaussian
