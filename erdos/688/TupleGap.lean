import TupleTransfer
import TupleDiameter
import RowFractionNumbers

/-!
# Erdős 688 · Una implicación cuantitativa desde el diámetro admisible

El teorema final es condicional. No se suponen estimaciones nuevas sobre
la distribución de primos. Falta demostrar la cota sobre las tuplas.
-/

namespace Erdos688.Tuple
open Finset Filter

theorem limit_of_upper (h : Upper (102/100)) :
    limsup epsilonFunction atTop ≤ Real.exp (-1 - 1/1021 * Real.log (375/368)) := by
  have he : Real.exp (-1) ≤ 46/125 := by linarith only [Real.exp_neg_one_lt_d9]
  have hm := RowFraction.limit (v := 3/8) (by norm_num) (by norm_num) he
    (by norm_num) (by norm_num) (by norm_num) (occupied h)
  rw [show (3/8:ℝ)/(46/125) = 375/368 by norm_num] at hm
  exact hm

theorem numeric :
    Real.exp (-1 - 1/1021 * Real.log (375/368)) < 367873/1000000 := by
  have hl := Real.log_le_sub_one_of_pos (by positivity : 0 < ((375/368:ℝ)⁻¹))
  rw [Real.log_inv] at hl
  let d := 1/1021 * Real.log (375/368)
  have he : 1 + 7/(1021*375:ℝ) ≤ Real.exp d := by
    refine le_trans ?_ (Real.add_one_le_exp d)
    unfold d
    norm_num at hl ⊢
    linarith only [hl]
  change Real.exp (-1 - d) < _
  rw [show (-1:ℝ) - d = -(1+d) by ring, Real.exp_neg, inv_eq_one_div,
    div_lt_iff₀ (Real.exp_pos _), Real.exp_add]
  have hr := mul_le_mul_of_nonneg_left he (Real.exp_pos 1).le
  linarith only [hr, Real.exp_one_gt_d9]

theorem strict_of_upper (h : Upper (102/100)) :
    limsup epsilonFunction atTop < 367873/1000000 ∧
    limsup epsilonFunction atTop < Real.exp (-1) := by
  have hu := (limit_of_upper h).trans_lt numeric
  refine ⟨hu,hu.trans ?_⟩
  rw [Real.exp_neg, inv_eq_one_div, lt_div_iff₀ (Real.exp_pos _)]
  linarith only [Real.exp_one_lt_d9]

theorem strict_of_diameter (h : DiameterFloor (99/100)) :
    limsup epsilonFunction atTop < 367873/1000000 ∧
    limsup epsilonFunction atTop < Real.exp (-1) :=
  strict_of_upper (upper_of_diameter h)

/-- Consecuencia incondicional para cualquier intento de alcanzar el corte. -/
theorem short_tuples (h : 367873/1000000 ≤ limsup epsilonFunction atTop) :
    ∃ᶠ k : ℕ in atTop, ∃ A : Finset ℕ, A.card = k ∧ Admissible A ∧
      ∃ a b : ℕ, A ⊆ Icc a b ∧ (b:ℝ) - a < 99/100*k*Real.log k := by
  by_contra! hbad
  apply (not_lt_of_ge h)
  apply (strict_of_diameter ?_).1
  filter_upwards [hbad] with k hk A ha hA a b hab
  exact hk A ha hA a b hab

#print axioms limit_of_upper
#print axioms numeric
#print axioms strict_of_upper
#print axioms strict_of_diameter
#print axioms short_tuples
end Erdos688.Tuple
