import Mathlib.Analysis.MeanInequalities
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-!
For the two printed systems a lower bound for the mean deletion ratio on
fixed-size subsets suffices. The two thresholds are 7/3 (four points) and
2 (five points). This avoids a comparison of roots of varying order.
-/

namespace Kahle.Printed

open Finset

/-- AM–GM expressed in terms of a candidate lower bound for the mean. -/
theorem sum_of_prod {α : Type*} {D : Finset α} {z : α → ℝ} {h : ℝ}
    (hD : 0 < D.card) (hz : ∀ i ∈ D, 0 ≤ z i)
    (hh : 0 ≤ h) (hp : h ^ D.card ≤ ∏ i ∈ D, z i) :
    (D.card : ℝ) * h ≤ ∑ i ∈ D, z i := by
  have hn : 0 < (D.card : ℝ) := by exact_mod_cast hD
  have ha := Real.geom_mean_le_arith_mean D (fun _ => 1) z
    (fun _ _ => zero_le_one) (by simpa using hn) hz
  simp only [Real.rpow_one, one_mul, sum_const, nsmul_eq_mul, mul_one] at ha
  have hm := Real.rpow_le_rpow (pow_nonneg hh D.card) hp (inv_nonneg.mpr hn.le)
  rw [Real.pow_rpow_inv_natCast hh (ne_of_gt hD)] at hm
  rw [mul_comm]
  exact (le_div_iff₀ hn).mp (hm.trans ha)

/-- Compare the current value times the number of deletions with the
lower bound on their sum, after dividing both by the product on the set. -/
def Comparison (r h m : ℝ) : Prop :=
  ∀ x v : ℝ, m ≤ x → m * (m - 1) / 2 ≤ v →
    m * (((m - 1) * (m - 2) / 2) ^ 2 + r * (m - 2) ^ 2 * x + r * v) ≤
    ((m - 2) * (m - 3) / 2) ^ 2 * (m * h) +
      r * (m - 3) ^ 2 * (((m - 1) * h) * x) + r * (((m - 2) * h) * v)

/-- Once the constant coefficient is large enough, the singleton and pair
coefficients also suffice. All the subtractions here are real subtractions. -/
theorem large {r h m : ℝ} (hr : 0 ≤ r) (hh : 2 ≤ h) (hm : 7 ≤ m)
    (hs : (m - 1) ^ 2 ≤ h * (m - 3) ^ 2) : Comparison r h m := by
  intro x v hx hv
  have hm' : 0 ≤ m := by linarith
  have hm₁ : 0 ≤ m - 1 := by linarith
  have hx' := hm'.trans hx
  have hv' : 0 ≤ v := le_trans (by positivity) hv
  have hu : m * (m - 2) ^ 2 ≤ (m - 1) ^ 3 := by
    nlinarith only [sq_nonneg (m - 2), hm]
  have hp : m ≤ (m - 2) * h := by
    nlinarith only [hm, mul_nonneg (show 0 ≤ m - 2 by linarith) (sub_nonneg.mpr hh)]
  linear_combination
    m * (m - 2) ^ 2 / 4 * hs + r * x * hu + r * x * (m - 1) * hs + r * v * hp

/-- At six points the constant term falls short. The surplus in the two
other terms covers it by at least 4/3 per deletion. -/
theorem normalized {m : ℕ} (hm : 6 ≤ m) : Comparison 1 (7 / 3) m := by
  by_cases he : m = 6
  · subst m
    intro x v hx hv
    norm_num at hx hv ⊢
    linarith
  have hm' : (7 : ℝ) ≤ m := by exact_mod_cast show 7 ≤ m by omega
  apply large zero_le_one (by norm_num) hm'
  nlinarith only [sq_nonneg ((m : ℝ) - 7), hm']

theorem literal {r : ℝ} {m : ℕ} (hr : 0 < r) (hm : 8 ≤ m) : Comparison r 2 m := by
  have hm' : (8 : ℝ) ≤ m := by exact_mod_cast hm
  apply large hr.le le_rfl (by linarith)
  nlinarith only [sq_nonneg ((m : ℝ) - 8), hm']

end Kahle.Printed
