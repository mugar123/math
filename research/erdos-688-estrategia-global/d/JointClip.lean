import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

/-! Erdős 688, D3 and the finite accounting step of D4.
    The high groups are disjoint. The same low labels can be reused.
    Bounds on the Fourier expression do not follow from these statements. -/

namespace Erdos688.JointClip
open Finset

variable {ι α : Type*}

/-- At one point, m is a bound for all low degrees paid for by the total N.
    The application uses their maximum. There is only one common discount. -/
theorem point (s : Finset ι) (H d : ι → ℝ) (K m N : ℝ)
    (hk : 1 ≤ K) (hm : m = 0 ∨ 1 ≤ m)
    (hH : ∀ i ∈ s, 0 ≤ H i) (hd : ∀ i ∈ s, d i ≤ m)
    (ht : m + ∑ i ∈ s, H i ≤ N) :
    (∑ i ∈ s, H i * d i) -
      ((∑ i ∈ s, H i * max (d i - K) 0) - max (m - K) 0)
      ≤ K * max (N - 1) 0 := by
  have cap (c : ℝ) (hc : ∀ i ∈ s, d i - max (d i - K) 0 ≤ c) :
      (∑ i ∈ s, H i * d i) - (∑ i ∈ s, H i * max (d i - K) 0)
        ≤ (∑ i ∈ s, H i) * c := by
    rw [← sum_sub_distrib, sum_mul]
    apply sum_le_sum
    intro i hi
    rw [← mul_sub]
    exact mul_le_mul_of_nonneg_left (hc i hi) (hH i hi)
  have hk0 : 0 ≤ K := by linarith
  rcases hm with he | he
  · have h0 := cap 0 (fun i hi => by
      linarith only [hd i hi, he, le_max_right (d i - K) (0 : ℝ)])
    have hz : max (m - K) 0 ≤ 0 := max_le (by linarith) le_rfl
    linarith only [h0, hz, mul_nonneg hk0 (le_max_right (N - 1) (0 : ℝ))]
  · have hc := cap K (fun i _ => by
      linarith only [le_max_left (d i - K) (0 : ℝ)])
    have hz : max (m - K) 0 ≤ K * (m - 1) := by
      apply max_le
      · nlinarith only [mul_nonneg (sub_nonneg.mpr hk) (show 0 ≤ m by linarith)]
      · exact mul_nonneg hk0 (sub_nonneg.mpr he)
    have hN : m - 1 + ∑ i ∈ s, H i ≤ max (N - 1) 0 := by
      linarith only [ht, le_max_left (N - 1) (0 : ℝ)]
    linarith only [hc, hz, mul_le_mul_of_nonneg_left hN hk0]

/-- Summing over any finite set of points. B is a lower bound for the raw sum,
    J an upper bound for the joint clipped cost, in unnormalised units. -/
theorem joint_clipped_loss (t : Finset α) (s : Finset ι)
    (H d : α → ι → ℝ) (m N : α → ℝ) (K B J : ℝ) (hk : 1 ≤ K)
    (hm : ∀ x ∈ t, m x = 0 ∨ 1 ≤ m x)
    (hH : ∀ x ∈ t, ∀ i ∈ s, 0 ≤ H x i) (hd : ∀ x ∈ t, ∀ i ∈ s, d x i ≤ m x)
    (ht : ∀ x ∈ t, m x + ∑ i ∈ s, H x i ≤ N x)
    (hB : B ≤ ∑ x ∈ t, ∑ i ∈ s, H x i * d x i)
    (hJ : (∑ x ∈ t, ((∑ i ∈ s, H x i * max (d x i - K) 0)
           - max (m x - K) 0)) ≤ J) :
    B - J ≤ K * ∑ x ∈ t, max (N x - 1) 0 := by
  apply le_trans (sub_le_sub hB hJ)
  rw [← sum_sub_distrib, mul_sum]
  exact sum_le_sum fun x hx =>
    point s (H x) (d x) K (m x) (N x) hk (hm x hx) (hH x hx) (hd x hx) (ht x hx)

/-- A fractional allocation has unit mass on an occupied high site and can
    use any mass up to one on a free site. D is the total high degree. -/
theorem filled_point (s : Finset ι) (Y d : ι → ℝ) (D m N : ℝ)
    (hy : ∀ i ∈ s, 0 ≤ Y i) (hd : ∀ i ∈ s, d i ≤ m)
    (hcap : ∑ i ∈ s, Y i ≤ 1) (hfull : D = 0 ∨ ∑ i ∈ s, Y i = 1)
    (ht : m + D ≤ N) :
    D + ∑ i ∈ s, Y i * (d i - 1) ≤ max (N - 1) 0 := by
  have bound (z : ℝ) (hz : m - 1 ≤ z) :
      ∑ i ∈ s, Y i * (d i - 1) ≤ (∑ i ∈ s, Y i) * z := by
    rw [sum_mul]
    exact sum_le_sum fun i hi =>
      mul_le_mul_of_nonneg_left (by linarith only [hd i hi, hz]) (hy i hi)
  rcases hfull with hfree | hoccupied
  · have hm : m - 1 ≤ max (N - 1) 0 := by
      linarith only [ht, hfree, le_max_left (N - 1) (0 : ℝ)]
    have hc := mul_le_mul_of_nonneg_left hcap (le_max_right (N - 1) (0 : ℝ))
    linarith only [hfree, bound _ hm, hc]
  · have hb := bound (m - 1) le_rfl
    rw [hoccupied] at hb
    linarith only [hb, ht, le_max_left (N - 1) (0 : ℝ)]

/-- Finite fractional bound for one or more bands, before the Fourier estimate. -/
theorem filled_loss (t : Finset α) (s : Finset ι)
    (Y d : α → ι → ℝ) (D m N : α → ℝ)
    (hy : ∀ x ∈ t, ∀ i ∈ s, 0 ≤ Y x i) (hd : ∀ x ∈ t, ∀ i ∈ s, d x i ≤ m x)
    (hcap : ∀ x ∈ t, ∑ i ∈ s, Y x i ≤ 1)
    (hfull : ∀ x ∈ t, D x = 0 ∨ ∑ i ∈ s, Y x i = 1)
    (ht : ∀ x ∈ t, m x + D x ≤ N x) :
    (∑ x ∈ t, (D x + ∑ i ∈ s, Y x i * (d x i - 1))) ≤
      ∑ x ∈ t, max (N x - 1) 0 :=
  sum_le_sum fun x hx =>
    filled_point s (Y x) (d x) (D x) (m x) (N x)
      (hy x hx) (hd x hx) (hcap x hx) (hfull x hx) (ht x hx)

end Erdos688.JointClip
