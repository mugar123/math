import FixedLog
import FixedFactorial
import PrimeMass

/-!
# Erdős 688 · Control de los factores primos hasta un extremo real

El factor del logaritmo es el tamaño de T. Se usan el factorial de ese
tamaño, la fórmula de Legendre y la primera estimación de Mertens.
-/

namespace Erdos688.Fixed
open Finset Bands PrimeMass

theorem divisor_dvd_factorial {M : ℕ} {T : Finset ℕ} (ht : T ⊆ Icc 1 M) :
    divisor T ∣ M.factorial := by
  have hc : T.card ≤ M := (card_le_card ht).trans (by rw [Nat.card_Icc]; omega)
  exact (divisor_dvd_card_factorial T).trans (Nat.factorial_dvd_factorial hc)

theorem head_upper (T : Finset ℕ) {X : ℝ} (hx : 1 ≤ X) :
    (∑ p ∈ (⌊X⌋₊).primesLE, ((divisor T).factorization p : ℝ) * Real.log p) ≤
      T.card * (Real.log X + Real.log 4 + 2) := by
  have hn := Nat.floor_pos.mpr hx
  have h0 := (mertens_bounds hx).2
  rw [← Nat.primesLE_eq_filter_Icc_one] at h0
  have hf := (Nat.factorization_le_iff_dvd (divisor_ne_zero T) T.card.factorial_ne_zero).mpr
    (divisor_dvd_card_factorial T)
  calc
    _ ≤ (T.card : ℝ) * ((∑ p ∈ (⌊X⌋₊).primesLE, Real.log p / (p : ℝ)) +
        ∑ p ∈ (⌊X⌋₊).primesLE, Real.log p / ((p : ℝ) * (p - 1 : ℝ))) := by
      rw [← sum_add_distrib, mul_sum]
      refine sum_le_sum fun p hp => ?_
      have hprime := Nat.prime_of_mem_primesLE hp
      have h1 : (1:ℝ) < p := by exact_mod_cast hprime.one_lt
      have h2 := zero_lt_one.trans h1
      have h3 := sub_pos.mpr h1
      have hv := (Nat.cast_le (α := ℝ) |>.mpr (hf p)).trans (valuation_bounds T.card hprime).2
      refine (mul_le_mul_of_nonneg_right hv (Real.log_natCast_nonneg p)).trans_eq ?_
      field_simp
      ring
    _ ≤ _ := mul_le_mul_of_nonneg_left
      (add_le_add (by linarith only [h0]) (power_remainder_le hn)) (Nat.cast_nonneg _)

theorem log_divisor (T : Finset ℕ) :
    Real.log (divisor T) =
      ∑ p ∈ (divisor T).primeFactors, ((divisor T).factorization p : ℝ) * Real.log p := by
  have h := Nat.prod_primeFactors_pow_factorization (divisor_ne_zero T)
  conv_lhs => rw [h, Nat.cast_prod]
  rw [Real.log_prod]
  · exact sum_congr rfl fun p _ => by rw [Nat.cast_pow, Real.log_pow]
  · intro p hp
    exact Nat.cast_ne_zero.mpr (pow_ne_zero _ (Nat.mem_primeFactors.mp hp).1.ne_zero)

/-- Descontar los factores pequeños da una estimación para la franja
    con extremo superior M, con error explícito de orden M. -/
theorem total_card_upper {a : ℝ} (ha : 0 ≤ a) {M : ℕ} (hm : 1 ≤ M)
    {T : Finset ℕ} (ht : T ⊆ Icc 1 M) :
    Real.log (divisor T) ≤ T.card * (a * Real.log M + Real.log 4 + 2)
      + Real.log (part a 1 M T) := by
  have hm' : (1:ℝ) ≤ M := by exact_mod_cast hm
  let X := (M : ℝ) ^ a
  have hx : 1 ≤ X := Real.one_le_rpow hm' ha
  have hd : Disjoint (⌊X⌋₊).primesLE (band M a 1) := by
    refine disjoint_left.mpr fun p hp hq => ?_
    have hl := (Nat.le_floor_iff (zero_le_one.trans hx)).mp (Nat.mem_primesLE.mp hp).1
    exact ((mem_band ..).mp hq).1.1.not_ge hl
  have hs : (divisor T).primeFactors ⊆ (⌊X⌋₊).primesLE ∪ band M a 1 := by
    intro p hp
    obtain ⟨hprime,hdiv,_⟩ := Nat.mem_primeFactors.mp hp
    have hu := hprime.dvd_factorial.mp (hdiv.trans (divisor_dvd_factorial ht))
    rcases le_or_gt (p : ℝ) X with h|h
    · exact mem_union_left _ (Nat.mem_primesLE.mpr
        ⟨(Nat.le_floor_iff (zero_le_one.trans hx)).mpr h,hprime⟩)
    · apply mem_union_right
      exact (mem_band ..).mpr ⟨⟨h,by rw [Real.rpow_one]; exact_mod_cast hu⟩,hprime⟩
  rw [log_divisor, log_part]
  refine (sum_le_sum_of_subset_of_nonneg hs (fun p _ _ =>
    mul_nonneg (Nat.cast_nonneg _) (Real.log_natCast_nonneg p))).trans ?_
  rw [sum_union hd]
  refine add_le_add ?_ le_rfl
  have hhead := head_upper T hx
  rwa [show Real.log X = a * Real.log M from
    Real.log_rpow (zero_lt_one.trans_le hm') a] at hhead

theorem total_upper {a : ℝ} (ha : 0 ≤ a) {M : ℕ} (hm : 1 ≤ M)
    {T : Finset ℕ} (ht : T ⊆ Icc 1 M) :
    Real.log (divisor T) ≤ M * (a * Real.log M + Real.log 4 + 2)
      + Real.log (part a 1 M T) := by
  have hc : T.card ≤ M := (card_le_card ht).trans (by rw [Nat.card_Icc]; omega)
  have hl := Real.log_natCast_nonneg M
  have h4 : 0 ≤ Real.log 4 := Real.log_nonneg (by norm_num)
  exact (total_card_upper ha hm ht).trans
    (add_le_add_left (mul_le_mul_of_nonneg_right (Nat.cast_le.mpr hc) (by positivity)) _)

#print axioms total_card_upper
#print axioms divisor_dvd_factorial
#print axioms head_upper
#print axioms log_divisor
#print axioms total_upper
end Erdos688.Fixed
