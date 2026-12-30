import Conjectures.FusionGap.Caps
import Mathlib.Algebra.BigOperators.Field

/-! The Gram discrepancy version of the bad-mass estimate (D) and its
transfer (E). The optical construction, one-sided discrepancy, total
near-pair cost and pointwise estimate on bad modes are inputs here. -/

noncomputable section
open Finset
open scoped Classical
namespace FusionGap

/-- Arrays for one fixed mode. The two error arrays represent row and
column sums of residuals. The cost records the positive-part correction
from the near pairs in each row. -/
structure Plane (ι : Type*) where
  s : ι → ℝ
  q : ι → ℝ
  e : ι → ℝ
  e' : ι → ℝ
  cost : ι → ℝ
  bad : Finset ι
  hs : ∀ i, 0 ≤ s i
  hq : ∀ i, 0 ≤ q i
  he : ∀ i, 0 ≤ e i
  he' : ∀ i, 0 ≤ e' i
  hcost : ∀ i, 0 ≤ cost i

namespace Plane
variable {ι : Type*} [Fintype ι] (x : Plane ι)

def h : ℝ := ∑ i, x.s i
def E : ℝ := ∑ i, x.e i

theorem E_nonneg : 0 ≤ x.E := sum_nonneg fun i _ => x.he i

/-- The one-sided Gram discrepancy bound applies to arbitrary subsets.
The pointwise bound uses the bad-mode threshold of one third. -/
structure Bounds (a : ℝ) : Prop where
  total : (∑ i, x.e' i) = x.E
  cost_le : (∑ i, x.cost i) ≤ x.E
  discrepancy : ∀ C : Finset ι, (∑ i ∈ C, x.q i * x.h / 2) ≤
    (∑ i ∈ C, x.s i) + x.E
  pointwise : ∀ i ∈ x.bad, x.s i ≤
    2 * x.s i / 3 + x.cost i + (3 * x.e i + x.e' i) / (2 * a)

variable {a : ℝ}

/-- (D) The near-pair correction costs at most E, the far terms at most
2 E / a. Absorb the remaining two thirds of the bad mass. -/
theorem bad_mass (ha : 0 < a) (hx : x.Bounds a) :
    (∑ i ∈ x.bad, x.s i) ≤ (3 + 6 / a) * x.E := by
  have herr : (∑ i ∈ x.bad, (3 * x.e i + x.e' i) / (2 * a)) ≤ 2 * x.E / a := by
    apply le_trans (sum_le_univ_sum_of_nonneg fun i =>
      div_nonneg (add_nonneg (mul_nonneg (by norm_num) (x.he i)) (x.he' i)) (by positivity))
    rw [← sum_div, sum_add_distrib, ← mul_sum, hx.total]
    unfold E
    exact le_of_eq (by ring)
  have hnear : (∑ i ∈ x.bad, x.cost i) ≤ x.E :=
    (sum_le_univ_sum_of_nonneg x.hcost).trans hx.cost_le
  have hs := sum_le_sum hx.pointwise
  rw [sum_add_distrib, sum_add_distrib, ← sum_div, ← mul_sum] at hs
  calc
    _ ≤ 3 * (x.E + 2 * x.E / a) := by linarith only [hs, hnear, herr]
    _ = _ := by ring

variable (y : ι → Plane ι)

/-- First inequality in (E). The set of bad pairs need not be symmetric.
With i fixed we sum over all k for which i is bad in the plane of k. -/
theorem bad_transfer_step (hy : ∀ k, (y k).Bounds a)
    (hsymm : ∀ i k, (y i).s k = (y k).s i) :
    (∑ k, ∑ i ∈ (y k).bad, (y i).h * (y i).q k) ≤
      2 * (∑ k, ∑ i ∈ (y k).bad, (y k).s i) + 2 * ∑ i, (y i).E := by
  let C (i : ι) := univ.filter fun k => i ∈ (y k).bad
  calc
    _ = ∑ i, ∑ k ∈ C i, (y i).q k * (y i).h := by
      simp only [C, sum_filter, mul_comm]
      rw [sum_comm]
      simp only [← sum_filter, filter_mem_eq_inter, univ_inter]
    _ ≤ ∑ i, (2 * (∑ k ∈ C i, (y k).s i) + 2 * (y i).E) := by
      refine sum_le_sum fun i _ => ?_
      have hi := (hy i).discrepancy (C i)
      rw [← sum_div] at hi
      simp_rw [hsymm i] at hi
      linarith only [hi]
    _ = _ := by
      rw [sum_add_distrib, ← mul_sum, ← mul_sum]
      simp only [C, sum_filter]
      rw [sum_comm]
      simp only [← sum_filter, filter_mem_eq_inter, univ_inter]

/-- (E) For fixed i the projected weight of k is p k * f i k.
The bound uses the sum of all plane errors at this occupation. -/
theorem bad_transfer (ha : 0 < a) (hy : ∀ k, (y k).Bounds a)
    (hsymm : ∀ i k, (y i).s k = (y k).s i)
    (p : ι → ℝ) (f : ι → ι → ℝ) (hproj : ∀ i k, (y i).q k = p k * f i k) :
    (∑ k, ∑ i ∈ (y k).bad, (y i).h * p k * f i k) ≤
      (8 + 12 / a) * ∑ k, (y k).E := by
  have hstep := bad_transfer_step y hy hsymm
  simp_rw [hproj, ← mul_assoc] at hstep
  have hmass := sum_le_sum (s := univ) fun k _ => (y k).bad_mass ha (hy k)
  rw [← mul_sum] at hmass
  calc
    _ ≤ 2 * ((3 + 6 / a) * ∑ k, (y k).E) + 2 * ∑ i, (y i).E :=
      hstep.trans (add_le_add_left (mul_le_mul_of_nonneg_left hmass (by norm_num)) _)
    _ = _ := by ring

end Plane
end FusionGap
