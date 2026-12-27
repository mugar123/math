import ForecastChoice

/-!
# La regla de varios niveles

El nivel de una posición cuenta cuántas veces estuvo en la propuesta
fallida mientras seguía libre. Cada función se congela al llegar al tope j.
-/
namespace Erdos688.Forecast.Tier
open Finset Proposal

noncomputable def v (j l : ℕ) : ℝ := 2 ^ min j l
noncomputable def w (j l : ℕ) : ℝ := (j + 2 - (min j l : ℕ) : ℝ) * v j l
noncomputable def change (j l : ℕ) : ℝ := ((j:ℝ) - (min j l : ℕ)) * v j l
noncomputable def inc (f : Weight) (l : ℕ) := f (l+1) - f l

variable {j l J : ℕ}

theorem v_zero (j : ℕ) : v j 0 = 1 := by simp [v]
theorem w_zero (j : ℕ) : w j 0 = j + (2:ℝ) := by simp [w,v_zero]
theorem v_pos (j l : ℕ) : 0 < v j l := by unfold v; positivity
theorem v_le (j l : ℕ) : v j l ≤ 2^j :=
  pow_le_pow_right₀ (by norm_num) (min_le_left _ _)
theorem v_mono (hj : j ≤ J) (l : ℕ) : v j l ≤ v J l :=
  pow_le_pow_right₀ (by norm_num) (show min j l ≤ min J l by omega)

theorem v_inc (j l : ℕ) : inc (v j) l ≤ v j l := by
  by_cases hl : l < j
  · rw [inc,v,v,min_eq_right hl.le,min_eq_right (Nat.succ_le_of_lt hl),pow_succ]
    linarith
  rw [inc,v,v,min_eq_left (le_of_not_gt hl),min_eq_left (by omega)]
  have he : (0:ℝ) < 2 ^ j := by positivity
  linarith

theorem change_nonneg (j l : ℕ) : 0 ≤ change j l :=
  mul_nonneg (sub_nonneg.mpr (Nat.cast_le.mpr (min_le_left j l))) (v_pos j l).le

theorem change_cap (j l : ℕ) : change j l ≤ 2^j := by
  let k := min j l
  have hk : k ≤ j := min_le_left _ _
  have hx : ∀ a : ℕ, (a:ℝ) ≤ 2^a := by
    intro a
    induction a with
    | zero => norm_num
    | succ a ih =>
      have ho : (1:ℝ) ≤ 2^a := one_le_pow₀ (by norm_num)
      rw [Nat.cast_succ,pow_succ]
      linarith
  have hh := hx (j-k)
  rw [Nat.cast_sub hk] at hh
  refine le_trans (mul_le_mul_of_nonneg_right hh (v_pos j l).le) ?_
  change (2:ℝ)^(j-k) * 2^k ≤ 2^j
  rw [←pow_add,Nat.sub_add_cancel hk]

theorem w_formula (j l : ℕ) : w j l = 2 * v j l + change j l := by
  rw [w,change]
  ring

theorem w_inc (j l : ℕ) : inc (w j) l = change j l := by
  by_cases hl : l < j
  · simp only [inc,w,change,v,min_eq_right (Nat.succ_le_of_lt hl),min_eq_right hl.le,
      Nat.cast_succ,pow_succ]
    ring
  simp [inc,w,v,change,min_eq_left (le_of_not_gt hl),min_eq_left (by omega : j ≤ l+1)]

theorem w_cap (j l : ℕ) : w j l ≤ 2^(j+1) := by
  have hm : Monotone (w j) := by
    refine monotone_nat_of_le_succ fun i => ?_
    have he := w_inc j i
    unfold inc at he
    linarith only [he,change_nonneg j i]
  have he (k : ℕ) (hk : j ≤ k) : w j k = 2^(j+1) := by
    rw [w,v,min_eq_left hk,pow_succ]
    ring
  exact (hm (le_max_left l j)).trans (he _ (le_max_right l j)).le

theorem w_le_v (hj : j ≤ J) (l : ℕ) : w j l ≤ (j+2:ℝ) * v J l := by
  refine mul_le_mul ?_ (v_mono hj l) (v_pos j l).le (by positivity)
  exact sub_le_self _ (Nat.cast_nonneg _)

#print axioms change_cap
#print axioms w_inc
#print axioms w_cap
end Erdos688.Forecast.Tier
