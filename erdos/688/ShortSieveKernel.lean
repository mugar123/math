import ShortSieveWeights
import Mathlib.Data.Nat.Totient

/-!
# Forma cuadrática del mínimo común múltiplo

La misma expansión sirve para las dos relaciones de divisibilidad. En la
forma principal se suman los divisores comunes con pesos φ. En el intervalo
se contarán los múltiplos comunes con pesos unitarios.
-/

namespace Erdos688.ShortSieve

open Finset
open scoped ArithmeticFunction.Moebius

/-- El desarrollo conserva los pares ordenados y toda la diagonal. -/
theorem expand_square (S T : Finset ℕ) (u b : ℕ → ℝ)
    (P : ℕ → ℕ → Prop) [∀ i, DecidablePred (P i)] :
    (∑ i ∈ S, u i * (∑ k ∈ T with P i k, b k)^2) =
      ∑ k ∈ T, ∑ l ∈ T, (∑ i ∈ S with P i k ∧ P i l, u i) * (b k * b l) := by
  calc
    _ = ∑ i ∈ S, ∑ k ∈ T, ∑ l ∈ T,
        if P i k ∧ P i l then u i * (b k * b l) else 0 := by
      apply sum_congr rfl
      intro i _
      rw [sum_filter, sq, sum_mul_sum]
      simp only [mul_sum]
      apply sum_congr rfl
      intro k _
      apply sum_congr rfl
      intro l _
      by_cases hk : P i k <;> by_cases hl : P i l <;> simp [hk, hl]
    _ = _ := by
      rw [sum_comm]
      apply sum_congr rfl
      intro k _
      rw [sum_comm]
      apply sum_congr rfl
      intro l _
      rw [sum_mul, sum_filter]

theorem common_divisors {D k : ℕ} (hk : k ∈ Icc 1 D) (l : ℕ) :
    (∑ r ∈ Icc 1 D with r ∣ k ∧ r ∣ l, (r.totient : ℝ)) = k.gcd l := by
  obtain ⟨hk0, hkD⟩ := mem_Icc.mp hk
  have he : {r ∈ Icc 1 D | r ∣ k ∧ r ∣ l} = (k.gcd l).divisors := by
    ext r
    rw [mem_filter, Nat.mem_divisors, Nat.dvd_gcd_iff]
    refine ⟨fun h => ⟨h.2, (Nat.gcd_pos_of_pos_left l hk0).ne'⟩, fun h => ⟨?_, h.1⟩⟩
    exact mem_Icc.mpr ⟨Nat.pos_of_dvd_of_pos h.1.1 hk0, (Nat.le_of_dvd hk0 h.1.1).trans hkD⟩
  rw [he, ← Nat.cast_sum, Nat.sum_totient]

/-- Diagonalización exacta para coeficientes reales de cualquier signo. -/
theorem lcm_form (D : ℕ) (b : ℕ → ℝ) :
    (∑ k ∈ Icc 1 D, ∑ l ∈ Icc 1 D, b k * b l / (k.lcm l : ℝ)) =
      ∑ r ∈ Icc 1 D, (r.totient : ℝ) * (∑ k ∈ Icc 1 D with r ∣ k, b k / k)^2 := by
  rw [expand_square (Icc 1 D) (Icc 1 D) (fun r => (r.totient : ℝ))
    (fun k => b k / k) (fun r k => r ∣ k)]
  apply sum_congr rfl
  intro k hk
  apply sum_congr rfl
  intro l _
  have hid : (k.gcd l : ℝ) * (k.lcm l : ℝ) = (k : ℝ) * l := by
    exact_mod_cast Nat.gcd_mul_lcm k l
  have hg : (k.gcd l : ℝ) ≠ 0 :=
    Nat.cast_ne_zero.mpr (Nat.gcd_pos_of_pos_left l (mem_Icc.mp hk).1).ne'
  rw [common_divisors hk, div_mul_div_comm, ← hid, ← mul_div_assoc, mul_div_mul_left _ _ hg]

theorem principal_le (D : ℕ) :
    (∑ k ∈ Icc 1 D, ∑ l ∈ Icc 1 D, weight D k * weight D l / (k.lcm l : ℝ)) ≤
      mass D := by
  rw [lcm_form, mass]
  apply sum_le_sum
  intro r hr
  unfold weight
  rw [inversion D _ hr]
  calc
    _ ≤ (r : ℝ) * ((μ r : ℝ) / r)^2 :=
      mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (Nat.totient_le r)) (sq_nonneg _)
    _ = _ := by
      have hr0 : (r : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt (mem_Icc.mp hr).1)
      rw [div_pow, sq (r : ℝ), ← mul_div_assoc, mul_div_mul_left _ _ hr0]

#print axioms expand_square
#print axioms common_divisors
#print axioms lcm_form
#print axioms principal_le

end Erdos688.ShortSieve
