import Mathlib.Tactic.LinearCombination
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
open Real
open Set
namespace JointEntropy
noncomputable section

def F (x : ℝ) := x * log x - (x-1) - (x-1)^2/2 + (x-1)^3/6
def G (x : ℝ) := log x - (x-1) + (x-1)^2/2

lemma diffG {x : ℝ} (hx : 0 < x) :
    HasDerivAt G ((x-1)^2 / x) x := by
  have h := (hasDerivAt_id' x).sub_const (1:ℝ)
  unfold G
  convert ((Real.hasDerivAt_log hx.ne').sub h).add ((h.pow 2).div_const 2) using 1
  field_simp
  ring

lemma diffF {x : ℝ} (hx : 0 < x) : HasDerivAt F (G x) x := by
  have h := (hasDerivAt_id' x).sub_const (1:ℝ)
  have hl := (hasDerivAt_id' x).mul (Real.hasDerivAt_log hx.ne')
  unfold F G
  convert ((hl.sub h).sub ((h.pow 2).div_const 2)).add ((h.pow 3).div_const 6) using 1
  field_simp
  ring

/- This remainder bound works even in the far tails. -/
theorem cubic_entropy {x : ℝ} (hx : 0 < x) :
    (x-1)^2/2 - (x-1)^3/6 ≤ x * log x - (x-1) := by
  have g : MonotoneOn G (Ioi 0) := by
    refine monotoneOn_of_deriv_nonneg (convex_Ioi 0)
      (fun a ha => (diffG ha).continuousAt.continuousWithinAt)
      (fun a ha => (diffG (interior_subset ha)).differentiableAt.differentiableWithinAt) ?_
    intro a ha
    have h : 0 < a := interior_subset ha
    rw [(diffG h).deriv]
    positivity
  have g1 : G 1 = 0 := by norm_num [G]
  have f1 : F 1 = 0 := by norm_num [F]
  have f : 0 ≤ F x := by
    rcases le_total 1 x with h|h
    · have hpos : ∀ a ∈ Icc 1 x, (0:ℝ) < a := fun a ha => lt_of_lt_of_le one_pos ha.1
      have m : MonotoneOn F (Icc 1 x) := by
        refine monotoneOn_of_deriv_nonneg (convex_Icc 1 x)
          (fun a ha => (diffF (hpos a ha)).continuousAt.continuousWithinAt)
          (fun a ha => (diffF (hpos a (interior_subset ha))).differentiableAt.differentiableWithinAt) ?_
        intro a ha
        have ha' := interior_subset ha
        rw [(diffF (hpos a ha')).deriv, ← g1]
        exact g (show (1:ℝ) ∈ Ioi 0 by norm_num) (hpos a ha') ha'.1
      exact f1 ▸ m (left_mem_Icc.mpr h) (right_mem_Icc.mpr h) h
    · have hpos : ∀ a ∈ Icc x 1, (0:ℝ) < a := fun a ha => lt_of_lt_of_le hx ha.1
      have m : AntitoneOn F (Icc x 1) := by
        refine antitoneOn_of_deriv_nonpos (convex_Icc x 1)
          (fun a ha => (diffF (hpos a ha)).continuousAt.continuousWithinAt)
          (fun a ha => (diffF (hpos a (interior_subset ha))).differentiableAt.differentiableWithinAt) ?_
        intro a ha
        have ha' := interior_subset ha
        rw [(diffF (hpos a ha')).deriv, ← g1]
        exact g (hpos a ha') (show (1:ℝ) ∈ Ioi 0 by norm_num) ha'.2
      exact f1 ▸ m (left_mem_Icc.mpr h) (right_mem_Icc.mpr h) h
  unfold F at f
  linarith

/- Pointwise entropy inequality for mixing two positive densities. -/
theorem mixture {a b u v : ℝ} (ha : 0 < a) (hb : 0 < b) (hu : 0 < u) (hv : 0 < v) :
    -(a*u+b*v) * log (a*u+b*v) ≤
      a*(-u * log u) + b*(-v * log v) - a*u*log a - b*v*log b := by
  have h₁ := Real.log_le_log (mul_pos ha hu) (le_add_of_nonneg_right (mul_pos hb hv).le)
  have h₂ := Real.log_le_log (mul_pos hb hv) (le_add_of_nonneg_left (mul_pos ha hu).le)
  rw [Real.log_mul ha.ne' hu.ne'] at h₁
  rw [Real.log_mul hb.ne' hv.ne'] at h₂
  linarith only [mul_le_mul_of_nonneg_left h₁ (mul_pos ha hu).le,
    mul_le_mul_of_nonneg_left h₂ (mul_pos hb hv).le]

def A (R : ℝ) := -2 + 6*R - 6*R^2 + 4/3*R^3
def T : ℝ := 1/1000000
def P : ℝ := 1/1000000000000

theorem physical {t : ℝ} (ht : 0 < t) (h : t ≤ T) :
    0 < (1-t)*t - 7*t/8 := by
  unfold T at h
  nlinarith

/- u is the interference term, including the angular cosine. -/
theorem wigner_margin {R t u : ℝ} (hR : 0 ≤ R) (ht : 0 < t) (h : t ≤ T)
    (hu : u^2 ≤ 14/3*t*R^3) :
    1/20 < 1 + t*A R + u := by
  have h₁ : -u ≤ 5/4*t*R^3 + 14/15 := by
    apply le_of_sq_le_sq _ (by positivity)
    nlinarith only [hu, sq_nonneg (5/4*t*R^3 - 14/15)]
  have h₂ : -4610 ≤ A R - 5/4*R^3 := by
    unfold A
    nlinarith only [hR, mul_nonneg (sq_nonneg (R - 48)) (show 0 ≤ R+24 by linarith)]
  unfold T at h
  linarith [mul_le_mul_of_nonneg_left h₂ ht.le]

theorem wigner_positive {R t u : ℝ} (hR : 0 ≤ R) (ht : 0 < t) (h : t ≤ T)
    (hu : u^2 ≤ 14/3*t*R^3) :
    0 < 1 + t*A R + u :=
  lt_trans (by norm_num : (0:ℝ) < 1/20) (wigner_margin hR ht h hu)

/- Q is the moment table of a positive measure. We verify the polynomial
   expansions at a point (Q j = r^j) and their integrated values after
   substituting the unit exponential moments Q j = j!. -/
def moments (Q : ℕ → ℝ) : ℝ × ℝ × ℝ × ℝ × ℝ :=
  ( -2*Q 0 + 6*Q 1 - 6*Q 2 + 4/3*Q 3,
    -2*Q 1 + 6*Q 2 - 6*Q 3 + 4/3*Q 4,
    16/9*Q 6 - 16*Q 5 + 52*Q 4 - 232/3*Q 3 + 60*Q 2 - 24*Q 1 + 4*Q 0,
    64/27*Q 9 - 32*Q 8 + 176*Q 7 - 1544/3*Q 6 + 888*Q 5 - 960*Q 4 +
       664*Q 3 - 288*Q 2 + 72*Q 1 - 8*Q 0,
    4/3*Q 6 - 6*Q 5 + 6*Q 4 - 2*Q 3 )

theorem expand_moments (r : ℝ) :
    moments (fun j => r^j) = (A r, r*A r, (A r)^2, (A r)^3, r^3*A r) := by
  simp only [moments, A, Prod.mk.injEq]
  repeat' first | constructor | ring1

theorem factorial_moments :
    moments (fun j => (Nat.factorial j : ℝ)) = (0, 6, 244, 173392, 372) := by
  norm_num [moments, Nat.factorial]

theorem angular_expansion (t v a : ℝ) :
    ((t*a+v)^2 + (t*a-v)^2)/2 = t^2*a^2 + v^2 ∧
    ((t*a+v)^3 + (t*a-v)^3)/2 = t^3*a^3 + 3*t*a*v^2 := by
  constructor <;> ring

def seedBound (t : ℝ) := t - 312*t^2 - 86696/3*t^3
theorem seed_reduction (t : ℝ) :
    (244*t^2 + 7/3*t*6)/2 - (173392*t^3 + 3*t*(7/3*t)*372)/6 - 6*t =
    seedBound t := by unfold seedBound; ring

def binary (p : ℝ) := -p*log p - (1-p)*log (1-p)
lemma log_lower {x : ℝ} (hx : 0 < x) : 1 - x⁻¹ ≤ log x := by
  have h := Real.log_le_sub_one_of_pos (inv_pos.mpr hx)
  rw [Real.log_inv] at h
  linarith

/-- A lower Taylor sum for the exponential gives a rational logarithm cap. -/
theorem log_ten_bound : log 10 < 2303/1000 := by
  apply (Real.log_lt_iff_lt_exp (by norm_num : (0:ℝ) < 10)).2
  apply lt_of_lt_of_le _ (Real.sum_le_exp_of_nonneg (by norm_num : (0:ℝ) ≤ 2303/1000) 10)
  norm_num [Finset.sum_range_succ, Nat.factorial]

theorem binary_upper : binary P ≤ (1 + 12*(2303/1000)) * P := by
  have h₁ : 0 < 1 - P := by norm_num [P]
  have h₂ : -(1-P)*log (1-P) ≤ P := by
    have h := mul_le_mul_of_nonneg_left (log_lower h₁) h₁.le
    rw [mul_sub, mul_one, mul_inv_cancel₀ h₁.ne'] at h
    linarith
  have h₃ : log P = -12*log 10 := by
    rw [show P = ((10:ℝ)^12)⁻¹ by norm_num [P], Real.log_inv, Real.log_pow]
    norm_num
  unfold binary
  rw [h₃]
  unfold P at *
  linarith only [log_ten_bound, h₂]

def b : ℝ := 1/2+3*(1-P)*T
def ratio : ℝ := (b+1)^2/(b*(b+2))

/-- Every omitted term is nonnegative. This also covers the zero argument. -/
theorem odd_log_lower {a : ℝ} (ha : 0 ≤ a) (n : ℕ) :
    (∑ k ∈ Finset.range n, (2 : ℝ) * (1 / (2 * k + 1)) *
        (a / (a + 2)) ^ (2 * k + 1)) ≤ log (1 + a) :=
  sum_le_hasSum _ (fun k _ => by positivity) (Real.hasSum_log_one_add ha)

/-- Eight terms of the odd-power logarithm series suffice. -/
theorem correction_lower :
    2938917324/10000000000 < log ratio / 2 := by
  have h := odd_log_lower (show 0 ≤ ratio - 1 by norm_num [ratio,b,T,P]) 8
  rw [add_sub_cancel] at h
  apply (lt_div_iff₀ (by norm_num : (0:ℝ) < 2)).2
  apply lt_of_lt_of_le _ h
  norm_num [Finset.sum_range_succ, ratio, b, T, P]

/- The two means are -p*d and (1-p)*d in each coordinate. -/
theorem between_means {p d : ℝ} (hd : p*(1-p)*d^2 = 1) :
    (1-p)*(-p*d)+p*((1-p)*d) = 0 ∧
    (1-p)*(-p*d)^2+p*((1-p)*d)^2 = 1 := by
  constructor
  · ring
  · linear_combination hd

theorem determinant (w : ℝ) : (w+1)^2 - 1 = w*(w+2) := by ring

/-- Finite witness. The inputs are the lower estimates derived in the
    accompanying proof by integration and Gaussian entropy maximization. -/
theorem witness_margins {DW D3 : ℝ}
    (hW : (1-P)*seedBound T - binary P ≤ DW)
    (h3 : log ratio / 2 - (1-P)*log (1+6*T) - 2*binary P ≤ D3) :
    9996593/10000000000000 < DW ∧ 2938857323/10000000000 < D3 := by
  have hw := binary_upper
  have hl := correction_lower
  have hg := mul_le_mul_of_nonneg_left
    (Real.log_le_sub_one_of_pos (show 0 < 1+6*T by norm_num [T]))
    (show 0 ≤ 1 - P by norm_num [P])
  constructor
  · apply lt_of_lt_of_le _ hW
    have hc : 9996593/10000000000000 < (1-P)*seedBound T - (1+12*(2303/1000))*P := by
      norm_num [P, T, seedBound]
    linarith only [hc, hw]
  · apply lt_of_lt_of_le _ h3
    have hc : 2938857323/10000000000 < 2938917324/10000000000 - (1-P)*(1+6*T-1) - 2*((1+12*(2303/1000))*P) := by
      norm_num [ratio, b, T, P]
    linarith only [hc, hg, hl, hw]

end
end JointEntropy
