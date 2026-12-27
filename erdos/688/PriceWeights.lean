import RecoverCriterion

/-!
# Pesos para la aproximación con factor 39/25

Las funciones son reales y los grados naturales. La corrección en el
grado tres suma 1/300 al incremento habitual. No se divide por cero
para definir k o h, tampoco en los grados cero y uno.
-/

namespace Erdos688.Price
open Finset Window Sync Redundancy Recover
open Energy (degree)

noncomputable def rise (b : ℕ) : ℝ :=
  if b = 0 then 0 else 1 - 1/(b : ℝ) + (if b = 3 then 1/300 else 0)

noncomputable def slope (d : ℕ) : ℝ :=
  if d < 2 then 0 else if d ≤ 3 then 1/(2*(d : ℝ))
  else 1/(2*((d : ℝ)-1)) - 1/((d : ℝ)-1)^3

noncomputable def adjust (b : ℕ) : ℝ := if b = 3 then 1/100 else 0

noncomputable def chip (b : ℕ) : ℝ := if b = 2 then 1/300 else 0

theorem rise_next (b : ℕ) :
    rise (b+1) = 1 - 1/((b : ℝ)+1) + chip b := by
  simp only [rise, Nat.succ_ne_zero, ite_false, Nat.cast_add, Nat.cast_one, chip,
    show b + 1 = 3 ↔ b = 2 by omega]

theorem rise_cost (b : ℕ) :
    (b : ℝ)*rise b = (↑(b-1) : ℝ) + adjust b := by
  by_cases hb : b = 0
  · subst b; norm_num [adjust, rise]
  rw [rise, ite_eq_right hb, adjust, Nat.cast_sub (show 1 ≤ b by omega), Nat.cast_one]
  by_cases ht : b = 3
  · subst b; norm_num
  have hh : (b : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hb
  simp only [ite_eq_right ht, add_zero]
  field_simp

theorem rise_small (b : ℕ) : rise b ≤ 1 := by
  by_cases h : b = 3
  · subst b; norm_num [rise]
  unfold rise
  split
  · exact zero_le_one
  · rw [add_zero]
    exact sub_le_self _ (by positivity)

theorem rise_half {b : ℕ} (h : 2 ≤ b) : 1/2 ≤ rise b := by
  rw [rise, ite_eq_right (show b ≠ 0 by omega)]
  have he : 1/(b : ℝ) ≤ 1/2 :=
    one_div_le_one_div_of_le (by norm_num) (by exact_mod_cast h)
  have hc : (0 : ℝ) ≤ if b = 3 then 1/300 else 0 := by split <;> norm_num
  linarith only [he, hc]

theorem rise_step (b : ℕ) : rise b ≤ rise (b+1) := by
  by_cases h : b ≤ 3
  · interval_cases b <;> norm_num [rise]
  rw [rise_next, chip, ite_eq_right (show b ≠ 2 by omega), rise,
    ite_eq_right (show b ≠ 0 by omega), ite_eq_right (show b ≠ 3 by omega)]
  have ht : (0 : ℝ) < b := Nat.cast_pos.mpr (by omega)
  have hk := one_div_le_one_div_of_le ht (show (b : ℝ) ≤ b+1 by linarith only)
  linarith only [hk]

theorem slope_mul {d : ℕ} (hd : 2 ≤ d) :
    1/2 ≤ (d : ℝ)*slope d ∧ (d : ℝ)*slope d ≤ 1 := by
  by_cases h : d ≤ 3
  · interval_cases d <;> norm_num [slope]
  rw [slope, ite_eq_right (show ¬d < 2 by omega), ite_eq_right h]
  have hl : (4 : ℝ) ≤ d := by exact_mod_cast (show 4 ≤ d by omega)
  have hh : (0 : ℝ) < d - 1 := by linarith
  constructor
  · field_simp
    nlinarith only [sq_nonneg ((d : ℝ)-4), hl]
  · have hm := mul_le_mul_of_nonneg_left
      (sub_le_self (1/(2*((d : ℝ)-1))) (show 0 ≤ 1/((d : ℝ)-1)^3 by positivity))
      (Nat.cast_nonneg (α := ℝ) d)
    refine hm.trans ?_
    field_simp
    linarith only [hl]

theorem slope_nonneg (d : ℕ) : 0 ≤ slope d := by
  by_cases hd : d < 2
  · rw [slope, ite_eq_left hd]
  have hu := (slope_mul (show 2 ≤ d by omega)).1
  by_contra! h
  linarith only [hu, mul_nonpos_of_nonneg_of_nonpos (Nat.cast_nonneg (α := ℝ) d) h.le]

theorem twice_step {d : ℕ} (hd : 2 ≤ d) : 1/2 ≤ 2*((d : ℝ)-1)*slope d := by
  have hi : (2 : ℝ) ≤ d := by exact_mod_cast hd
  refine (slope_mul hd).1.trans ?_
  exact mul_le_mul_of_nonneg_right (by linarith only [hi]) (slope_nonneg d)

#print axioms rise_cost
#print axioms rise_step
#print axioms slope_mul
#print axioms twice_step
end Erdos688.Price
