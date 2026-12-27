import FixedUnion

/-!
# Erdős 688 · Una franja diádica para la unión local

En la escala Q = ⌊L^(3/4)⌋, el intervalo (Q, 2Q] está contenido en la
franja fija. El teorema de los números primos da al menos L^(3/4)/(2 log L)
primos, cantidad que domina toda potencia de exponente menor que 3/4.
-/
open Filter
namespace Erdos688.Local
open PrimeBridge Bands

noncomputable def scale (L : ℕ) := ⌊(L : ℝ)^((3:ℝ)/4)⌋₊

theorem scale_le (L : ℕ) : (scale L : ℝ) ≤ (L : ℝ)^((3:ℝ)/4) :=
  Nat.floor_le (Real.rpow_nonneg (Nat.cast_nonneg L) _)

private theorem eventually_pow_large {a : ℝ} (ha : 0 < a) (c : ℝ) :
    ∀ᶠ L : ℕ in atTop, c ≤ (L:ℝ)^a := by
  have hn : Tendsto (fun n : ℕ => (n : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  exact ((tendsto_rpow_atTop ha).comp hn).eventually (eventually_ge_atTop c)

theorem eventually_scale_subset :
    ∀ᶠ L : ℕ in atTop, mods (2*scale L) (scale L) ⊆ band L (3/4) (99/100) := by
  filter_upwards [eventually_gt_atTop (0:ℕ),
    eventually_pow_large (by norm_num : (0:ℝ) < 24/100) 2] with L hL h q hq
  obtain ⟨hq,hpr⟩ := Finset.mem_filter.mp hq
  obtain ⟨hl,hu⟩ := Finset.mem_Ioc.mp hq
  refine (mem_band ..).mpr ⟨⟨(Nat.floor_lt (Real.rpow_nonneg (Nat.cast_nonneg L) _)).mp hl,?_⟩,hpr⟩
  rw [show (99:ℝ)/100 = 24/100 + 3/4 by norm_num, Real.rpow_add (Nat.cast_pos.mpr hL)]
  have he : (q:ℝ) ≤ 2 * (scale L : ℝ) := by exact_mod_cast hu
  exact he.trans (mul_le_mul h (scale_le L) (by positivity) (by positivity))

private theorem count_le (L : ℕ) {z : ℝ} (hz : z ≤ 2 * (scale L:ℝ)) :
    (Nat.primeCounting ⌊z⌋₊ : ℝ) ≤
      ((scale L).primeCounting:ℝ) + (mods (2*scale L) (scale L)).card := by
  have hle : ⌊z⌋₊ ≤ 2 * scale L := by
    have hh : z ≤ (↑(2 * scale L) : ℝ) := by simpa only [Nat.cast_mul, Nat.cast_ofNat] using hz
    simpa only [Nat.floor_natCast] using Nat.floor_le_floor hh
  have hsub : (⌊z⌋₊).primesLE ⊆ (scale L).primesLE ∪ mods (2*scale L) (scale L) := by
    intro p hp
    obtain ⟨hpz, hpr⟩ := Nat.mem_primesLE.mp hp
    rcases Nat.lt_or_ge (scale L) p with h | h
    · exact Finset.mem_union.mpr (.inr (Finset.mem_filter.mpr
        ⟨Finset.mem_Ioc.mpr ⟨h,hpz.trans hle⟩,hpr⟩))
    · exact Finset.mem_union.mpr (.inl (Nat.mem_primesLE.mpr ⟨h,hpr⟩))
  have hh := (Finset.card_le_card hsub).trans (Finset.card_union_le _ _)
  rw [Nat.primesLE_card_eq_primeCounting, Nat.primesLE_card_eq_primeCounting] at hh
  exact_mod_cast hh

theorem eventually_scale_real :
    ∀ᶠ L : ℕ in atTop, (L:ℝ)^((3:ℝ)/4) / (2 * Real.log L) ≤
      ((mods (2*scale L) (scale L)).card : ℝ) := by
  have hnat : Tendsto (fun n : ℕ => (n : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have hx := (tendsto_rpow_atTop (by norm_num : (0:ℝ) < 3/4)).comp hnat
  have hz := hx.const_mul_atTop (by norm_num : (0:ℝ) < 9/5)
  filter_upwards [eventually_gt_atTop (1:ℕ), eventually_pow_large (by norm_num : (0:ℝ) < 6/100) 2,
    hx.eventually (eventually_ge_atTop 10),
    hx.eventually (primeCounting_ratio_upper (by norm_num : (1:ℝ) < 9/8)),
    hz.eventually (primeCounting_ratio_lower (by norm_num : (9:ℝ)/10 < 1))]
    with L hL h6 hx10 hu hl
  let x := (L:ℝ)^((3:ℝ)/4)
  let z := (9:ℝ)/5*x
  change 10 ≤ x at hx10
  change ((scale L).primeCounting:ℝ) ≤ 9/8 * (x / Real.log x) at hu
  change 9/10 * (z / Real.log z) ≤ (Nat.primeCounting ⌊z⌋₊ : ℝ) at hl
  have hL' : 1 < (L:ℝ) := by exact_mod_cast hL
  have hL0 := zero_lt_one.trans hL'
  have hLlog := Real.log_pos hL'
  have hx0 : 0 < x := by linarith
  have hz1 : 1 < z := by dsimp [z]; linarith
  have hzy : z ≤ 2 * (scale L:ℝ) := by
    change 9 / 5 * x ≤ 2 * (⌊x⌋₊:ℝ)
    linarith [Nat.lt_floor_add_one x]
  have hlog : Real.log z ≤ 81/100 * Real.log L := by
    have hzle : z ≤ (L:ℝ)^((81:ℝ)/100) := by
      rw [show (81:ℝ)/100 = 6/100 + 3/4 by norm_num, Real.rpow_add hL0]
      exact mul_le_mul_of_nonneg_right ((by norm_num : (9:ℝ)/5 ≤ 2).trans h6) hx0.le
    simpa only [Real.log_rpow hL0] using Real.log_le_log (zero_lt_one.trans hz1) hzle
  have hupper : ((scale L).primeCounting:ℝ) ≤ 3/2 * (x / Real.log L) := by
    refine hu.trans (le_of_eq ?_)
    dsimp [x]
    rw [Real.log_rpow hL0]
    ring
  have hlower : 2 * (x / Real.log L) ≤ (Nat.primeCounting ⌊z⌋₊ : ℝ) := by
    refine le_trans ?_ ((mul_le_mul_of_nonneg_left
      (div_le_div_of_nonneg_left (zero_lt_one.trans hz1).le (Real.log_pos hz1) hlog)
      (by norm_num : (0:ℝ) ≤ 9/10)).trans hl)
    dsimp [z]
    field_simp
    linarith
  change x / (2 * Real.log L) ≤ _
  rw [show x / (2 * Real.log L) = 1/2 * (x / Real.log L) by ring]
  linarith only [hupper,hlower,count_le L hzy]

theorem eventually_scale_lower {β : ℝ} (hb : β < 3/4) :
    ∀ᶠ L : ℕ in atTop, (L:ℝ)^β ≤ ((mods (2*scale L) (scale L)).card : ℝ) := by
  have hnat : Tendsto (fun n : ℕ => (n : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have hlog := (isLittleO_log_rpow_atTop (sub_pos.mpr hb)).bound (by norm_num : (0:ℝ) < 1/2)
  filter_upwards [eventually_scale_real, eventually_gt_atTop (1:ℕ), hnat.eventually hlog]
    with L h hL hl
  have hL' : 1 < (L:ℝ) := by exact_mod_cast hL
  have hL0 := zero_lt_one.trans hL'
  have hLlog := Real.log_pos hL'
  change ‖Real.log L‖ ≤ 1/2 * ‖(L:ℝ)^((3:ℝ)/4 - β)‖ at hl
  rw [Real.norm_eq_abs, Real.norm_eq_abs, abs_of_pos hLlog,
    abs_of_pos (Real.rpow_pos_of_pos hL0 _)] at hl
  refine le_trans ?_ h
  rw [le_div_iff₀ (by positivity)]
  calc
    _ ≤ (L:ℝ)^β * (L:ℝ)^((3:ℝ)/4 - β) :=
      mul_le_mul_of_nonneg_left (by linarith only [hl]) (by positivity)
    _ = _ := by rw [← Real.rpow_add hL0, add_sub_cancel]

#print axioms eventually_scale_subset
#print axioms eventually_scale_real
#print axioms eventually_scale_lower
end Erdos688.Local
