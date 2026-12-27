import Mathlib.Basic.Real.Basic
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-!
# Mayorantes de Bonferroni de orden par

Una banda puede tener cualquier número de aciertos, incluso cero.
El parámetro k es la mitad del orden de truncación.
-/
namespace Erdos688.Sieve
open Finset

noncomputable def clear (n : ℕ) : ℝ := if n = 0 then 1 else 0
noncomputable def upper (k n : ℕ) : ℝ :=
  ((∑ i ∈ range (2*k+1), ((-1)^i * n.choose i : ℤ)) : ℤ)
noncomputable def tail (k n : ℕ) : ℝ := (n.choose (2*k+1) : ℝ)

theorem upper_succ (k n : ℕ) : upper k (n+1) = n.choose (2*k) := by
  unfold upper
  rw [Int.alternating_sum_range_choose_eq_choose, pow_mul]
  simp

theorem upper_empty (k : ℕ) : upper k 0 = 1 := by
  unfold upper
  rw [sum_eq_single 0]
  · simp
  · intro j _ hj
    rw [Nat.choose_eq_zero_of_lt (by omega : 0 < j)]
    simp
  · simp

theorem clear_nonneg (n : ℕ) : 0 ≤ clear n := by
  unfold clear
  split <;> norm_num

theorem tail_nonneg (k n : ℕ) : 0 ≤ tail k n := by
  unfold tail
  positivity

theorem clear_le (k n : ℕ) : clear n ≤ upper k n := by
  cases n with
  | zero => simp [clear,upper_empty]
  | succ n =>
    rw [upper_succ]
    simp [clear]

theorem upper_nonneg (k n : ℕ) : 0 ≤ upper k n :=
  (clear_nonneg n).trans (clear_le k n)

theorem upper_cost (k n : ℕ) : upper k n ≤ tail k n + clear n := by
  cases n with
  | zero => simp [clear,upper_empty,tail]
  | succ n =>
    rw [upper_succ]
    simp [clear,tail,Nat.choose_succ_succ']

#print axioms upper_succ
#print axioms upper_empty
#print axioms clear_le
#print axioms upper_cost
end Erdos688.Sieve
