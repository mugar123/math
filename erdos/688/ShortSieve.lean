import ShortSieveInterval

/-!
# Criba finita de primos en (A, A + H]

En cada primo mayor que D, la suma de los pesos de sus divisores hasta D
se reduce al primer peso. Los demás enteros aportan cuadrados no negativos.
-/

namespace Erdos688.ShortSieve

open Finset

theorem prime_sum (D : ℕ) (b : ℕ → ℝ) (hD : 1 ≤ D) {p : ℕ} (hp : p.Prime) (hdp : D < p) :
    (∑ k ∈ Icc 1 D with k ∣ p, b k) = b 1 := by
  refine sum_eq_single_of_mem 1 (mem_filter.mpr ⟨mem_Icc.mpr ⟨le_rfl, hD⟩, one_dvd _⟩) ?_
  intro k hk hk1
  obtain ⟨hkD, hkp⟩ := mem_filter.mp hk
  have hlt : k < p := (mem_Icc.mp hkD).2.trans_lt hdp
  exact (hk1 ((hp.eq_one_or_self_of_dvd k hkp).resolve_right hlt.ne)).elim

theorem primes_le_square (A H D : ℕ) (hD : 1 ≤ D) (hA : D ≤ A) (b : ℕ → ℝ) :
    (((Ioc A (A + H)).filter Nat.Prime).card : ℝ) * (b 1)^2 ≤
      ∑ x ∈ Ioc A (A + H), (∑ k ∈ Icc 1 D with k ∣ x, b k)^2 := by
  calc
    _ = ∑ p ∈ Ioc A (A + H) with Nat.Prime p, (b 1)^2 := by
      rw [sum_const, nsmul_eq_mul]
    _ = ∑ p ∈ Ioc A (A + H) with Nat.Prime p, (∑ k ∈ Icc 1 D with k ∣ p, b k)^2 := by
      apply sum_congr rfl
      intro p hp
      obtain ⟨hI, hprime⟩ := mem_filter.mp hp
      rw [prime_sum D b hD hprime (hA.trans_lt (mem_Ioc.mp hI).1)]
    _ ≤ _ := sum_le_sum_of_subset_of_nonneg (filter_subset _ _) fun _ _ _ => sq_nonneg _

theorem weight_cost (D : ℕ) : (∑ k ∈ Icc 1 D, |weight D k|)^2 ≤ (D : ℝ)^4 := by
  have h : (∑ k ∈ Icc 1 D, |weight D k|) ≤ (D : ℝ)^2 := by
    calc
      _ ≤ ∑ _k ∈ Icc 1 D, (D : ℝ) := sum_le_sum fun k _ => weight_abs D k
      _ = _ := by rw [sum_const, nsmul_eq_mul, Nat.card_Icc, Nat.add_sub_cancel, sq]
  rw [show (4 : ℕ) = 2 * 2 by decide, pow_mul]
  exact pow_le_pow_left₀ (sum_nonneg fun _ _ => abs_nonneg _) h 2

/-- La criba vale para toda longitud natural, sin restricción de tamaño sobre H. -/
theorem prime_bound (A H D : ℕ) (hD : 1 ≤ D) (hA : D ≤ A) :
    (((Ioc A (A + H)).filter Nat.Prime).card : ℝ) * mass D ^ 2 ≤
      (H : ℝ) * mass D + (D : ℝ)^4 := by
  have h := (primes_le_square A H D hD hA (weight D)).trans (interval_square A H D (weight D))
  rw [weight_one] at h
  exact h.trans (add_le_add (mul_le_mul_of_nonneg_left (principal_le D) (Nat.cast_nonneg _))
    (weight_cost D))

#print axioms prime_sum
#print axioms primes_le_square
#print axioms weight_cost
#print axioms prime_bound

end Erdos688.ShortSieve
