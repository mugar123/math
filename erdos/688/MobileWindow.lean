import MobileSupport

/-!
# Elección y redondeo de la ventana

Los productos que compiten con la ventana de longitud n^0,83 son
O(n^0,805) y al menos una constante por n^0,875.
-/

open Filter
namespace Erdos688.Mobile
open Finset Bands Sync Gap Fractional

noncomputable def width (n : ℕ) := ⌈(n:ℝ)^(83/100:ℝ)⌉₊
noncomputable def allowance (n : ℕ) : ℝ := (n:ℝ)^2 / (20000000000 * (base n)^3)

theorem enough_width :
    ∀ᶠ n : ℕ in atTop, 40 * base n * (upper n).card ≤ (width n:ℝ) := by
  filter_upwards [eventually_gt_atTop (0:ℕ),base_bounds,
    power_eventually (by norm_num : (3:ℝ)/8 + 43/100 < 83/100) (by norm_num : (0:ℝ) < 40)]
    with n hn hb he
  have hn' := Nat.cast_pos (α := ℝ) |>.mpr hn
  calc
    _ ≤ 40 * (n:ℝ)^(3/8:ℝ) * (n:ℝ)^(43/100:ℝ) :=
      mul_le_mul (mul_le_mul_of_nonneg_left hb.2 (by norm_num))
        (band_max n (38/100) (43/100)) (Nat.cast_nonneg _) (by positivity)
    _ = 40 * (n:ℝ)^(3/8 + 43/100:ℝ) := by rw [mul_assoc,Real.rpow_add hn']
    _ ≤ _ := he.trans (Nat.le_ceil _)

theorem width_le :
    ∀ᶠ n : ℕ in atTop, (width n:ℝ) ≤ allowance n := by
  filter_upwards [eventually_ge_atTop (1:ℕ),base_bounds,
    power_eventually (by norm_num : (83:ℝ)/100 + 3/8*(↑(3:ℕ):ℝ) < 2)
      (by norm_num : (0:ℝ) < 40000000000)] with n hn hb he
  have hn' : 0 < (n:ℝ) := Nat.cast_pos.mpr hn
  have hp : 0 < base n := Real.rpow_pos_of_pos hn' _
  apply (le_div_iff₀ (by positivity : 0 < 20000000000 * (base n)^3)).mpr
  calc
    _ ≤ (2 * (n:ℝ)^(83/100:ℝ)) * (20000000000 * ((n:ℝ)^(3/8:ℝ))^3) :=
      mul_le_mul (window_bound hn (by norm_num : (0:ℝ) ≤ 83/100)).2
        (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hp.le hb.2 3) (by norm_num))
        (by positivity) (by positivity)
    _ = 40000000000 * (n:ℝ)^(83/100 + 3/8*(↑(3:ℕ):ℝ)) := by
      rw [Real.rpow_add hn',Real.rpow_mul_natCast hn'.le]
      ring
    _ ≤ (n:ℝ)^(2:ℝ) := he
    _ = _ := by norm_cast

theorem allowance_le :
    ∀ᶠ n : ℕ in atTop, allowance n ≤ n := by
  filter_upwards [eventually_ge_atTop (1:ℕ),base_bounds] with n hn hb
  have hn' : 1 ≤ (n:ℝ) := by exact_mod_cast hn
  have hn0 := zero_lt_one.trans_le hn'
  have hp : 0 < base n := Real.rpow_pos_of_pos hn0 _
  have hk : (n:ℝ) ≤ (base n)^3 := by
    refine le_trans ?_ (pow_le_pow_left₀ (by positivity) hb.1 3)
    rw [← Real.rpow_mul_natCast hn0.le]
    simpa using Real.rpow_le_rpow_of_exponent_le hn'
      (by norm_num : (1:ℝ) ≤ 9/25*(↑(3:ℕ):ℝ))
  apply (div_le_iff₀ (by positivity : 0 < 20000000000 * (base n)^3)).mpr
  rw [sq]
  exact mul_le_mul_of_nonneg_left (hk.trans (le_mul_of_one_le_left (by positivity)
    (by norm_num : (1:ℝ) ≤ 20000000000))) hn0.le

theorem small_square :
    ∀ᶠ n : ℕ in atTop, 1740800 * (base n)^2 ≤ n := by
  filter_upwards [eventually_gt_atTop (0:ℕ),base_bounds,
    power_eventually (by norm_num : (3:ℝ)/8*(↑(2:ℕ):ℝ) < 1)
      (by norm_num : (0:ℝ) < 1740800)] with n hn hb he
  have hp : 0 < base n := Real.rpow_pos_of_pos (Nat.cast_pos.mpr hn) _
  rw [Real.rpow_mul_natCast (Nat.cast_nonneg n), Real.rpow_one] at he
  exact le_trans (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hp.le hb.2 2) (by norm_num)) he

#print axioms enough_width
#print axioms width_le
#print axioms allowance_le
#print axioms small_square

end Erdos688.Mobile
