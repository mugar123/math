import MobileBounds

/-!
# Dos franjas disjuntas a la derecha del corte fraccionario

La franja móvil se abre en el propio extremo real P. La auxiliar usa
exponentes fijos y su masa límite es log(43/38).
-/

open Filter Topology
namespace Erdos688.Mobile
open Finset Bands Sync Gap Fractional

noncomputable def lower (n : ℕ) := dyadic (base n)
noncomputable def upper (n : ℕ) := band n (38/100) (43/100)

theorem upper_weight :
    ∀ᶠ n : ℕ in atTop, 1/10 ≤ weight (upper n) ∧ weight (upper n) ≤ 1 := by
  let x : ℝ := (43/100)/(38/100)
  have hp : 0 < x := by unfold x; norm_num
  have ha := Real.log_le_sub_one_of_pos (inv_pos.mpr hp)
  rw [Real.log_inv] at ha
  have hl : 1/10 < Real.log x := by
    have h : x⁻¹ < 9/10 := by unfold x; norm_num
    linarith only [ha,h]
  have hu : Real.log x < 1 :=
    (Real.log_le_sub_one_of_pos hp).trans_lt (by unfold x; norm_num)
  have ht : Tendsto (fun n => weight (upper n)) atTop (𝓝 (Real.log x)) :=
    tendsto_band_mass (u := 38/100) (v := 43/100) (by norm_num) (by norm_num)
  filter_upwards [ht.eventually_const_lt hl, ht.eventually_lt_const hu] with n hl' hu'
  exact ⟨hl'.le,hu'.le⟩

theorem upper_square {n : ℕ} (hn : 1 ≤ n) : ((upper n).card:ℝ)^2 ≤ n := by
  have hn' : 1 ≤ (n:ℝ) := by exact_mod_cast hn
  calc
    _ ≤ ((n:ℝ)^(43/100:ℝ))^2 :=
      pow_le_pow_left₀ (Nat.cast_nonneg _) (band_max n (38/100) (43/100)) _
    _ ≤ (n:ℝ)^((1:ℝ)) := by
      rw [← Real.rpow_mul_natCast (Nat.cast_nonneg n)]
      exact Real.rpow_le_rpow_of_exponent_le hn' (by norm_num)
    _ = _ := Real.rpow_one _

theorem split_bands :
    ∀ᶠ n : ℕ in atTop, Disjoint (lower n) (upper n) ∧
      lower n ∪ upper n ⊆ band n (exponent n) 1 := by
  filter_upwards [eventually_ge_atTop (1:ℕ),base_bounds,
    at_most exp_range.2 (by norm_num),
    power_eventually (by norm_num : (3:ℝ)/8 < 38/100) (by norm_num : (0:ℝ) < 2)]
    with n hn hb hf he
  have hp : 0 ≤ base n := Real.rpow_nonneg (Nat.cast_nonneg n) _
  have hm : 2 * base n ≤ (n:ℝ)^(38/100:ℝ) :=
    (mul_le_mul_of_nonneg_left hb.2 (by norm_num : (0:ℝ) ≤ 2)).trans he
  have hs : lower n ⊆ band n (exponent n) (38/100) := by
    intro p h
    obtain ⟨⟨hl,hu⟩,hpr⟩ := (mem_dyadic hp).mp h
    exact (mem_band ..).mpr ⟨⟨hl,hu.trans hm⟩,hpr⟩
  have ht : upper n ⊆ band n (exponent n) 1 :=
    band_inside hn (hf.trans (by norm_num : (3:ℝ)/8 ≤ 38/100)) (by norm_num)
  refine ⟨disjoint_left.mpr ?_,union_subset
    (hs.trans (band_inside hn le_rfl (by norm_num))) ht⟩
  intro p h h'
  exact ((mem_band ..).mp h').1.1.not_ge ((mem_band ..).mp (hs h)).1.2

#print axioms upper_weight
#print axioms upper_square
#print axioms split_bands

end Erdos688.Mobile
