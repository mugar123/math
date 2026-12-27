import Mathlib.Algebra.Order.Floor.Semifield
import Mathlib.Data.Nat.Cast.Order.Field
import Mathlib.Data.Nat.Choose.Factorization
import Mathlib.Data.Nat.Prime.Factorial
import Mathlib.NumberTheory.Chebyshev
import Mathlib.Tactic.FieldSimp

/-!
# Erdős 688 · El factorial y las potencias de orden superior

El mismo incremento del logaritmo permite minorar el factorial y sumar
por diferencias la contribución de las potencias de exponente al menos dos.
-/

namespace Erdos688.PrimeMass
open Finset

private theorem log_increment {x : ℝ} (hx : 0 < x) :
    x * (Real.log (x + 1) - Real.log x) ≤ 1 := by
  rw [← Real.log_div (by positivity : x + 1 ≠ 0) hx.ne']
  calc
    _ ≤ x * ((x + 1) / x - 1) :=
      mul_le_mul_of_nonneg_left (Real.log_le_sub_one_of_pos (by positivity)) hx.le
    _ = 1 := by rw [mul_sub, mul_div_cancel₀ _ hx.ne', mul_one, add_sub_cancel_left]

/-- Usar log (n+1) en el extremo inferior absorberá el paso al suelo de un real. -/
theorem log_factorial_bounds (n : ℕ) :
    (n : ℝ) * (Real.log ((n : ℝ) + 1) - 1) ≤ Real.log n.factorial ∧
    Real.log n.factorial ≤ (n : ℝ) * Real.log n := by
  constructor
  · induction n with
    | zero => simp
    | succ n ih =>
        rw [Nat.factorial_succ, Nat.cast_mul, Nat.cast_succ,
          Real.log_mul (by positivity) (Nat.cast_ne_zero.mpr n.factorial_ne_zero)]
        linarith only [ih, log_increment (by positivity : 0 < (n : ℝ) + 1)]
  · have h := Real.log_le_log (Nat.cast_pos.mpr n.factorial_pos : (0 : ℝ) < n.factorial)
      (Nat.cast_le.mpr n.factorial_le_pow)
    rwa [Nat.cast_pow, Real.log_pow] at h

/-- El soporte de la factorización de n! es exactamente el conjunto de primos hasta n. -/
theorem log_factorial_eq (n : ℕ) :
    Real.log n.factorial =
      ∑ p ∈ n.primesLE, (n.factorial.factorization p : ℝ) * Real.log p := by
  have hs : n.factorial.primeFactors = n.primesLE := by
    ext p
    rw [Nat.mem_primeFactors_of_ne_zero n.factorial_ne_zero, Nat.mem_primesLE]
    exact ⟨fun ⟨hp, hd⟩ => ⟨hp.dvd_factorial.mp hd, hp⟩,
      fun ⟨hle, hp⟩ => ⟨hp, hp.dvd_factorial.mpr hle⟩⟩
  have he := Nat.prod_primeFactors_pow_factorization n.factorial_ne_zero
  rw [hs] at he
  conv_lhs => rw [he, Nat.cast_prod]
  rw [Real.log_prod]
  · exact sum_congr rfl fun p _ => by rw [Nat.cast_pow, Real.log_pow]
  · intro p hp
    exact Nat.cast_ne_zero.mpr (pow_ne_zero _ (Nat.prime_of_mem_primesLE hp).ne_zero)

/-- La primera potencia da el suelo. La suma geométrica incluye las demás potencias. -/
theorem valuation_bounds (n : ℕ) {p : ℕ} (hp : p.Prime) :
    (n : ℝ) / p ≤ (n.factorial.factorization p : ℝ) + 1 ∧
    (n.factorial.factorization p : ℝ) ≤ (n : ℝ) / (p - 1 : ℝ) := by
  constructor
  · have h : n / p ≤ n.factorial.factorization p := by
      rw [Nat.factorization_factorial hp (show Nat.log p n < Nat.log p n + 2 by omega)]
      simpa only [pow_one] using single_le_sum (f := fun i => n / p ^ i)
        (fun _ _ => Nat.zero_le _) (show 1 ∈ Ico 1 (Nat.log p n + 2) by simp)
    have h' := Nat.lt_floor_add_one ((n : ℝ) / p)
    rw [Nat.floor_div_eq_div] at h'
    exact h'.le.trans (add_le_add_left (Nat.cast_le.mpr h) _)
  · have h := Nat.cast_le (α := ℝ) |>.mpr (Nat.factorization_factorial_le_div_pred hp n)
    exact h.trans (Nat.cast_div_le.trans (by rw [Nat.cast_sub hp.one_le, Nat.cast_one]))

private theorem power_step {x : ℝ} (hx : 1 ≤ x) :
    Real.log (x + 1) / ((x + 1) * x) + (Real.log (x + 1) + 2) / (x + 1) ≤
      (Real.log x + 2) / x := by
  have hx0 := zero_lt_one.trans_le hx
  have h := log_increment hx0
  have hl := (le_mul_of_one_le_left
    (sub_nonneg.mpr (Real.log_le_log hx0 (by linarith : x ≤ x + 1))) hx).trans h
  field_simp
  linarith only [h, hl]

/-- Tras ampliar la suma a todos los enteros desde dos, la cola telescópica cuesta dos. -/
theorem power_remainder_le {n : ℕ} (hn : 1 ≤ n) :
    ∑ p ∈ n.primesLE, Real.log p / ((p : ℝ) * (p - 1 : ℝ)) ≤ 2 := by
  have h : (∑ k ∈ Ioc 1 n, Real.log k / ((k : ℝ) * (k - 1 : ℝ))) +
      (Real.log n + 2) / n ≤ 2 := by
    induction n, hn using Nat.le_induction with
    | base => simp
    | succ n hn ih =>
        rw [sum_Ioc_succ_top hn, Nat.cast_add, Nat.cast_one, add_sub_cancel_right, add_assoc]
        exact (add_le_add_right (power_step (by exact_mod_cast hn : 1 ≤ (n : ℝ))) _).trans ih
  rw [Nat.primesLE_eq_filter_Ioc_one]
  refine (sum_le_sum_of_subset_of_nonneg (filter_subset _ _) ?_).trans
    ((le_add_of_nonneg_right ?_).trans h)
  · intro k hk _
    have hk' : (1 : ℝ) ≤ k := by exact_mod_cast (mem_Ioc.mp hk).1.le
    exact div_nonneg (Real.log_natCast_nonneg k)
      (mul_nonneg (Nat.cast_nonneg _) (sub_nonneg.mpr hk'))
  · positivity

#print axioms log_factorial_bounds
#print axioms log_factorial_eq
#print axioms valuation_bounds
#print axioms power_remainder_le

end Erdos688.PrimeMass
