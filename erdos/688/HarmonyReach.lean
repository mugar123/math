import HarmonyGreedy

/-!
# Hasta dónde puede bajar el corte por este procedimiento

La pérdida uniforme en una banda que termina en la raíz o antes da,
con la traducción directa, un corte estrictamente mayor que log(2)/2.
-/

namespace Erdos688.Harmony
open First

theorem reach {u v ρ : ℝ} (hu : 0 < u) (huv : u < v) (hv : v ≤ 1)
    (ht : LossMargin u v ρ) : u/v * Real.exp (-(u/v)) ≤ cut ρ := by
  have he := loss_cap hu huv hv ht
  have hp := hu.trans huv
  calc
    _ = Real.exp (Real.log (u/v) + -(u/v)) := by
      rw [Real.exp_add, Real.exp_log (div_pos hu hp)]
    _ ≤ _ := by
      apply Real.exp_le_exp.mpr
      rw [Real.log_div hu.ne' hp.ne']
      rw [Real.log_div hp.ne' hu.ne'] at he
      linarith only [he]

theorem ratio_floor {u v ρ : ℝ} (hu : 0 < u) (huv : u < v) (hv : v ≤ 1/2)
    (ht : LossMargin u v ρ) (hc : cut ρ < u) : Real.log 2 < u/v := by
  have hp := hu.trans huv
  have h := (reach hu huv (hv.trans (by norm_num)) ht).trans_lt hc
  have he : Real.exp (-(u/v)) < (1:ℝ)/2 := by
    refine lt_of_lt_of_le ?_ hv
    apply lt_of_mul_lt_mul_left _ (div_pos hu hp).le
    rwa [div_mul_cancel₀ _ hp.ne']
  rw [Real.exp_neg, ← one_div] at he
  exact (Real.log_lt_iff_lt_exp (by norm_num : (0:ℝ) < 2)).mpr
    ((one_div_lt_one_div (Real.exp_pos _) (by norm_num : (0:ℝ) < 2)).mp he)

theorem loss_floor {u v ρ : ℝ} (hu : 0 < u) (huv : u < v) (hv : v ≤ 1/2)
    (ht : LossMargin u v ρ) (hc : cut ρ < u) : Real.log 2 / 2 < cut ρ := by
  have hp := hu.trans huv
  have hr := ratio_floor hu huv hv ht hc
  have hlt : u/v < 1 := (div_lt_one hp).mpr huv
  have h₀ := mul_pos (sub_pos.mpr hr) (sub_pos.mpr hlt)
  have he := mul_le_mul_of_nonneg_left (Real.add_one_le_exp (Real.log 2 - u/v))
    (div_pos hu hp).le
  rw [sub_eq_add_neg, Real.exp_add, Real.exp_log (by norm_num : (0:ℝ) < 2)] at he
  linarith only [h₀,he,reach hu huv (hv.trans (by norm_num)) ht]

#print axioms reach
#print axioms ratio_floor
#print axioms loss_floor
end Erdos688.Harmony
