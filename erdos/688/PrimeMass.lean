import PrimeMassFactorial

/-!
# Erdős 688 · Primera estimación de Mertens

Con Legendre y la cota superior de Chebyshev para θ se obtiene un error
absoluto uniforme desde X = 1. No hace falta una estimación de π(X).
-/

namespace Erdos688.PrimeMass
open Filter Finset

/-- El redondeo de n/p se paga con la suma de log p sobre los primos hasta n. -/
theorem mertens_upper {n : ℕ} (hn : 1 ≤ n) :
    (∑ p ∈ n.primesLE, Real.log p / (p : ℝ)) ≤ Real.log n + Real.log 4 := by
  apply (mul_le_mul_iff_right₀ (Nat.cast_pos.mpr hn : (0 : ℝ) < n)).mp
  calc
    _ ≤ Real.log n.factorial + Chebyshev.theta n := by
      rw [mul_sum, log_factorial_eq, Chebyshev.theta_eq_sum_primesLE_log, ← sum_add_distrib]
      refine sum_le_sum fun p hp => ?_
      have h := mul_le_mul_of_nonneg_right
        (valuation_bounds n (Nat.prime_of_mem_primesLE hp)).1 (Real.log_natCast_nonneg p)
      simpa only [add_mul, one_mul, div_mul_eq_mul_div, mul_div_assoc] using h
    _ ≤ _ := by
      rw [mul_add, mul_comm (n : ℝ) (Real.log 4)]
      exact add_le_add (log_factorial_bounds n).2
        (Chebyshev.theta_le_log4_mul_x (Nat.cast_nonneg n))

/-- El exceso de la serie geométrica sobre el primer término es 1/(p(p−1)). -/
theorem mertens_lower {n : ℕ} (hn : 1 ≤ n) :
    Real.log ((n : ℝ) + 1) - 3 ≤ ∑ p ∈ n.primesLE, Real.log p / (p : ℝ) := by
  have h : Real.log n.factorial ≤ (n : ℝ) * ((∑ p ∈ n.primesLE, Real.log p / (p : ℝ)) + 2) := by
    calc
      _ ≤ (n : ℝ) * ((∑ p ∈ n.primesLE, Real.log p / (p : ℝ)) +
          ∑ p ∈ n.primesLE, Real.log p / ((p : ℝ) * (p - 1 : ℝ))) := by
        rw [log_factorial_eq, ← sum_add_distrib, mul_sum]
        refine sum_le_sum fun p hp => ?_
        have hprime := Nat.prime_of_mem_primesLE hp
        refine (mul_le_mul_of_nonneg_right (valuation_bounds n hprime).2
          (Real.log_natCast_nonneg p)).trans_eq ?_
        have hp1 : (1 : ℝ) < p := by exact_mod_cast hprime.one_lt
        have hp0 := zero_lt_one.trans hp1
        have hp' := sub_pos.mpr hp1
        field_simp
        ring
      _ ≤ _ := mul_le_mul_of_nonneg_left (add_le_add_right (power_remainder_le hn) _)
        (Nat.cast_nonneg n)
  have he := (mul_le_mul_iff_right₀ (Nat.cast_pos.mpr hn : (0 : ℝ) < n)).mp
    ((log_factorial_bounds n).1.trans h)
  linarith only [he]

/-- Cotas uniformes en el extremo real, incluido el caso de la suma vacía. -/
theorem mertens_bounds {X : ℝ} (hX : 1 ≤ X) :
    -3 ≤ (∑ p ∈ (Icc 1 ⌊X⌋₊).filter Nat.Prime, Real.log p / (p : ℝ)) - Real.log X ∧
    (∑ p ∈ (Icc 1 ⌊X⌋₊).filter Nat.Prime, Real.log p / (p : ℝ)) - Real.log X ≤ Real.log 4 := by
  have hn := Nat.floor_pos.mpr hX
  rw [← Nat.primesLE_eq_filter_Icc_one]
  constructor
  · have hl := Real.log_le_log (zero_lt_one.trans_le hX) (Nat.lt_floor_add_one X).le
    linarith only [hl, mertens_lower hn]
  · have hu := Real.log_le_log (Nat.cast_pos.mpr hn) (Nat.floor_le (zero_le_one.trans hX))
    linarith only [hu, mertens_upper hn]

/-- La constante absoluta 3 sirve para todo X ≥ 1. -/
theorem mertens_explicit {X : ℝ} (hX : 1 ≤ X) :
    |(∑ p ∈ (Icc 1 ⌊X⌋₊).filter Nat.Prime, Real.log p / (p : ℝ)) - Real.log X| ≤ 3 := by
  obtain ⟨hl, hu⟩ := mertens_bounds hX
  exact abs_le.mpr ⟨hl, hu.trans (by
    linarith only [Real.log_le_sub_one_of_pos (by norm_num : (0 : ℝ) < 4)])⟩

/-- Primera estimación de Mertens en la forma eventual con X real. -/
theorem mertens :
    ∃ C : ℝ, ∀ᶠ X : ℝ in atTop,
      |(∑ p ∈ (Icc 1 ⌊X⌋₊).filter Nat.Prime, Real.log p / (p : ℝ)) - Real.log X| ≤ C :=
  ⟨3, (eventually_ge_atTop (1 : ℝ)).mono fun _ hX => mertens_explicit hX⟩

#print axioms mertens_upper
#print axioms mertens_lower
#print axioms mertens_bounds
#print axioms mertens_explicit
#print axioms mertens

end Erdos688.PrimeMass
