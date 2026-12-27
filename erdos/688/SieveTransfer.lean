import SieveExpand
import Mathlib.Data.Nat.Prime.Basic

/-!
# Un minorante de primos de signo cualquiera

La comparación se hace con un mayorante no negativo. El pago
de las bandas no vacías se restringe a los primos verdaderos.
-/
namespace Erdos688.Sieve
open Finset

variable {ι : Type*} [DecidableEq ι]

theorem signed_point (s : Finset ι) (k v : ι → ℕ) (p : ℕ) (Y : ℝ)
    (hy : Y ≤ if p.Prime then (1:ℝ) else 0) :
    Y * (∏ i ∈ s, upper (k i) (v i)) ≤
      (if p.Prime ∧ (∀ i ∈ s, v i = 0) then (1:ℝ) else 0) +
      (if p.Prime then bill s k v else 0) := by
  have hn := prod_nonneg (s:=s)
    (f:=fun i => upper (k i) (v i)) (fun _ _ => upper_nonneg _ _)
  have he := mul_le_mul_of_nonneg_right hy hn
  by_cases hp : p.Prime
  · have hc := product_cost s k v
    rw [product_clear] at hc
    simp only [hp, true_and, ite_true, one_mul] at he ⊢
    linarith only [hc,he]
  · simp only [hp, false_and, ite_false, zero_mul, add_zero] at he ⊢
    exact he

noncomputable def filteredPrimes (A : Finset ℕ) (s : Finset ι) (v : ℕ → ι → ℕ) :=
  A.filter fun p => p.Prime ∧ ∀ i ∈ s, v p i = 0

noncomputable def mainSum (A : Finset ℕ) (s : Finset ι) (k : ι → ℕ)
    (v : ℕ → ι → ℕ) (Y : ℕ → ℝ) :=
  ∑ p ∈ A, Y p * ∏ i ∈ s, upper (k i) (v p i)

noncomputable def classCost (A : Finset ℕ) (s : Finset ι) (k : ι → ℕ)
    (v : ℕ → ι → ℕ) (J : Finset ι) :=
  ∑ p ∈ A.filter Nat.Prime, price s k (v p) J

theorem signed_sum (A : Finset ℕ) (s : Finset ι) (k : ι → ℕ)
    (v : ℕ → ι → ℕ) (Y : ℕ → ℝ)
    (hy : ∀ p ∈ A, Y p ≤ if p.Prime then (1:ℝ) else 0) :
    mainSum A s k v Y ≤ (filteredPrimes A s v).card +
      ∑ J ∈ s.powerset.erase ∅, classCost A s k v J := by
  have he := sum_le_sum (s:=A) fun p hp => signed_point s k (v p) p (Y p) (hy p hp)
  rw [sum_add_distrib, ← sum_filter, ← sum_filter, sum_const, nsmul_eq_mul, mul_one] at he
  unfold bill at he
  rw [sum_comm] at he
  exact he

theorem transfer (A : Finset ℕ) (s : Finset ι) (k : ι → ℕ)
    (v : ℕ → ι → ℕ) (Y : ℕ → ℝ) (M E : ℝ) (charges : Finset ι → ℝ)
    (hy : ∀ p ∈ A, Y p ≤ if p.Prime then (1:ℝ) else 0)
    (lower : M ≤ mainSum A s k v Y)
    (cost : ∀ J ∈ s.powerset.erase ∅, classCost A s k v J ≤ charges J)
    (budget : (∑ J ∈ s.powerset.erase ∅, charges J) ≤ E) :
    M-E ≤ (filteredPrimes A s v).card := by
  have he := signed_sum A s k v Y hy
  have hc := (sum_le_sum cost).trans budget
  linarith only [he,hc,lower]

#print axioms signed_point
#print axioms signed_sum
#print axioms transfer
end Erdos688.Sieve
