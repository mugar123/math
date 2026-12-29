import Conjectures.JointEntropy.Certificate
import Mathlib.Analysis.SpecialFunctions.Gaussian.FourierTransform
import Mathlib.MeasureTheory.Integral.IntegralEqImproper

/-!
Fourier moments of the Gaussian with the Wigner convention exp(-2ipy).
All integrals below are with respect to Lebesgue measure on ℝ.
-/

open MeasureTheory Real
open Complex (I)
noncomputable section
namespace JointEntropy.Quantum

/-- Monomials times the Gaussian and a unitary phase. -/
def mode (p : ℝ) (n : ℕ) (y : ℝ) : ℂ :=
  (y : ℂ)^n * (Complex.exp (I * (-2 * p) * y) * Complex.exp (-1 * (y : ℂ)^2))

lemma mode_norm (p : ℝ) (n : ℕ) (y : ℝ) :
    ‖mode p n y‖ = |y^n * exp (-1 * y^2)| := by
  simp only [mode, norm_mul, norm_pow, Complex.norm_real, Complex.norm_exp,
    ← Complex.ofReal_pow, abs_mul, abs_pow, Real.norm_eq_abs, Real.abs_exp]
  simp [pow_two]

lemma mode_integrable (p : ℝ) (n : ℕ) : Integrable (mode p n) := by
  rw [← integrable_norm_iff (by unfold mode; fun_prop)]
  simp_rw [mode_norm]
  simpa only [Real.rpow_natCast] using
    (integrable_rpow_mul_exp_neg_mul_sq (show (0:ℝ) < 1 by norm_num)
      (show (-1:ℝ) < (n : ℝ) by linarith [Nat.cast_nonneg (α := ℝ) n])).abs

lemma mode_deriv (p : ℝ) (n : ℕ) (y : ℝ) :
    HasDerivAt (mode p n) ((n : ℂ) * mode p (n-1) y +
      (I * (-2 * p)) * mode p n y - 2 * mode p (n+1) y) y := by
  have d : HasDerivAt (fun x : ℝ => (x : ℂ)) 1 y := by
    simpa using (hasDerivAt_id' y).ofReal_comp
  have e := (d.const_mul (I * (-2 * p))).cexp
  have g := ((d.pow 2).const_mul (-1)).cexp
  convert! (d.pow n).mul (e.mul g) using 1
  unfold mode
  simp only [Pi.mul_apply, Pi.pow_apply, pow_succ, Nat.cast_ofNat, Nat.reduceSub]
  ring

def fm (p : ℝ) (n : ℕ) := ∫ y, mode p n y

theorem fm_succ (p : ℝ) (n : ℕ) :
    fm p (n+1) = ((n:ℂ)/2) * fm p (n-1) - I*p * fm p n := by
  have h₀ := (mode_integrable p (n-1)).const_mul (n:ℂ)
  have h₁ := (mode_integrable p n).const_mul (I * (-2 * p))
  have h₂ := (mode_integrable p (n+1)).const_mul (2:ℂ)
  have h := integral_eq_zero_of_hasDerivAt_of_integrable (mode_deriv p n)
    ((h₀.add h₁).sub h₂) (mode_integrable p n)
  erw [integral_sub (h₀.add h₁) h₂, integral_add h₀ h₁] at h
  simp only [integral_const_mul] at h
  unfold fm
  linear_combination -h / 2

theorem fm_zero (p : ℝ) : fm p 0 = ↑(√π * exp (-p^2)) := by
  unfold fm mode
  simp only [pow_zero, one_mul]
  rw [fourierIntegral_gaussian (show 0 < (1:ℂ).re by simp), div_one,
    Complex.ofReal_mul, Complex.ofReal_exp, Real.sqrt_eq_rpow,
    Complex.ofReal_cpow pi_pos.le]
  push_cast
  ring_nf

theorem fm_one (p : ℝ) : fm p 1 = -I * p * fm p 0 := by
  simpa [neg_mul] using fm_succ p 0

theorem fm_two (p : ℝ) : fm p 2 = (1/2 - (p : ℂ)^2) * fm p 0 := by
  rw [fm_succ p 1, fm_one]
  norm_num
  ring_nf
  rw [Complex.I_sq]
  ring

theorem fm_three (p : ℝ) : fm p 3 = I * ((p:ℂ)^3 - 3/2 * p) * fm p 0 := by
  rw [fm_succ p 2]
  norm_num
  rw [fm_two, fm_one]
  ring

theorem fm_four (p : ℝ) :
    fm p 4 = ((p : ℂ)^4 - 3 * (p : ℂ)^2 + 3/4) * fm p 0 := by
  rw [fm_succ p 3]
  norm_num
  rw [fm_three, fm_two]
  ring_nf
  rw [Complex.I_sq]
  ring

theorem fm_five (p : ℝ) :
    fm p 5 = -I * ((p : ℂ)^5 - 5 * (p : ℂ)^3 + 15/4 * p) * fm p 0 := by
  rw [fm_succ p 4]
  norm_num
  rw [fm_four, fm_three]
  ring

theorem fm_six (p : ℝ) :
    fm p 6 = (-(p : ℂ)^6 + 15/2 * (p : ℂ)^4 - 45/4 * (p : ℂ)^2 + 15/8) * fm p 0 := by
  rw [fm_succ p 5]
  norm_num
  rw [fm_five, fm_four]
  ring_nf
  rw [Complex.I_sq]
  ring

end JointEntropy.Quantum
