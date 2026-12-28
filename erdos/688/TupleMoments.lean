import TupleQuadratic
import PrimeMass

/-!
# Erdős 688 · Control de los dos momentos del cofactor

La primera fórmula de Mertens y la cola de las potencias bastan para
evaluar el polinomio. No se usa un equivalente del producto de Mertens.
-/

namespace Erdos688.Tuple
open Finset PrimeMass

theorem small_cut {M : ℕ} (hm : 1 ≤ M) :
    1 ≤ (M:ℝ) ^ (1/25:ℝ) :=
  Real.one_le_rpow (by exact_mod_cast hm) (by norm_num)

theorem mean_bounds {M : ℕ} (hm : 1 ≤ M) :
    Real.log M/25-3 ≤ mean (small M) ∧ mean (small M) ≤ Real.log M/25+5 := by
  let Y : ℝ := (M:ℝ) ^ (1/25:ℝ)
  have hy : 1 ≤ Y := small_cut hm
  have he := mertens_explicit hy
  rw [← Nat.primesLE_eq_filter_Icc_one] at he
  have hl : Real.log Y = Real.log M/25 := by
    have hm' : (0:ℝ) < M := Nat.cast_pos.mpr hm
    unfold Y
    rw [Real.log_rpow hm']
    ring
  change |(∑ p ∈ small M, Real.log p / (p:ℝ)) - Real.log Y| ≤ 3 at he
  rw [hl] at he
  have hsum : mean (small M) =
      (∑ p ∈ small M, Real.log p / (p:ℝ)) +
        ∑ p ∈ small M, Real.log p / ((p:ℝ)*(p-1:ℝ)) := by
    unfold mean
    rw [← sum_add_distrib]
    refine sum_congr rfl fun p hp => ?_
    have hp1 : (1:ℝ) < p := by exact_mod_cast (mem_small.mp hp).2.one_lt
    have hp0 : (0:ℝ) < p := by linarith
    have hh := sub_pos.mpr hp1
    field_simp
    ring
  have hu : ∑ p ∈ small M, Real.log p / ((p:ℝ)*(p-1:ℝ)) ≤ 2 :=
    power_remainder_le (Nat.floor_pos.mpr hy)
  have hn : 0 ≤ ∑ p ∈ small M, Real.log p / ((p:ℝ)*(p-1:ℝ)) := by
    refine sum_nonneg fun p hp =>
      div_nonneg (Real.log_natCast_nonneg p) (mul_nonneg (Nat.cast_nonneg p) ?_)
    exact sub_nonneg.mpr (by exact_mod_cast (mem_small.mp hp).2.one_lt.le)
  rw [hsum]
  constructor <;> linarith only [(abs_le.mp he).1, (abs_le.mp he).2, hn, hu]

theorem variance_bound {M : ℕ} (hm : 1 ≤ M) :
    variance (small M) ≤ (Real.log M/25+1) * mean (small M) := by
  unfold variance mean
  rw [mul_sum]
  refine sum_le_sum fun p hp => ?_
  have hp1 : (1:ℝ) < p := by exact_mod_cast (mem_small.mp hp).2.one_lt
  have hp0 := zero_lt_one.trans hp1
  have hp' := sub_pos.mpr hp1
  have hlog := Real.log_le_log hp0 (mem_small.mp hp).1
  rw [Real.log_rpow (Nat.cast_pos.mpr hm)] at hlog
  have hl : Real.log p / ((p:ℝ)-1) ≤ 1 :=
    (div_le_one hp').mpr (Real.log_le_sub_one_of_pos hp0)
  have hnn := div_nonneg (Real.log_natCast_nonneg p) hp'.le
  have hid : (p:ℝ) * (Real.log p / ((p:ℝ)-1)) =
      Real.log p + Real.log p / ((p:ℝ)-1) := by
    field_simp
    ring
  rw [sq, ← mul_assoc, hid]
  exact mul_le_mul_of_nonneg_right (by linarith only [hlog,hl]) hnn

theorem barrier_floor {M : ℕ} (hm : 1 ≤ M) (hl : 100000 ≤ Real.log M) :
    1021/1000 * (Real.log M)^2 ≤ 999/1000 * barrier M 1 (small M) := by
  rw [barrier, Nat.cast_one, Real.log_one, zero_add]
  exact score_floor hl (mean_bounds hm).1 (mean_bounds hm).2 (variance_bound hm)

#print axioms small_cut
#print axioms mean_bounds
#print axioms variance_bound
#print axioms barrier_floor
end Erdos688.Tuple
