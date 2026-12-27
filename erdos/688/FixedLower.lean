import FixedBlocks
import FixedScale

/-!
# Erdős 688 · Una cota incondicional para la unión del tramo fijo

El número de bloques completos es de orden L^(1/4) y cada uno contiene
al menos s^(6/11) puntos, donde s cuenta primos en la franja diádica.
El exponente de L es 1/4 + (3/4)(6/11) = 29/44.
-/
open Filter
namespace Erdos688.Local

private theorem large_power {a : ℝ} (ha : 0 < a) :
    ∀ᶠ L : ℕ in atTop, 12 ≤ (L:ℝ)^a := by
  have hn : Tendsto (fun n : ℕ => (n : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  exact ((tendsto_rpow_atTop ha).comp hn).eventually (eventually_ge_atTop 12)

theorem eventually_blocks :
    ∀ᶠ L : ℕ in atTop, (L:ℝ)^((1:ℝ)/4) / 12 ≤ ((L/(6*scale L):ℕ):ℝ) := by
  filter_upwards [large_power (by norm_num : (0:ℝ) < 1/4),eventually_gt_atTop (1:ℕ)]
    with L hh hL
  let N := L/(6 * scale L)
  have hL' : 1 < (L:ℝ) := by exact_mod_cast hL
  have h0 := zero_lt_one.trans hL'
  have hs : 0 < scale L := Nat.floor_pos.mpr (Real.one_le_rpow hL'.le (by norm_num))
  have hd : L < (N+1)*(6*scale L) := by
    rw [Nat.succ_mul]
    exact Nat.lt_div_mul_add (by omega)
  have hd' : (L:ℝ) < ((N:ℝ)+1)*(6 * (scale L:ℝ)) := by exact_mod_cast hd
  have h : (L:ℝ)^((1:ℝ)/4) < ((N:ℝ)+1)*6 := by
    apply lt_of_mul_lt_mul_right _ (Real.rpow_nonneg h0.le ((3:ℝ)/4))
    rw [← Real.rpow_add h0, show (1:ℝ)/4+3/4 = 1 by norm_num, Real.rpow_one,mul_assoc]
    exact hd'.trans_le (mul_le_mul_of_nonneg_left
      (mul_le_mul_of_nonneg_left (scale_le L) (by norm_num)) (by positivity))
  change (L:ℝ)^((1:ℝ)/4) / 12 ≤ (N:ℝ)
  linarith only [h,hh]

theorem eventual_union_explicit :
    ∀ᶠ L : ℕ in atTop, ∀ b : ℕ → ℕ,
      (L:ℝ)^((29:ℝ)/44) / (12 * (2 * Real.log L)^((6:ℝ)/11)) ≤
        ((target L b).card:ℝ) := by
  filter_upwards [eventually_gt_atTop (1:ℕ), eventually_blocks, eventually_scale_real,
    eventually_scale_subset] with L hL hn hs hm b
  have hp : 1 < (L:ℝ) := by exact_mod_cast hL
  have h0 := zero_lt_one.trans hp
  have hl := Real.log_pos hp
  refine le_trans ?_ (union_blocks b hm)
  refine le_trans (le_of_eq ?_) (mul_le_mul hn
    (Real.rpow_le_rpow (by positivity) hs (by norm_num : (0:ℝ) ≤ 6/11))
      (by positivity) (by positivity))
  rw [Real.div_rpow (by positivity) (by positivity), div_mul_div_comm,
    ← Real.rpow_mul h0.le, ← Real.rpow_add h0]
  norm_num

theorem eventual_union_power {a : ℝ} (ha : a < 29/44) :
    ∀ᶠ L : ℕ in atTop, ∀ b : ℕ → ℕ, (L:ℝ)^a ≤ ((target L b).card:ℝ) := by
  obtain ⟨β,hβ,hβ'⟩ := exists_between (show (a-1/4)*(11/6) < (3:ℝ)/4 by linarith)
  have hγ : 0 < 1/4 + β*(6/11) - a := by linarith
  filter_upwards [eventually_gt_atTop (0:ℕ), eventually_blocks, eventually_scale_lower hβ',
    eventually_scale_subset, large_power hγ] with L hL hn hs hm he b
  have h0 : (0:ℝ) < L := Nat.cast_pos.mpr hL
  refine le_trans ?_ (union_blocks b hm)
  refine le_trans ?_ (mul_le_mul hn
    (Real.rpow_le_rpow (by positivity) hs (by norm_num : (0:ℝ) ≤ 6/11))
      (by positivity) (by positivity))
  rw [← Real.rpow_mul h0.le,div_mul_eq_mul_div, ← Real.rpow_add h0]
  apply (le_div_iff₀ (by norm_num : (0:ℝ) < 12)).mpr
  rw [Real.rpow_sub h0] at he
  rw [mul_comm]
  exact (le_div_iff₀ (by positivity)).mp he

theorem eventual_union_065 :
    ∀ᶠ L : ℕ in atTop, ∀ b : ℕ → ℕ, (L:ℝ)^((13:ℝ)/20) ≤ ((target L b).card:ℝ) :=
  eventual_union_power (by norm_num)

#print axioms eventually_blocks
#print axioms eventual_union_explicit
#print axioms eventual_union_power
#print axioms eventual_union_065
end Erdos688.Local
