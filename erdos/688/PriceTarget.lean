import PriceLimit
import Mathlib.Analysis.Complex.ExponentialBounds

/-!
# Consecuencias numéricas condicionales de B-197

Se usa como margen 0,033776, ligeramente mayor que el valor crítico.
Se conserva el margen real al pasar de la recuperación a los huecos.
-/

namespace Erdos688.Price
open Finset Bands Redundancy Filter Topology

theorem cut_lt : targetCut (33776/1000000) < 35999999/100000000 := by
  rw [targetCut,show (-1:ℝ) - 25*(33776/1000000)/39 =
    -(1+25*(33776/1000000)/39) by ring, Real.exp_neg, ← one_div]
  apply (div_lt_iff₀ (Real.exp_pos _)).mpr
  refine lt_of_lt_of_le ?_ (mul_le_mul_of_nonneg_left
    (Real.sum_le_exp_of_nonneg (by norm_num) 13) (by norm_num))
  norm_num [sum_range_succ,Nat.factorial]

theorem spare : (34:ℝ)/1000000000 <
    1 + 25*(33776/1000000)/39 - Real.log (1/((9:ℝ)/25)) := by
  have hh : Real.log (1/((9:ℝ)/25)) < 1021651248/1000000000 := by
    apply (Real.log_lt_iff_lt_exp (by norm_num : (0:ℝ) < 1/(9/25))).mpr
    refine lt_of_lt_of_le ?_ (Real.sum_le_exp_of_nonneg (by norm_num) 13)
    norm_num [sum_range_succ,Nat.factorial]
  linarith only [hh]

theorem below36 (ht : Margin (9/25) (33776/1000000)) :
    limsup epsilonFunction atTop < 35999999/100000000 ∧
    limsup epsilonFunction atTop < 9/25 := by
  have hh := upper_limit (by norm_num) (cut_lt.trans (by norm_num)) ht
  exact ⟨hh.trans_lt cut_lt, hh.trans_lt (cut_lt.trans (by norm_num))⟩

theorem holes36 (ht : Margin (9/25) (33776/1000000)) :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ,
      (n:ℝ)*(34/1000000000) < ((missing n (band n (9/25) 1) a).card : ℝ) :=
  holes_eventually (by norm_num) (by norm_num) le_rfl ht spare

#print axioms cut_lt
#print axioms spare
#print axioms below36
#print axioms holes36
end Erdos688.Price
