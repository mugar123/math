import ShortSieveKernel
import Mathlib.Data.Nat.Cast.Order.Field
import Mathlib.Tactic.Linarith

/-!
# Error de recuento en un intervalo semiabierto

La diferencia de cocientes enteros maneja los dos extremos. La cota del
error es bilateral antes de multiplicar por los coeficientes del cuadrado.
-/

namespace Erdos688.ShortSieve

open Finset

theorem multiples_card (A H : ℕ) {m : ℕ} (hm : 0 < m) :
    ((Ioc A (A + H)).filter fun x => m ∣ x).card = (A + H) / m - A / m := by
  rw [← Nat.card_Ioc]
  symm
  refine card_bij (fun q _ => q * m) ?_ ?_ ?_
  · intro q hq
    obtain ⟨hl, hu⟩ := mem_Ioc.mp hq
    exact mem_filter.mpr ⟨mem_Ioc.mpr ⟨(Nat.div_lt_iff_lt_mul hm).mp hl,
      (Nat.le_div_iff_mul_le hm).mp hu⟩, dvd_mul_left _ _⟩
  · exact fun _ _ _ _ h => Nat.eq_of_mul_eq_mul_right hm h
  · intro x hx
    obtain ⟨hx', hmx⟩ := mem_filter.mp hx
    obtain ⟨hl, hu⟩ := mem_Ioc.mp hx'
    refine ⟨x / m, mem_Ioc.mpr ⟨?_, ?_⟩, Nat.div_mul_cancel hmx⟩
    · rw [Nat.div_lt_iff_lt_mul hm, Nat.div_mul_cancel hmx]
      exact hl
    · exact Nat.div_le_div_right hu

theorem discrepancy (A H : ℕ) {m : ℕ} (hm : 0 < m) :
    |(((Ioc A (A + H)).filter fun x => m ∣ x).card : ℝ) - (H : ℝ) / m| ≤ 1 := by
  have upper (x : ℕ) : (x : ℝ) / m < (↑(x / m) : ℝ) + 1 := by
    rw [div_lt_iff₀ (Nat.cast_pos.mpr hm)]
    exact_mod_cast (Nat.div_lt_iff_lt_mul hm).mp (Nat.lt_succ_self (x / m))
  have lower (x : ℕ) : (↑(x / m) : ℝ) ≤ (x : ℝ) / m := Nat.cast_div_le
  have hu := upper (A + H)
  have hl := lower (A + H)
  rw [Nat.cast_add, add_div] at hu hl
  rw [multiples_card A H hm, Nat.cast_sub (Nat.div_le_div_right (Nat.le_add_right A H)), abs_le]
  constructor <;> linarith only [hu, hl, upper A, lower A]

theorem signed_count (A H : ℕ) {m : ℕ} (hm : 0 < m) (t : ℝ) :
    (((Ioc A (A + H)).filter fun x => m ∣ x).card : ℝ) * t ≤
      H * (t / m) + |t| := by
  rw [← mul_div_assoc, ← div_mul_eq_mul_div, add_comm _ |t|,
    ← sub_le_iff_le_add, ← sub_mul]
  refine (le_abs_self _).trans ?_
  rw [abs_mul]
  exact (mul_le_mul_of_nonneg_right (discrepancy A H hm) (abs_nonneg _)).trans (one_mul _).le

/-- El término de error mantiene la suma de valores absolutos de los pesos. -/
theorem interval_square (A H D : ℕ) (b : ℕ → ℝ) :
    (∑ x ∈ Ioc A (A + H), (∑ k ∈ Icc 1 D with k ∣ x, b k)^2) ≤
      H * (∑ k ∈ Icc 1 D, ∑ l ∈ Icc 1 D, b k * b l / (k.lcm l : ℝ)) +
        (∑ k ∈ Icc 1 D, |b k|)^2 := by
  have he := expand_square (Ioc A (A + H)) (Icc 1 D) (fun _ => 1) b (fun x k => k ∣ x)
  simp only [one_mul, ← Nat.lcm_dvd_iff, sum_const, nsmul_eq_mul, mul_one] at he
  rw [he, sq, sum_mul_sum, mul_sum, ← sum_add_distrib]
  apply sum_le_sum
  intro k hk
  rw [mul_sum, ← sum_add_distrib]
  apply sum_le_sum
  intro l hl
  rw [← abs_mul]
  exact signed_count A H (Nat.lcm_pos (mem_Icc.mp hk).1 (mem_Icc.mp hl).1) _

#print axioms multiples_card
#print axioms discrepancy
#print axioms signed_count
#print axioms interval_square

end Erdos688.ShortSieve
