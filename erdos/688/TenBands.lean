import CrossCut
import RampNumber
import BandFusion

/-!
# Segundo momento en las dos franjas hasta la raíz cuadrada

Las constantes dejan un margen para los dos errores de redondeo.
-/
open Filter Topology
namespace Erdos688.Ten
open Finset Energy Window PrimeBridge Bands

noncomputable def lower (n : ℕ) := band n (9/25) (89/200)
noncomputable def middle (n : ℕ) := band n (89/200) (1/2)
noncomputable def upper (n : ℕ) := band n (89/200) (16/25)

theorem disjoint (n : ℕ) : Disjoint (lower n) (middle n) :=
  Finset.disjoint_left.mpr fun _ hp hq =>
    ((mem_band ..).mp hq).1.1.not_ge ((mem_band ..).mp hp).1.2

theorem middle_sub {n : ℕ} (hn : 1 < n) : middle n ⊆ upper n := by
  intro p hp
  obtain ⟨⟨hl,hu⟩,hp'⟩ := (mem_band ..).mp hp
  exact (mem_band ..).mpr ⟨⟨hl,hu.trans (Real.rpow_le_rpow_of_exponent_le
    (by exact_mod_cast hn.le) (by norm_num))⟩,hp'⟩

theorem middle_prod {n : ℕ} (hn : 1 < n) {p q : ℕ}
    (hp : p ∈ lower n) (hq : q ∈ middle n) : p*q ≤ n := by
  have hn' : 1 ≤ (n:ℝ) := by exact_mod_cast hn.le
  have h₁ := ((mem_band ..).mp hp).1.2
  have h₂ := ((mem_band ..).mp hq).1.2
  have h := mul_le_mul h₁ h₂ (Nat.cast_nonneg _) (by positivity)
  rw [← Real.rpow_add (zero_lt_one.trans_le hn')] at h
  have hm := Real.rpow_le_rpow_of_exponent_le hn'
    (show (89:ℝ)/200+1/2 ≤ 1 by norm_num)
  rw [Real.rpow_one] at hm
  exact_mod_cast h.trans hm

theorem lower_mass : ∀ᶠ n : ℕ in atTop, 2111/10000 ≤ Sync.weight (lower n) := by
  apply eventually_band_mass (by norm_num) (by norm_num) (by norm_num)
  exact lt_of_lt_of_le (by norm_num) (Ramp.log_minor (by norm_num) (by norm_num))

theorem middle_mass : ∀ᶠ n : ℕ in atTop, 1164/10000 ≤ Sync.weight (middle n) := by
  apply eventually_band_mass (by norm_num) (by norm_num) (by norm_num)
  exact lt_of_lt_of_le (by norm_num) (Ramp.log_minor (by norm_num) (by norm_num))

theorem rectangle :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ,
      245*n ≤ 10000 * ∑ m ∈ interval n, degree (lower n) a m * degree (middle n) a m := by
  have hprod := eventually_band_product (P:=fun n => (lower n).toList)
    (Q:=fun n => (middle n).toList) (fun _ => nodup_toList _)
    (u:=9/25) (v:=89/200) (w:=89/200) (z:=1/2)
    (fun _ _ => toList_toFinset _) (fun _ => nodup_toList _)
    (fun _ _ => toList_toFinset _) (by norm_num) (by norm_num) (by norm_num) 100000
  filter_upwards [lower_mass,middle_mass,hprod] with n hl hr hp a
  rw [length_toList,length_toList] at hp
  have hp' : (100000:ℝ)*(lower n).card*(middle n).card ≤ n := by exact_mod_cast hp
  have h := (abs_le.mp (Sync.together_round n (lower n) (middle n) a
    (fun _ hh => ((mem_band ..).mp hh).2) (fun _ hh => ((mem_band ..).mp hh).2))).1
  have he : degree ∅ a = fun _ => 0 := by funext m; simp [degree]
  simp only [Sync.together,disjoint_iff_inter_eq_empty.mp (disjoint n),he,
    Sync.diag,sum_empty,Nat.cast_zero,sub_zero] at h
  have hw := mul_le_mul hl hr (by norm_num) ((by norm_num : (0:ℝ) ≤ 2111/10000).trans hl)
  have he' : (245:ℝ)*n ≤ 10000 * ∑ m ∈ interval n,
      (degree (lower n) a m:ℝ) * (degree (middle n) a m:ℝ) := by
    linarith only [h,hp',mul_le_mul_of_nonneg_left hw (Nat.cast_nonneg n),Nat.cast_nonneg (α:=ℝ) n]
  exact_mod_cast he'

theorem pair_ceiling :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, 1000*pairCount n a ≤ 108*n := by
  have hl : Real.log (25/18) < 32851 / 100000 := by
    apply (Real.log_lt_iff_lt_exp (by norm_num : (0:ℝ) < 25/18)).mpr
    refine lt_of_lt_of_le ?_ (Real.sum_le_exp_of_nonneg (by norm_num) 7)
    norm_num [Finset.sum_range_succ, Nat.factorial]
  have hpos := Real.log_pos (by norm_num : (1:ℝ) < 25 / 18)
  have hlog : Real.log (25 / 18) ^ 2 < 108 / 1000 :=
    lt_of_le_of_lt (pow_le_pow_left₀ hpos.le hl.le 2) (by norm_num)
  filter_upwards [eventually_gt_atTop (0:ℕ), eventually_pairCount_mem
    (gt_mem_nhds hlog)] with n hn hs a
  have h : (pairCount n a:ℝ) / n < 108 / 1000 := hs a
  rw [div_lt_div_iff₀ (Nat.cast_pos.mpr hn) (by norm_num),mul_comm _ (1000:ℝ)] at h
  exact_mod_cast h.le

#print axioms disjoint
#print axioms middle_sub
#print axioms middle_prod
#print axioms lower_mass
#print axioms middle_mass
#print axioms rectangle
#print axioms pair_ceiling
end Erdos688.Ten
