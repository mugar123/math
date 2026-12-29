import Conjectures.JointEntropy.CovMatrix
import Mathlib.Topology.Order.IntermediateValue

/-! Section 4. Scalar optimization at fixed mean energy.
We use the exact rational expression exp (2 (I_G - G)) and factor
the gap to its maximum. The proof uses no differentiation. -/

open Real Set
noncomputable section
namespace JointEntropy.Energy

def cubic (S x : ℝ) : ℝ := 8*x^3 - 12*S*x^2 + S

lemma cubic_diff (S x y : ℝ) :
    cubic S x - cubic S y =
      (y-x)*(6*((S-x)+(S-y))*(x+y) - 2*(x-y)^2) := by
  unfold cubic
  ring

lemma cubic_decreases {S x y : ℝ} (hS : 1/2 < S) (hx : 0 ≤ x)
    (hxy : x < y) (hy : y ≤ 1/2) : cubic S y < cubic S x := by
  rw [← sub_pos, cubic_diff]
  apply mul_pos (sub_pos.mpr hxy)
  have hh : 0 < (y-x)*(x+y) := by exact mul_pos (by linarith) (by linarith)
  have h : 0 ≤ ((S-x)+(S-y)-(y-x))*(x+y) := mul_nonneg (by linarith) (by linarith)
  nlinarith only [hh,h,mul_nonneg hx (sub_nonneg.mpr hxy.le)]

