import Mathlib.Analysis.SpecialFunctions.Trigonometric.DerivHyp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Erdős 688. Local inequality (C6) for the potential of the two bands. -/
namespace Erdos688.HalfEnergy
noncomputable section
open Real

def potential (t : ℝ) : ℝ := t * (4 - (4+t)*exp (-t)) / 3

theorem boundary (h : ℝ) (hh : 0 ≤ h) :
    2 - h ≤ (2+h)*exp (-h) := by
  let G := fun x : ℝ => (2+x)*exp (-x) - (2-x)
  have hd (x : ℝ) : HasDerivAt G
      ((0+1)*exp (-x) + (2+x)*(exp (-x)*(-1)) - (0-1)) x := by
    exact (((hasDerivAt_const x (2:ℝ)).add (hasDerivAt_id' x)).mul
      ((hasDerivAt_id' x).neg.exp)).sub ((hasDerivAt_const x (2:ℝ)).sub (hasDerivAt_id' x))
  have hg : Monotone G := by
    apply monotone_of_deriv_nonneg (fun x => (hd x).differentiableAt)
    intro x
    rw [(hd x).deriv]
    have he := mul_le_mul_of_nonneg_right (add_one_le_exp x) (exp_pos (-x)).le
    rw [← exp_add, add_neg_cancel, exp_zero] at he
    linarith only [he]
  have hw := hg hh
  have hz : G 0 = 0 := by simp [G]
  rw [hz] at hw
  exact sub_nonneg.mp hw

def scaled (t h : ℝ) :=
  t*(4+t) - ((t+h)*(4+(t+h))*exp (-h) + (t-h)*(4+(t-h))*exp h)/2

theorem scaled_bound (t h : ℝ) (hh : 0 ≤ h) (ht : h ≤ t) :
    scaled t h ≤ 3*h^2 := by
  have edge : scaled h h ≤ 3*h^2 := by
    unfold scaled
    linarith only [mul_le_mul_of_nonneg_left (boundary h hh) hh]
  have h1 : 0 ≤ 1 - exp (-h) := sub_nonneg.mpr (exp_le_one_iff.mpr (by linarith))
  have h2 : 0 ≤ exp h - 1 - h := by linarith only [add_one_le_exp h]
  have h3 : 0 ≤ exp h + exp (-h) - 2 := by
    linarith only [add_one_le_exp h,add_one_le_exp (-h)]
  have he : exp h * exp (-h) = 1 := by rw [← exp_add, add_neg_cancel, exp_zero]
  have e : scaled h h - scaled t h =
      2 * (t-h) * (1-exp (-h)) * (exp h - 1 - h) +
      (t-h)^2 * (exp h + exp (-h) - 2)/2 := by
    unfold scaled
    linarith only [congrArg (fun z : ℝ => 2 * (t-h) * z) he]
  apply le_trans _ edge
  apply sub_nonneg.mp
  rw [e]
  exact add_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (by norm_num)
    (sub_nonneg.mpr ht)) h1) h2)
    (div_nonneg (mul_nonneg (sq_nonneg _) h3) (by norm_num))

theorem increment_nonneg (t h : ℝ) (hh : 0 ≤ h) (ht : h ≤ t) :
    (potential (t+h)+potential (t-h))/2-potential t ≤ exp (-t)*h^2 := by
  have hk := mul_le_mul_of_nonneg_left (scaled_bound t h hh ht) (exp_pos (-t)).le
  unfold potential
  unfold scaled at hk
  rw [show -(t+h) = -t + -h by ring, show -(t-h) = -t+h by ring, exp_add, exp_add]
  linarith only [hk]

theorem increment (t h : ℝ) (ht : |h| ≤ t) :
    (potential (t+h)+potential (t-h))/2-potential t ≤ exp (-t)*h^2 := by
  rcases le_total 0 h with ha | ha
  · exact increment_nonneg t h ha ((le_abs_self h).trans ht)
  · have hh := increment_nonneg t (-h) (neg_nonneg.mpr ha) ((neg_le_abs h).trans ht)
    rw [sub_neg_eq_add, ← sub_eq_add_neg, neg_sq, add_comm (potential (t-h))] at hh
    exact hh

end
end Erdos688.HalfEnergy
