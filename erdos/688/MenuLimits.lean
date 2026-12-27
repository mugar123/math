import MenuData

/-!
# Límites de todos los parámetros del margen

La cota de cardinal en la franja se usa a la potencia exacta v.
Una mera cota por el extremo superior no daría el límite de y.
-/
namespace Erdos688.MenuBound
open Finset Anchor Bands Filter Topology

theorem tendsto_neg {x : ℝ} (hx : 0 < x) :
    Tendsto (fun n : ℕ => (n:ℝ)^(-x)) atTop (𝓝 0) :=
  (tendsto_rpow_neg_atTop hx).comp tendsto_natCast_atTop_atTop

theorem tendsto_s : Tendsto (fun n => Sync.weight (P n)) atTop (𝓝 s) :=
  tendsto_band_mass (u:=u) (v:=v) (by norm_num [u]) (by norm_num [u,v])

theorem tendsto_alpha : Tendsto α atTop (𝓝 0) :=
  tendsto_neg (x:=σ) (by norm_num [σ])

theorem tendsto_r : Tendsto r atTop (𝓝 1) := by
  simpa only [sub_zero] using!
    (tendsto_const_nhds (x:=(1:ℝ)) (f:=atTop)).sub
      (tendsto_neg (x:=u-σ) (by norm_num [u,σ]))

theorem tendsto_y : Tendsto y atTop (𝓝 0) := by
  have he := tendsto_band_length_pow (P := fun n => (P n).toList) (u:=u) (v:=v)
    (fun _ => nodup_toList _) (fun _ _ => toList_toFinset _) (by norm_num [v])
  simpa only [length_toList,zero_pow (by decide : (2:ℕ) ≠ 0)] using! he.pow 2

theorem tendsto_z : Tendsto z atTop (𝓝 0) := by
  refine Tendsto.squeeze' tendsto_const_nhds (tendsto_neg (x:=1/200) (by norm_num))
    (Eventually.of_forall fun n => ?_) ?_
  · unfold z
    positivity
  filter_upwards [eventually_gt_atTop (0:ℕ)] with n hn
  have hn' : 0 < (n:ℝ) := by exact_mod_cast hn
  refine (div_le_div_of_nonneg_left (sq_nonneg (Q n)) (Real.rpow_pos_of_pos hn' _)
    (height_lower n)).trans_eq ?_
  rw [Q, ← Real.rpow_mul_natCast hn'.le, ← Real.rpow_sub hn']
  congr 1
  norm_num [v]

theorem tendsto_t : Tendsto t atTop (𝓝 0) := by
  have hub := (tendsto_neg (x:=1/200) (by norm_num)).add
    (tendsto_neg (x:=1) (by norm_num))
  rw [zero_add] at hub
  refine Tendsto.squeeze' tendsto_const_nhds hub (Eventually.of_forall fun n => ?_) ?_
  · unfold t
    positivity
  filter_upwards [eventually_gt_atTop (0:ℕ)] with n hn
  have hn' : 0 < (n:ℝ) := by exact_mod_cast hn
  have hh : (H n:ℝ) ≤ (n:ℝ)^((199:ℝ)/200)+1 := by
    rw [H, Nat.cast_add, Nat.cast_one]
    exact add_le_add_left (Nat.floor_le (Real.rpow_nonneg hn'.le _)) _
  refine (div_le_div_of_nonneg_right hh hn'.le).trans_eq ?_
  have hi : (n:ℝ)^((199:ℝ)/200) / n = (n:ℝ)^(-(1/200:ℝ)) := by
    rw [show -(1/200:ℝ) = 199/200 - 1 by norm_num, Real.rpow_sub hn', Real.rpow_one]
  rw [add_div, hi, Real.rpow_neg hn'.le 1, Real.rpow_one, one_div (n:ℝ)]

theorem tendsto_diag : Tendsto diagScale atTop (𝓝 0) := by
  have hub := (tendsto_neg (x:=u-2*σ) (by norm_num [u,σ])).mul tendsto_s
  rw [zero_mul] at hub
  refine Tendsto.squeeze' tendsto_const_nhds hub (Eventually.of_forall fun n => ?_) ?_
  · exact div_nonneg (sum_nonneg fun _ _ => sq_nonneg _) (sq_nonneg _)
  filter_upwards [eventually_gt_atTop (0:ℕ)] with n hn
  have hn' : 0 < (n:ℝ) := by exact_mod_cast hn
  have hd : Sync.diag (P n) ≤ ((n:ℝ)^u)⁻¹ * Sync.weight (P n) := by
    refine diag_small fun p hp => ?_
    have hp' := ((mem_band _ _ _ _).mp hp).1.1
    simpa only [one_div] using one_div_le_one_div_of_le (Real.rpow_pos_of_pos hn' _) hp'.le
  refine (div_le_div_of_nonneg_right hd (sq_nonneg (α n))).trans_eq ?_
  have he : ((n:ℝ)^u)⁻¹ / α n ^ 2 = (n:ℝ)^(-(u-2*σ)) := by
    rw [α, ← Real.rpow_neg hn'.le, ← Real.rpow_mul_natCast hn'.le,
        ← Real.rpow_sub hn']
    congr 1
    norm_num
  rw [← he]
  ring

#print axioms tendsto_neg
#print axioms tendsto_s
#print axioms tendsto_alpha
#print axioms tendsto_r
#print axioms tendsto_y
#print axioms tendsto_z
#print axioms tendsto_t
#print axioms tendsto_diag

end Erdos688.MenuBound
