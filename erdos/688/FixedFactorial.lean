import FixedDivisor
import Mathlib.Algebra.Group.ForwardDiff
import Mathlib.Algebra.Polynomial.Roots

/-!
# Erdős 688 · El divisor fijo divide al factorial del número de raíces

La diferencia finita de orden d de un polinomio mónico de grado d
es la constante d!. Su divisibilidad se prueba en los enteros, antes
de pasar al valor absoluto. El conjunto de raíces puede ser vacío.
-/

namespace Erdos688.Fixed
open Finset Polynomial

theorem dvd_difference {d : ℤ} {f : ℤ → ℤ} (h : ∀ z, d ∣ f z) (n : ℕ) (z : ℤ) :
    d ∣ (fwdDiff (1 : ℤ))^[n] f z := by
  induction n generalizing z with
  | zero => exact h z
  | succ n ih =>
    rw [Function.iterate_succ_apply', fwdDiff]
    exact dvd_sub (ih (z+1)) (ih z)

/-- Se usa el número de raíces y no el extremo del intervalo. -/
theorem divisor_dvd_card_factorial (T : Finset ℕ) :
    divisor T ∣ T.card.factorial := by
  let P : Polynomial ℤ := ∏ x ∈ T, (X - C (x : ℤ))
  have hm : P.leadingCoeff = 1 := monic_prod_X_sub_C (fun x : ℕ => (x : ℤ)) T
  have hn : P.natDegree = T.card :=
    natDegree_finsetProd_X_sub_C_eq_card T (fun x : ℕ => (x : ℤ))
  have hf (z : ℤ) : (divisor T : ℤ) ∣ P.eval z := by
    have h := (divisor_spec T (divisor T)).mp (dvd_refl _) z
    simpa only [P, eval_prod, eval_sub, eval_X, eval_C] using h
  have hu := dvd_difference hf P.natDegree 0
  rw [P.fwdDiff_iter_degree_eq_factorial, hm, hn, one_smul] at hu
  exact Int.natCast_dvd_natCast.mp hu

#print axioms dvd_difference
#print axioms divisor_dvd_card_factorial
end Erdos688.Fixed