theorem exists_unique_root {S : ℝ} (hS : 1/2 < S) :
    ∃! r : ℝ, r ∈ Ioo (0:ℝ) (1/2) ∧ cubic S r = 0 := by
  have h0 : 0 < cubic S 0 := by unfold cubic; linarith
  have h1 : cubic S (1/2) < 0 := by unfold cubic; linarith
  have hc : ContinuousOn (cubic S) (Icc 0 (1/2)) := by unfold cubic; fun_prop
  obtain ⟨r,⟨hr,hr'⟩,he⟩ := intermediate_value_Icc' (by norm_num : (0:ℝ) ≤ 1/2)
    hc (show 0 ∈ Icc _ _ from ⟨h1.le,h0.le⟩)
  have hr0 : 0 < r := hr.lt_of_ne (by rintro rfl; linarith)
  have hr1 : r < 1/2 := hr'.lt_of_ne (by rintro rfl; linarith)
  refine ⟨r, ⟨⟨hr0, hr1⟩, he⟩, ?_⟩
  rintro t ⟨⟨ht,ht'⟩,hz⟩
  rcases lt_trichotomy t r with h|h|h
  · linarith [cubic_decreases hS ht.le h hr']
  · exact h
  · linarith [cubic_decreases hS hr h ht'.le]

lemma root_positive {S r : ℝ} (hS : 1/2 < S) (hr : 0 < r) (hz : cubic S r = 0) :
    0 < 12*r^2-1 := by
  have hp : 0 < S := by linarith
  have he : S*(12*r^2-1) = 8*r^3 := by unfold cubic at hz; linarith
  exact pos_of_mul_pos_right (he.symm ▸ (by positivity : 0 < 8*r^3)) hp.le

theorem root_physical {S r : ℝ} (hS : 1/2 < S) (hr : 0 < r)
    (hu : r < 1/2) (hz : cubic S r = 0) : 1/4 < r*(2*S-r) := by
  have hd := root_positive hS hr hz
  have he : (r*(2*S-r)-1/4)*(12*r^2-1) = (1-4*r^2)^2/4 := by
    unfold cubic at hz
    linear_combination -2*r*hz
  have hp : 0 < 1-4*r^2 := by nlinarith
  exact sub_pos.mp (pos_of_mul_pos_left (he.symm ▸ (by positivity : 0 < (1-4*r^2)^2/4)) hd.le)

def gapPoly (r m : ℝ) :=
  2*r + m*(1-6*r^2-8*r^4) + 4*r*(1-4*r^2)*m^2 - 2*(12*r^2-1)*m^3

lemma gapPoly_positive {r m : ℝ} (hr : 0 < r) (hu : r < 1/2)
    (hd : 0 < 12*r^2-1) (hm : 0 < m) (hm' : m ≤ 1/2) : 0 < gapPoly r m := by
  have ha : 0 < 1-4*r^2 := by nlinarith
  have hb : 0 < 1-2*r := by linarith
  have hc : 0 ≤ 1-4*m^2 := by nlinarith
  have he : 0 ≤ 1-2*m := by linarith
  have h : gapPoly r m =
      2*r*(1-2*m) + m*(1-2*r)*(4*r^3+2*r^2+7*r+3/2) +
      4*r*(1-4*r^2)*m^2 + m*(12*r^2-1)*(1-4*m^2)/2 := by
    unfold gapPoly
    ring
  rw [h]
  positivity

lemma denom_min {S r m : ℝ} (hS : 1/2 < S) (hr : 0 < r) (hu : r < 1/2)
    (hz : cubic S r = 0) (hm : 0 < m) (hm' : m ≤ 1/2) :
    m*((2*S-r)*(1+4*r^2)^2) ≤ r*((2*S-m)*(1+4*m^2)^2) := by
  have hd := root_positive hS hr hz
  have hg := gapPoly_positive hr hu hd hm hm'
  have he :
      (r*((2*S-m)*(1+4*m^2)^2)-m*((2*S-r)*(1+4*r^2)^2)) * (12*r^2-1) =
      8*r*(m-r)^2*gapPoly r m := by
    have h : S*(12*r^2-1) = 8*r^3 := by unfold cubic at hz; linarith
    unfold gapPoly
    linear_combination (2*r*(1+4*m^2)^2 - 2*m*(1+4*r^2)^2)*h
  exact sub_nonneg.mp (nonneg_of_mul_nonneg_left (he.symm ▸
    (by positivity : 0 ≤ 8*r*(m-r)^2*gapPoly r m)) hd)

def value (v m : ℝ) : ℝ := log (v^2/(m*(2*v-m))) / 2 - Cov.G m

theorem exp_low {v m : ℝ} (hv : 0 < v) (hm : 0 < m) (hmv : m ≤ v)
    (hu : m ≤ 1/2) : exp (2*value v m) = 16*m*v^2/((2*v-m)*(1+4*m^2)^2) := by
  have hc : 0 < 2*v-m := by linarith
  have h : Cov.G m = log (m + 1/(4*m)) := by
    rcases hu.eq_or_lt with rfl|h
    · norm_num [Cov.G]
    · rw [Cov.G, ite_eq_left h]
  rw [value, mul_sub, mul_div_cancel₀ _ (by norm_num : (2:ℝ) ≠ 0), h, exp_sub,
    exp_log (by positivity), two_mul (log _), exp_add, exp_log (by positivity)]
  field_simp
  ring

theorem low_max {S r m : ℝ} (hS : 1/2 < S) (hr : 0 < r) (hu : r < 1/2)
    (hz : cubic S r = 0) (hm : 0 < m) (hm' : m ≤ 1/2) : value S m ≤ value S r := by
  have hp : 0 < S := by linarith
  have hr' : 0 < 2*S-r := by linarith
  have hm'' : 0 < 2*S-m := by linarith
  have h : exp (2*value S m) ≤ exp (2*value S r) := by
    rw [exp_low hp hm (by linarith) hm',exp_low hp hr (by linarith) hu.le,
      div_le_div_iff₀ (by positivity) (by positivity)]
    linear_combination 16*S^2*denom_min hS hr hu hz hm hm'
  linarith [exp_le_exp.mp h]

lemma high_max {S m : ℝ} (hS : 1/2 < S) (hm : 1/2 ≤ m) (hmS : m ≤ S) :
    value S m ≤ value S (1/2) := by
  have hp : 0 < S := by linarith
  have hr : 0 < 2*S-m := by linarith
  have h : 0 < m := by linarith
  simp only [value, Cov.G, ite_eq_right (not_lt.mpr hm), ite_eq_right (lt_irrefl (1/2 : ℝ)), sub_zero]
  apply div_le_div_of_nonneg_right _ (by norm_num)
  apply log_le_log (by positivity)
  have : 0 < 2*S-1/2 := by linarith
  apply div_le_div_of_nonneg_left (by positivity) (by positivity)
  nlinarith [mul_nonneg (sub_nonneg.mpr hm) (show 0 ≤ 2*S-m-1/2 by linarith)]

lemma increase_variance {v S m : ℝ} (hv : v ≤ S) (hm : 0 < m) (hmv : m ≤ v) :
    value v m ≤ value S m := by
  have h1 : 0 < v := hm.trans_le hmv
  have h2 : 0 < 2*v-m := by linarith
  have h3 : 0 < 2*S-m := by linarith
  unfold value
  gcongr ?_ - _
  apply div_le_div_of_nonneg_right _ (by norm_num)
  apply log_le_log (by positivity)
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  have h4 : 0 ≤ S*(v-m) + v*(S-m) := by
    have := sub_nonneg.mpr hmv
    have := sub_nonneg.mpr (hmv.trans hv)
    have : 0 < S := by linarith
    positivity
  linear_combination mul_nonneg (mul_nonneg hm.le (sub_nonneg.mpr hv)) h4

lemma value_eq {X Y C : ℝ} (hd : 0 < X*Y-C^2) :
    Cov.optimum X Y C = value (√(X*Y)) (Cov.small X Y C) := by
  have hp : 0 ≤ X*Y := by linarith [sq_nonneg C]
  have he : Cov.small X Y C * (2*√(X*Y)-Cov.small X Y C) = X*Y-C^2 := by
    unfold Cov.small
    linear_combination Real.sq_sqrt hp - sq_abs C
  rw [value, he, Real.sq_sqrt hp, Cov.optimum, Cov.information]

theorem fixed_energy_max {S r X Y C : ℝ} (hS : 1/2 < S) (hr : 0 < r) (hu : r < 1/2)
    (hz : cubic S r = 0) (hd : 0 < X*Y-C^2) (hcap : X+Y ≤ 2*S) (hx : 0 < X) :
    Cov.optimum X Y C ≤ value S r := by
  have hp : 0 < X*Y := by linarith [sq_nonneg C]
  have hy : 0 < Y := pos_of_mul_pos_right hp hx.le
  have hv : √(X*Y) ≤ S := by
    rw [sqrt_le_iff]
    refine ⟨by linarith, ?_⟩
    nlinarith [sq_nonneg (X-Y),mul_nonneg (show 0 ≤ 2*S+X+Y by linarith)
      (show 0 ≤ 2*S-X-Y by linarith)]
  have hm := Cov.small_pos hd
  have hm' : Cov.small X Y C ≤ √(X*Y) := sub_le_self _ (abs_nonneg _)
  rw [value_eq hd]
  refine (increase_variance hv hm hm').trans ?_
  rcases le_total (Cov.small X Y C) (1/2) with h|h
  · exact low_max hS hr hu hz hm h
  · exact (high_max hS h (hm'.trans hv)).trans (low_max hS hr hu hz (by norm_num) le_rfl)

theorem at_root {S r : ℝ} (hS : 1/2 < S) (hr : 0 < r) (hu : r < 1/2)
    (hz : cubic S r = 0) :
    1/4 < S*S-(S-r)^2 ∧ 0 < S-r ∧ Cov.optimum S S (S-r) = value S r := by
  have hd : 1/4 < S*S-(S-r)^2 := by linarith [root_physical hS hr hu hz]
  have hp : 0 < S-r := by linarith
  refine ⟨hd,hp,?_⟩
  rw [value_eq (by linarith : 0 < S*S-(S-r)^2), Cov.small,
    Real.sqrt_mul_self (by linarith : 0 ≤ S), abs_of_pos hp, sub_sub_cancel]

theorem root_exponential {S r : ℝ} (hS : 1/2 < S) (hr : 0 < r)
    (hu : r < 1/2) (hz : cubic S r = 0) :
    exp (2*value S r) - 1 =
      (1-2*r)^3 * (1+2*r)^3 * (12*r^2+1) / ((4*r^2+1)^3 * (12*r^2-1)) := by
  have hd := root_positive hS hr hz
  have h : 0 < 2*S-r := by linarith
  rw [exp_low (by linarith : 0 < S) hr (by linarith) hu.le]
  rw [sub_eq_iff_eq_add, div_eq_iff (by positivity)]
  rw [div_add_one (by positivity),div_mul_eq_mul_div,eq_div_iff (by positivity)]
  have he : S*(12*r^2-1) = 8*r^3 := by unfold cubic at hz; linarith
  apply mul_right_cancel₀ hd.ne'
  linear_combination
    (16*r*(S*(12*r^2-1)+8*r^3)*(4*r^2+1)^3 -
    2*((1-2*r)^3 * (1+2*r)^3 * (12*r^2+1) +
      (4*r^2+1)^3*(12*r^2-1))*(1+4*r^2)^2) * he




end JointEntropy.Energy
