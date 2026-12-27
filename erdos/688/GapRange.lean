import GapUniform
import MomentPrimes

/-!
# El exponente fraccionario tiende a 1/e

El límite solo requiere franjas de exponentes fijos y las dos
comparaciones elementales. No se usa un desarrollo de segundo orden.
-/

open Filter Topology
namespace Erdos688.Gap
open Bands Fractional

theorem exp_range : 9/25 < Real.exp (-1) ∧ Real.exp (-1) < 3/8 := by
  refine ⟨Moment.cut_lt_exp_neg_one,?_⟩
  rw [Real.exp_neg, inv_eq_one_div, div_lt_iff₀ (Real.exp_pos _)]
  linarith only [Real.exp_one_gt_d9]

theorem above {c : ℝ} (hc : 0 < c) (h : c < Real.exp (-1)) :
    ∀ᶠ n : ℕ in atTop, c < exponent n := by
  have hc1 := h.trans (Real.exp_lt_one_iff.mpr (by norm_num))
  have hl : 1 < Real.log (1/c) := by
    have he := Real.log_lt_log hc h
    rw [Real.log_exp] at he
    rw [Real.log_div one_ne_zero hc.ne',Real.log_one]
    linarith only [he]
  filter_upwards [eventually_gt_atTop (1:ℕ),
    eventually_band_mass hc hc1 zero_le_one hl] with n hn hm
  exact below hn (uniform_cover hm)

theorem at_most {c : ℝ} (h : Real.exp (-1) < c) (hc1 : c < 1) :
    ∀ᶠ n : ℕ in atTop, exponent n ≤ c := by
  have hc := (Real.exp_pos _).trans h
  have hl : Real.log (1/c) < 1 := by
    have he := Real.log_lt_log (Real.exp_pos _) h
    rw [Real.log_exp] at he
    rw [Real.log_div one_ne_zero hc.ne',Real.log_one]
    linarith only [he]
  have ht := tendsto_band_ceil (P := fun n => (band n c 1).toList)
    (fun _ => Finset.nodup_toList _) (fun _ _ => Finset.toList_toFinset _) hc hc1 le_rfl
  filter_upwards [eventually_gt_atTop (0:ℕ),ht.eventually_lt_const hl] with n hn hp
  apply upper_of_failure hn hc.le
  intro hcov
  exact ((div_lt_one (Nat.cast_pos.mpr hn)).mp hp).not_ge (Nat.cast_le.mpr (nominal_price hcov))

theorem tendsto_fractional : Tendsto exponent atTop (𝓝 (Real.exp (-1))) := by
  refine tendsto_order.mpr ⟨fun c hc => ?_,fun c hc => ?_⟩
  · obtain ⟨u,hu,hu'⟩ := exists_between (max_lt hc (Real.exp_pos _))
    exact (above ((le_max_right _ _).trans_lt hu) hu').mono
      fun _ h => ((le_max_left _ _).trans_lt hu).trans h
  · obtain ⟨u,hu,hu'⟩ := exists_between (lt_min hc (exp_range.2.trans (show (3:ℝ)/8 < 1 by norm_num)))
    exact (at_most hu (hu'.trans_le (min_le_right _ _))).mono
      fun _ h => h.trans_lt (hu'.trans_le (min_le_left _ _))

#print axioms exp_range
#print axioms above
#print axioms at_most
#print axioms tendsto_fractional

end Erdos688.Gap
