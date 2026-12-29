import Conjectures.JointEntropy.GaussPolar
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic

/-!
# Angular averages of the cubic interference term

The expression below agrees with the Cartesian term in seedZ, including
at the origin. Uniform angular averaging kills every odd power.
-/

open MeasureTheory Real Set
open Complex (I)
noncomputable section
namespace JointEntropy.GaussPolar
open High (R angle R_nonneg)

/-- The argument r is the squared radius. -/
def U (t r θ : ℝ) : ℝ := √(14/3*t) * ((√r)^3 * cos (3*θ))

theorem U_rpow (t : ℝ) {r : ℝ} (hr : 0 ≤ r) (θ : ℝ) :
    U t r θ = √(14*t/3) * r^((3:ℝ)/2) * cos (3*θ) := by
  rw [U, rpow_div_two_eq_sqrt _ hr, show 14/3*t = 14*t/3 by ring,
    show (3:ℝ) = ↑(3:ℕ) by norm_num, rpow_natCast, mul_assoc]

theorem cubic_polar (z : ℝ × ℝ) :
    z.1^3 - 3*z.1*z.2^2 = (√(R z))^3 * cos (3*angle z) := by
  let v := (z.1 : ℂ) + I*z.2
  have hh : ‖v‖ = √(R z) := by
    unfold v
    rw [mul_comm I, Complex.norm_def, Complex.normSq_add_mul_I, R]
  have hc : (v^3).re = z.1^3 - 3*z.1*z.2^2 := by
    simp [v, pow_succ]
    ring
  rw [← hc, High.pow_re, hh]
  norm_num [v, angle]

theorem seedZ_polar (t : ℝ) (z : ℝ × ℝ) :
    seedZ t z = t * A (R z) + U t (R z) (angle z) := by
  rw [seedZ, cubic_polar, U]
  rfl

theorem U_antiperiodic (t r θ : ℝ) : U t r (θ + π) = -U t r θ := by
  rw [U, U, show 3*(θ+π) = 3*θ + π + 2*π by ring, cos_add_two_pi, cos_add_pi,
    mul_neg, mul_neg]

theorem U_power_integrable (t r : ℝ) (k : ℕ) :
    Integrable (fun θ => U t r θ ^ k) angleLaw := by
  have hc : Continuous (fun θ => U t r θ ^ k) := by unfold U; fun_prop
  exact (hc.intervalIntegrable (-π) π).1.smul_measure ENNReal.ofReal_ne_top

/-- All odd angular moments vanish by cancellation of the two semicircles. -/
theorem U_odd (t r : ℝ) {k : ℕ} (hk : Odd k) :
    (∫ θ, U t r θ ^ k ∂angleLaw) = 0 := by
  let f (θ : ℝ) := U t r θ ^ k
  have hc : Continuous f := by unfold f U; fun_prop
  have he : (fun θ => f (θ+π)) = fun θ => -f θ := by
    funext θ
    dsimp only [f]
    rw [U_antiperiodic, hk.neg_pow]
  have hs := intervalIntegral.integral_comp_add_right (a := -π) (b := 0) f π
  rw [he, intervalIntegral.integral_neg, neg_add_cancel, zero_add] at hs
  rw [angle_integral]
  change (2*π)⁻¹ * (∫ θ in -π..π, f θ) = 0
  rw [← intervalIntegral.integral_add_adjacent_intervals
    (hc.intervalIntegrable (-π) 0) (hc.intervalIntegrable 0 π), ← hs, add_neg_cancel, mul_zero]

private theorem triple_cos_sq :
    (∫ θ in -π..π, cos (3*θ)^2) = π := by
  have h : (∫ θ in -π..π, cos (6*θ)) = 0 := by
    have hs : sin (6*π) = 0 := by simpa using sin_nat_mul_pi 6
    rw [intervalIntegral.integral_comp_mul_left cos (by norm_num : (6:ℝ) ≠ 0), integral_cos,
      mul_neg, sin_neg, hs, neg_zero, sub_zero, smul_zero]
  simp_rw [cos_sq, show ∀ θ : ℝ, 2*(3*θ) = 6*θ by intro θ; ring]
  rw [intervalIntegral.integral_add (continuous_const.intervalIntegrable _ _)
      ((show Continuous (fun θ : ℝ => cos (6*θ)/2) by fun_prop).intervalIntegrable _ _),
    intervalIntegral.integral_const, intervalIntegral.integral_div, h, smul_eq_mul]
  ring

/-- The angular second moment at every nonnegative squared radius. -/
theorem U_square {t r : ℝ} (ht : 0 ≤ t) (hr : 0 ≤ r) :
    (∫ θ, U t r θ ^ 2 ∂angleLaw) = 7*t*r^3/3 := by
  have hh (θ) : U t r θ ^ 2 = (14/3*t*r^3) * cos (3*θ)^2 := by
    rw [U, mul_pow, sq_sqrt (by positivity), mul_pow, ← pow_mul, Nat.mul_comm 3 2,
      pow_mul, sq_sqrt hr, ← mul_assoc]
  rw [angle_integral]
  simp_rw [hh]
  rw [intervalIntegral.integral_const_mul, triple_cos_sq]
  field_simp
  ring








end JointEntropy.GaussPolar
