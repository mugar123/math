import Mathlib.Analysis.SpecialFunctions.Gaussian.GaussianIntegral
import Mathlib.MeasureTheory.Integral.IntegralEqImproper
import Mathlib.MeasureTheory.Integral.Prod
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
# Vacuum Gaussian moments in Cartesian coordinates

The one-dimensional recurrence follows from integration by parts on the whole
line. Absolute integrability of each monomial times the density justifies the
boundary terms and the passage to the two-dimensional product measure.
-/

open MeasureTheory Real

namespace JointEntropy
noncomputable section

/-- One vacuum quadrature density, with variance 1/2. -/
def g1 (x : ℝ) : ℝ := Real.exp (-(x^2)) / Real.sqrt Real.pi

/-- Vacuum phase-space density with respect to Lebesgue measure on ℝ × ℝ. -/
def gauss (z : ℝ × ℝ) : ℝ := Real.exp (-(z.1^2 + z.2^2)) / Real.pi

/-- Exact moments evaluated by a two-step recurrence. -/
def gm : ℕ → ℝ
  | 0 => 1
  | 1 => 0
  | n+2 => ((n : ℝ) + 1) / 2 * gm n

theorem g1_pos (x : ℝ) : 0 < g1 x :=
  div_pos (Real.exp_pos _) (Real.sqrt_pos_of_pos Real.pi_pos)

theorem gauss_pos (z : ℝ × ℝ) : 0 < gauss z :=
  div_pos (Real.exp_pos _) Real.pi_pos

theorem gauss_eq_g1_mul_g1 (z : ℝ × ℝ) : gauss z = g1 z.1 * g1 z.2 := by
  unfold gauss g1
  rw [neg_add, Real.exp_add, div_mul_div_comm, Real.mul_self_sqrt Real.pi_pos.le]

theorem g1_monomial_integrable (n : ℕ) :
    Integrable (fun x : ℝ => g1 x * x^n) := by
  have hn : (-1 : ℝ) < (n : ℝ) := lt_of_lt_of_le neg_one_lt_zero (Nat.cast_nonneg n)
  have h := integrable_rpow_mul_exp_neg_mul_sq (show (0:ℝ) < 1 from one_pos) hn
  simp only [Real.rpow_natCast, neg_one_mul] at h
  simp_rw [g1, div_mul_eq_mul_div, mul_comm (Real.exp _) _]
  exact h.div_const _

theorem g1_integrable : Integrable g1 := by
  simpa using g1_monomial_integrable 0

theorem g1_integral : (∫ x : ℝ, g1 x) = 1 := by
  have h : (∫ x : ℝ, Real.exp (-(x^2))) = Real.sqrt Real.pi := by
    simpa only [neg_one_mul, div_one] using integral_gaussian 1
  unfold g1
  rw [integral_div, h, div_self (Real.sqrt_pos_of_pos Real.pi_pos).ne']

theorem g1_hasDerivAt (x : ℝ) : HasDerivAt g1 (-2 * (g1 x * x)) x := by
  unfold g1
  convert ((hasDerivAt_pow 2 x).neg.exp.div_const (Real.sqrt Real.pi)) using 1
  norm_num
  ring

/-- The factor n makes this formula valid also for n = 0. -/
theorem g1_monomial_succ (n : ℕ) :
    (∫ x : ℝ, g1 x * x^(n+1)) = (n : ℝ) / 2 * ∫ x : ℝ, g1 x * x^(n-1) := by
  have hleft : (fun x : ℝ => g1 x * ((n : ℝ) * x^(n-1))) =
      fun x : ℝ => (n : ℝ) * (g1 x * x^(n-1)) := by
    funext x
    ring
  have hright : (fun x : ℝ => -2 * (g1 x * x) * x^n) =
      fun x : ℝ => -2 * (g1 x * x^(n+1)) := by
    funext x
    rw [pow_succ]
    ring
  have h := integral_mul_deriv_eq_deriv_mul_of_integrable
    (u := g1) (u' := fun x => -2 * (g1 x * x))
    (v := fun x : ℝ => x^n) (v' := fun x : ℝ => (n : ℝ) * x^(n-1))
    (fun x _ => g1_hasDerivAt x) (fun x _ => hasDerivAt_pow n x)
    (by
      simp only [Pi.mul_def, hleft]
      exact (g1_monomial_integrable (n-1)).const_mul _)
    (by
      simp only [Pi.mul_def, hright]
      exact (g1_monomial_integrable (n+1)).const_mul _)
    (g1_monomial_integrable n)
  rw [hleft, hright, integral_const_mul, integral_const_mul] at h
  linarith

theorem g1_monomial_integral (n : ℕ) :
    (∫ x : ℝ, g1 x * x^n) = gm n := by
  induction n using Nat.twoStepInduction with
  | zero => simp [g1_integral, gm]
  | one => simpa [gm] using g1_monomial_succ 0
  | more n ih _ =>
    rw [g1_monomial_succ (n+1), Nat.add_sub_cancel, ih, Nat.cast_add, Nat.cast_one, gm]

private theorem gauss_monomial_factor (i j : ℕ) :
    (fun z : ℝ × ℝ => gauss z * (z.1^i * z.2^j)) =
    fun z : ℝ × ℝ => (g1 z.1 * z.1^i) * (g1 z.2 * z.2^j) := by
  funext z
  rw [gauss_eq_g1_mul_g1, mul_mul_mul_comm]

theorem gauss_monomial_integrable (i j : ℕ) :
    Integrable (fun z : ℝ × ℝ => gauss z * (z.1^i * z.2^j)) := by
  rw [gauss_monomial_factor, Measure.volume_eq_prod]
  exact (g1_monomial_integrable i).mul_prod (g1_monomial_integrable j)

theorem gauss_monomial_integral (i j : ℕ) :
    (∫ z : ℝ × ℝ, gauss z * (z.1^i * z.2^j)) = gm i * gm j := by
  rw [gauss_monomial_factor, Measure.volume_eq_prod,
    integral_prod_mul (fun x : ℝ => g1 x * x^i) (fun y : ℝ => g1 y * y^j),
    g1_monomial_integral, g1_monomial_integral]

theorem gauss_integrable : Integrable gauss := by
  simpa using gauss_monomial_integrable 0 0

theorem gauss_integral : (∫ z : ℝ × ℝ, gauss z) = 1 := by
  simpa [gm] using gauss_monomial_integral 0 0

end
end JointEntropy
