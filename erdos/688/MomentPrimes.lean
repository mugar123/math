import BandLimit

/-!
# Erdős 688 · Pesos recíprocos de los primos

Cuando c < exp(-1), la masa de los primos entre n^c y n tiende a
log(1/c) > 1. Cada peso está acotado por n^(-c), de modo que para n
suficientemente grande el peso total supera uno más el máximo.
-/

open Filter Topology
namespace Erdos688.Moment
open Bands

theorem eventually_prime_weights (c : ℝ) (hc : 0 < c) (hce : c < Real.exp (-1)) :
    ∀ᶠ n : ℕ in atTop,
      let I := band n c 1
      let w := fun i : ℕ => (i : ℝ)⁻¹
      ∃ i ∈ I, 0 < w i ∧ w i < 1 ∧
        (∀ j ∈ I, 0 ≤ w j ∧ w j ≤ w i) ∧ 1 + w i ≤ ∑ j ∈ I, w j := by
  have hc1 := hce.trans (Real.exp_lt_one_iff.mpr (by norm_num))
  have hlog : 1 < Real.log (1 / c) := by
    rw [one_div, Real.log_inv]
    linarith only [(Real.log_lt_iff_lt_exp hc).mpr hce]
  have hnat : Tendsto (fun n : ℕ => (n : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have hlim := (tendsto_band_mass hc hc1).sub
    ((tendsto_rpow_atTop hc).comp hnat).inv_tendsto_atTop
  rw [sub_zero] at hlim
  filter_upwards [eventually_gt_atTop (0 : ℕ), hlim.eventually_const_lt hlog] with n hn hm
  let I := band n c 1
  let w := fun i : ℕ => (i : ℝ)⁻¹
  change 1 < (∑ j ∈ I, w j) - ((n : ℝ) ^ c)⁻¹ at hm
  have hnc : 0 < (n : ℝ) ^ c := Real.rpow_pos_of_pos (Nat.cast_pos.mpr hn) _
  have hI : I.Nonempty := by
    apply Finset.nonempty_of_ne_empty
    intro he
    rw [he, Finset.sum_empty] at hm
    linarith only [hm, inv_pos.mpr hnc]
  obtain ⟨i, hi, hmax⟩ := Finset.exists_max_image I w hI
  obtain ⟨⟨hci, _⟩, hpr⟩ := (mem_band n i c 1).mp hi
  have hi1 : (1 : ℝ) < i := by exact_mod_cast hpr.one_lt
  refine ⟨i, hi, inv_pos.mpr (hnc.trans hci), inv_lt_one_of_one_lt₀ hi1,
    fun j hj => ⟨inv_nonneg.mpr (Nat.cast_nonneg j), hmax j hj⟩, ?_⟩
  have hwi : w i < ((n : ℝ) ^ c)⁻¹ := (inv_lt_inv₀ (hnc.trans hci) hnc).mpr hci
  exact (add_le_add_right hwi.le 1).trans (lt_sub_iff_add_lt.mp hm).le

theorem cut_lt_exp_neg_one : (9 : ℝ) / 25 < Real.exp (-1) := by
  have hlog : (1 : ℝ) < Real.log (25 / 9) := by
    rw [show (25:ℝ) / 9 = 1 + 16 / 9 by norm_num]
    have h := Real.hasSum_log_one_add (by norm_num : (0:ℝ) ≤ 16/9)
    rw [← h.tsum_eq]
    refine lt_of_lt_of_le ?_ (h.summable.sum_le_tsum (Finset.range 2) (fun k _ => by positivity))
    norm_num [Finset.sum_range_succ]
  apply (Real.log_lt_iff_lt_exp (by norm_num : 0 < (9:ℝ) / 25)).mp
  rw [show (9:ℝ)/25 = ((25:ℝ)/9)⁻¹ by norm_num, Real.log_inv]
  exact neg_lt_neg hlog

theorem eventually_prime_weights_cut :
    ∀ᶠ n : ℕ in atTop,
      let I := band n (9 / 25) 1
      let w := fun i : ℕ => (i : ℝ)⁻¹
      ∃ i ∈ I, 0 < w i ∧ w i < 1 ∧
        (∀ j ∈ I, 0 ≤ w j ∧ w j ≤ w i) ∧ 1 + w i ≤ ∑ j ∈ I, w j :=
  eventually_prime_weights _ (by norm_num) cut_lt_exp_neg_one

#print axioms eventually_prime_weights
#print axioms cut_lt_exp_neg_one
#print axioms eventually_prime_weights_cut

end Erdos688.Moment
