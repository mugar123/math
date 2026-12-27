import PrimeMass
import AbelPrime
import JumpPriceFinite

/-!
# Erdős 688 · Masa de una franja móvil y coste de sus techos

El error de Abel depende de la anchura del intervalo de los restos de
Mertens. Los dos exponentes pueden variar con n, incluso hasta coincidir.
-/

namespace Erdos688.CutEstimate
open Bands Fractional Finset

/-- B-244 y B-245, conservando el intervalo asimétrico de los restos. -/
theorem band_error {n : ℕ} (hn : 1 < n) {u v : ℝ} (hu : 0 < u) (huv : u ≤ v) :
    |Sync.weight (band n u v) - Real.log (v / u)| ≤
      (3 + Real.log 4) / (u * Real.log n) := by
  have hn' : 1 < (n : ℝ) := by exact_mod_cast hn
  have hn0 := zero_lt_one.trans hn'
  have hx := Real.one_lt_rpow hn' hu
  have hxy := Real.rpow_le_rpow_of_exponent_le hn'.le huv
  have h := AbelPrime.abs_sum_inv_sub_log_log_le_of_bounds hx hxy
    (a := -3) (b := Real.log 4) fun t ht => PrimeMass.mertens_bounds (hx.le.trans ht.1)
  have hv := hu.trans_le huv
  have hl := (Real.log_pos hn').ne'
  rw [Real.log_rpow hn0, Real.log_rpow hn0, Real.log_mul hv.ne' hl,
    Real.log_mul hu.ne' hl, add_sub_add_right_eq_sub, ← Real.log_div hv.ne' hu.ne',
    sub_neg_eq_add, add_comm (Real.log 4)] at h
  exact h

/-- En la cola completa es útil multiplicar el error por el logaritmo inferior. -/
theorem tail_error {n : ℕ} (hn : 1 < n) {a : ℝ} (ha : 0 < a) (ha1 : a ≤ 1) :
    |(Sync.weight (band n a 1) + Real.log a) * (a * Real.log n)| ≤
      3 + Real.log 4 := by
  have hl := Real.log_pos (show 1 < (n : ℝ) by exact_mod_cast hn)
  have h := band_error hn ha ha1
  rw [one_div, Real.log_inv, sub_neg_eq_add, le_div_iff₀ (mul_pos ha hl)] at h
  rwa [abs_mul, abs_of_pos (mul_pos ha hl)]

/-- La suma de los techos paga a lo sumo una unidad adicional por primo. -/
theorem mass_needed {n : ℕ} (hn : 1 < n) {a : ℝ} (hc : Covers n a) :
    1 ≤ Sync.weight (band n a 1) + (↑(band n a 1).card : ℝ) / n := by
  have hn0 : (0 : ℝ) < n := Nat.cast_pos.mpr (zero_lt_one.trans hn)
  have he := Nat.cast_le (α := ℝ) |>.mpr (Gap.nominal_price hc)
  rw [← List.sum_toFinset _ (nodup_toList _), toList_toFinset, Nat.cast_sum] at he
  apply (mul_le_mul_iff_right₀ hn0).mp
  rw [mul_one, mul_add, mul_div_cancel₀ _ hn0.ne']
  refine he.trans ?_
  calc
    _ ≤ ∑ p ∈ band n a 1, ((n : ℝ) * (p : ℝ)⁻¹ + 1) := by
      refine sum_le_sum fun p hp => ?_
      rw [← div_eq_mul_inv]
      exact JumpPrice.length_le n (modules_pos n a p hp)
    _ = _ := by rw [sum_add_distrib, ← mul_sum, sum_const, nsmul_eq_mul, mul_one]; rfl

/-- La cota de Chebyshev controla el redondeo sin umbral asintótico. -/
theorem count_cost {n : ℕ} (hn : 1 < n) (a : ℝ) :
    ((↑(band n a 1).card : ℝ) / n) * (a * Real.log n) ≤ Real.log 4 := by
  have hn0 : (0 : ℝ) < n := Nat.cast_pos.mpr (zero_lt_one.trans hn)
  have hs : band n a 1 ⊆ n.primesLE := fun p hp => by
    obtain ⟨⟨_, hpn⟩, hpr⟩ := (mem_primes n p a).mp hp
    exact Nat.mem_primesLE.mpr ⟨hpn, hpr⟩
  rw [div_mul_eq_mul_div, div_le_iff₀ hn0, ← nsmul_eq_mul, ← sum_const]
  calc
    _ ≤ ∑ p ∈ band n a 1, Real.log p := by
      refine sum_le_sum fun p hp => ?_
      rw [← Real.log_rpow hn0]
      exact Real.log_le_log (Real.rpow_pos_of_pos hn0 _) ((mem_primes n p a).mp hp).1.1.le
    _ ≤ ∑ p ∈ n.primesLE, Real.log p :=
      sum_le_sum_of_subset_of_nonneg hs fun p _ _ => Real.log_natCast_nonneg p
    _ ≤ _ := by
      rw [← Chebyshev.theta_eq_sum_primesLE_log]
      exact Chebyshev.theta_le_log4_mul_x hn0.le

#print axioms band_error
#print axioms tail_error
#print axioms mass_needed
#print axioms count_cost

end Erdos688.CutEstimate
