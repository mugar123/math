import Conjectures.JointEntropy.LowSupplementRadial
import Conjectures.JointEntropy.GaussPolar
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic

/-! The angular average and factorial moment for each fixed photon level. -/

open Real MeasureTheory
noncomputable section
namespace JointEntropy.GaussPolar
open High

theorem cosine_square {n : ℕ} (hn : 0 < n) :
    (∫ θ, cos (n*θ)^2 ∂angleLaw) = 1/2 := by
  have hn' : 0 < (n:ℝ) := by exact_mod_cast hn
  have h : (∫ θ in -π..π, cos ((2*n)*θ)) = 0 := by
    have hs : sin ((2*n)*π) = 0 := by
      simpa only [Nat.cast_mul,Nat.cast_ofNat] using sin_nat_mul_pi (2*n)
    rw [intervalIntegral.integral_comp_mul_left cos (by positivity : (2*(n:ℝ)) ≠ 0),
      integral_cos, mul_neg, sin_neg, hs, neg_zero, sub_zero, smul_zero]
  rw [angle_integral]
  simp_rw [cos_sq,← mul_assoc 2 (n:ℝ)]
  rw [intervalIntegral.integral_add (continuous_const.intervalIntegrable _ _)
      ((show Continuous (fun θ : ℝ => cos ((2*n)*θ)/2) by fun_prop).intervalIntegrable _ _),
    intervalIntegral.integral_const, intervalIntegral.integral_div, h, smul_eq_mul]
  field_simp
  ring

theorem radial_factorial (n : ℕ) :
    (∫ r, r^n ∂radialLaw) = (n.factorial:ℝ) := by
  have h := expectation (fun r => r^n) (fun _ => 1)
  simp only [mul_one, integral_const, probReal_univ, one_smul, vacuum_integral, R] at h
  exact h.symm.trans (gauss_radius_pow n).2

theorem polarized_variance {n : ℕ} (hn : 0 < n) :
    (∫ z, (2*q n (R z)*cos (n*angle z))^2 ∂vacuumLaw) = 2^(n+1) := by
  have h := expectation (fun r => (4*2^n/(n.factorial:ℝ))*r^n)
    (fun θ => cos (n*θ)^2)
  have he (z) : (2*q n (R z)*cos (n*angle z))^2 =
      (4*2^n/(n.factorial:ℝ))*R z^n * cos (n*angle z)^2 := by
    rw [mul_pow,mul_pow,q_sq n (R_nonneg _),mul_pow]
    ring
  simp_rw [he]
  rw [h,integral_const_mul,radial_factorial,cosine_square hn,div_mul_cancel₀ _ (fact_pos n).ne']
  ring

end JointEntropy.GaussPolar
