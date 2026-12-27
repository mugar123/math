import CutEstimateMass

/-!
# Erdős 688 · Localización del supremo fraccionario para todo n > 1

La desigualdad log t ≤ t − 1 en dos cocientes recíprocos permite conservar
el factor a de la cota de error al despejar el exponente.
-/

namespace Erdos688.CutEstimate
open Bands Fractional

/-- Condición necesaria en cada corte positivo factible, con el recuento real de primos. -/
theorem covered_bound {n : ℕ} (hn : 1 < n) {a : ℝ} (ha : 0 < a) (hc : Covers n a) :
    (a - Real.exp (-1)) * Real.log n ≤
      3 + Real.log 4 + ((↑(band n a 1).card : ℝ) / n) * (a * Real.log n) := by
  have ha1 : a ≤ 1 := le_of_not_gt fun h => at_one hn.le (lower_cut hn.le h.le hc)
  have hl := Real.log_pos (show 1 < (n : ℝ) by exact_mod_cast hn)
  have ht := Real.log_le_sub_one_of_pos (div_pos (Real.exp_pos (-1)) ha)
  rw [Real.log_div (Real.exp_pos _).ne' ha.ne', Real.log_exp] at ht
  have ht' := mul_le_mul_of_nonneg_right ht ha.le
  rw [sub_mul, sub_mul, div_mul_cancel₀ _ ha.ne'] at ht'
  have hu := (abs_le.mp (tail_error hn ha ha1)).2
  have hm := mul_le_mul_of_nonneg_right (mass_needed hn hc) (mul_pos ha hl).le
  linarith only [hu, hm, mul_le_mul_of_nonneg_right ht' hl.le]

/-- Condición suficiente. La mezcla uniforme puede alcanzar uno con igualdad. -/
theorem uniform_test {n : ℕ} (hn : 1 < n) {a : ℝ} (ha : 0 < a) (ha1 : a ≤ 1)
    (h : Real.exp (-1) * (3 + Real.log 4) ≤
      (Real.exp (-1) - a) * (a * Real.log n)) :
    Covers n a := by
  have hl := Real.log_pos (show 1 < (n : ℝ) by exact_mod_cast hn)
  have he := Real.exp_pos (-1)
  have ht := Real.log_le_sub_one_of_pos (div_pos ha he)
  rw [Real.log_div ha.ne' he.ne', Real.log_exp] at ht
  have ht' := mul_le_mul_of_nonneg_right ht he.le
  rw [sub_mul, sub_mul, div_mul_cancel₀ _ he.ne'] at ht'
  have hm := (abs_le.mp (tail_error hn ha ha1)).1
  apply Gap.uniform_cover
  apply (mul_le_mul_iff_left₀ (mul_pos he (mul_pos ha hl))).mp
  linarith only [h, mul_le_mul_of_nonneg_left hm he.le,
    mul_le_mul_of_nonneg_right ht' (mul_pos ha hl).le]

/-- Cota superior sin hipótesis de tamaño ni de factibilidad del supremo. -/
theorem upper {n : ℕ} (hn : 1 < n) :
    exponent n ≤ Real.exp (-1) + (3 + 2 * Real.log 4) / Real.log n := by
  have hl := Real.log_pos (show 1 < (n : ℝ) by exact_mod_cast hn)
  have h4 := Real.log_nonneg (by norm_num : (1 : ℝ) ≤ 4)
  have hpos : 0 ≤ Real.exp (-1) + (3 + 2 * Real.log 4) / Real.log n := by positivity
  refine Real.sSup_le (fun a hc => ?_) hpos
  rcases le_or_gt a 0 with ha | ha
  · exact ha.trans hpos
  rw [add_comm, ← sub_le_iff_le_add, le_div_iff₀ hl]
  linarith only [covered_bound hn ha hc, count_cost hn a]

/-- Si el corte propuesto es pequeño se comprueba en su lugar el corte e⁻². -/
theorem lower {n : ℕ} (hn : 1 < n) :
    Real.exp (-1) - Real.exp 1 * (3 + Real.log 4) / Real.log n ≤ exponent n := by
  have hl := Real.log_pos (show 1 < (n : ℝ) by exact_mod_cast hn)
  let α := Real.exp (-1)
  let D := 3 + Real.log 4
  let K := Real.exp 1 * D
  let a := α - K / Real.log n
  have hα : 0 < α := Real.exp_pos _
  have hα1 : α ≤ 1 := Real.exp_le_one_iff.mpr (by norm_num)
  have hD : 0 < D := by
    have := Real.log_nonneg (by norm_num : (1 : ℝ) ≤ 4)
    unfold D
    positivity
  have hK : 0 < K := mul_pos (Real.exp_pos _) hD
  have hprod : α * K = D := by
    unfold K α
    rw [Real.exp_neg, inv_mul_cancel_left₀ (Real.exp_pos _).ne']
  have hstep : (α - a) * Real.log n = K := by
    rw [show α - a = K / Real.log n by unfold a; ring, div_mul_cancel₀ _ hl.ne']
  change a ≤ exponent n
  rcases le_or_gt a 0 with ha | ha
  · exact ha.trans (Fractional.nonneg hn.le)
  rcases le_or_gt (α * α) a with hlo | hlo
  · refine (below hn (uniform_test hn ha
      ((sub_le_self α (div_pos hK hl).le).trans hα1) ?_)).le
    calc
      α * D = (α * α) * K := by rw [mul_assoc, hprod]
      _ ≤ a * K := mul_le_mul_of_nonneg_right hlo hK.le
      _ = (α - a) * (a * Real.log n) := by rw [← hstep]; ring
  · refine hlo.le.trans (below hn (Gap.uniform_cover ?_)).le
    have hh : D ≤ α * α * Real.log n := by
      have hh' : K ≤ α * Real.log n := by
        rw [← hstep]
        exact mul_le_mul_of_nonneg_right (sub_le_self _ ha.le) hl.le
      rw [← hprod, mul_assoc]
      exact mul_le_mul_of_nonneg_left hh' hα.le
    have hpos := mul_pos (mul_pos hα hα) hl
    have hα2 := (mul_le_of_le_one_left hα.le hα1).trans hα1
    have hm := (abs_le.mp (tail_error hn (mul_pos hα hα) hα2)).1
    have he : Real.log (α * α) = -2 := by
      rw [Real.log_mul hα.ne' hα.ne', show α = Real.exp (-1) by rfl, Real.log_exp]
      norm_num
    rw [he] at hm
    apply (mul_le_mul_iff_left₀ hpos).mp
    unfold D at hh
    linarith only [hm, hh]

#print axioms covered_bound
#print axioms uniform_test
#print axioms upper
#print axioms lower

end Erdos688.CutEstimate
