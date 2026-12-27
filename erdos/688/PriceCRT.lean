import PriceSites

/-!
# Error del segundo momento cruzado

Se combinan las dos asignaciones para cada par de etiquetas distintas.
Las coincidencias de la diagonal no cuestan nada. La estimación compara
directamente las dos cuentas y deja el producto |P|(|P|−1).
-/

namespace Erdos688.Price
open Finset Window Sync Redundancy Recover
open Energy (degree)

theorem pair_diff_row (n : ℕ) (a b : ℕ → ℕ) (p q : ℕ) (hp : p.Prime) (hq : q.Prime) :
    (∑ x ∈ interval n, (offBoth a b x p q - off (hit a x) p q)) ≤
      (if p=q then (0 : ℝ) else 2) := by
  by_cases h : p=q
  · subst q; simp [offBoth, off]
  have he (x : ℕ) : offBoth a b x p q = off (hit (Function.update b p (a p)) x) p q := by
    simp only [offBoth, off, hit, ite_eq_right h, Function.update_self,
      Function.update_of_ne (Ne.symm h)]
  simp only [he, sum_sub_distrib, ite_eq_right h]
  have ht := (abs_le.mp (off_row n (Function.update b p (a p)) p q hp hq)).2
  have hu := (abs_le.mp (off_row n a p q hp hq)).1
  linarith only [ht, hu]

theorem pair_diff_bound {P : Finset ℕ} (n : ℕ) (a b : ℕ → ℕ) (hp : ∀ p ∈ P, p.Prime) :
    (∑ x ∈ interval n, pairDiff (degree P a x) (degree P b x) (shared P a b x)) ≤
      2*(P.card : ℝ)*(P.card-1) := by
  let f := fun x p q => offBoth a b x p q - off (hit a x) p q
  have he : (∑ x ∈ interval n, pairDiff (degree P a x) (degree P b x) (shared P a b x)) =
      ∑ p ∈ P, ∑ q ∈ P, ∑ x ∈ interval n, f x p q := by
    simp only [← pair_diff_sum]
    rw [sum_comm]
    exact sum_congr rfl fun _ _ => sum_comm
  rw [he]
  refine le_trans (b := ∑ p ∈ P, ∑ q ∈ P, if p=q then (0 : ℝ) else 2) ?_ ?_
  · exact sum_le_sum fun p h₁ => sum_le_sum fun q h₂ => pair_diff_row n a b p q (hp p h₁) (hp q h₂)
  have hc (p : ℕ) (h : p ∈ P) :
      (∑ q ∈ P, if p=q then (0 : ℝ) else 2) = 2*((P.card : ℝ)-1) := by
    have hu (q : ℕ) : (if p=q then (0 : ℝ) else 2) = 2 - (if p=q then 2 else 0) := by
      split <;> norm_num
    simp only [hu, sum_sub_distrib, sum_const, nsmul_eq_mul, sum_ite_eq, ite_eq_left h]
    ring
  rw [sum_congr rfl hc, sum_const, nsmul_eq_mul]
  exact le_of_eq (by ring)

#print axioms pair_diff_row
#print axioms pair_diff_bound
end Erdos688.Price
