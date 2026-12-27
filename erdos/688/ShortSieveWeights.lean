import Mathlib.NumberTheory.ArithmeticFunction.Moebius
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Field.Basic

/-!
# Pesos truncados e inversión sobre los múltiplos

Al sumar los coeficientes divididos por su índice sobre los múltiplos de
un índice fijo se recupera la coordenada prescrita. La única cancelación
necesaria es la suma de Möbius sobre los divisores de un cociente entero.
-/

namespace Erdos688.ShortSieve

open Finset
open scoped ArithmeticFunction.Moebius

/-- Masa armónica de los enteros libres de cuadrados hasta D. -/
noncomputable def mass (D : ℕ) : ℝ :=
  ∑ d ∈ Icc 1 D, (μ d : ℝ)^2 / (d : ℝ)

/-- Coeficientes que recuperan v al sumar sobre los múltiplos en [1,D]. -/
noncomputable def coefficient (D : ℕ) (v : ℕ → ℝ) (k : ℕ) : ℝ :=
  k * ∑ d ∈ Icc 1 D with k ∣ d, (μ (d / k) : ℝ) * v d

/-- Elección de las coordenadas v(d) = μ(d)/d para la criba. -/
noncomputable def weight (D : ℕ) : ℕ → ℝ :=
  coefficient D (fun d => (μ d : ℝ) / d)

theorem moebius_sum (n : ℕ) :
    (∑ d ∈ n.divisors, (μ d : ℝ)) = if n = 1 then 1 else 0 := by
  rw [← Int.cast_sum, ← ArithmeticFunction.coe_mul_zeta_apply,
    ArithmeticFunction.moebius_mul_coe_zeta, ArithmeticFunction.one_apply]
  split <;> simp

/-- Cuando d = r t, los índices intermedios son los r j con j divisor de t. -/
theorem moebius_between {D r d : ℕ} (hr : 0 < r) (hd : d ∈ Icc 1 D) :
    (∑ k ∈ Icc 1 D with r ∣ k ∧ k ∣ d, (μ (d / k) : ℝ)) =
      if d = r then 1 else 0 := by
  obtain ⟨hd0, hdD⟩ := mem_Icc.mp hd
  by_cases h : r ∣ d
  · obtain ⟨t, rfl⟩ := h
    have ht : t ≠ 0 := by
      rintro rfl
      simp at hd0
    have he : r * t = r ↔ t = 1 :=
      ⟨fun h => Nat.mul_left_cancel hr (h.trans (mul_one r).symm), fun h => h ▸ mul_one r⟩
    simp only [he]
    rw [← moebius_sum, ← Nat.sum_div_divisors]
    symm
    refine sum_bij (fun j _ => r * j) ?_ ?_ ?_ ?_
    · intro j hj
      have hjd := Nat.mul_dvd_mul_left r (Nat.dvd_of_mem_divisors hj)
      exact mem_filter.mpr ⟨mem_Icc.mpr ⟨Nat.mul_pos hr (Nat.pos_of_mem_divisors hj),
        (Nat.le_of_dvd hd0 hjd).trans hdD⟩, dvd_mul_right _ _, hjd⟩
    · exact fun _ _ _ _ h => Nat.mul_left_cancel hr h
    · intro k hk
      obtain ⟨_, ⟨j, rfl⟩, hj⟩ := mem_filter.mp hk
      exact ⟨j, Nat.mem_divisors.mpr ⟨Nat.dvd_of_mul_dvd_mul_left hr hj, ht⟩, rfl⟩
    · intro j _
      rw [Nat.mul_div_mul_left _ _ hr]
  · rw [ite_eq_right (show d ≠ r from fun e => h (e ▸ dvd_rfl))]
    apply sum_eq_zero
    intro k hk
    obtain ⟨_, h₁, h₂⟩ := mem_filter.mp hk
    exact (h (h₁.trans h₂)).elim

theorem inversion (D : ℕ) (v : ℕ → ℝ) {r : ℕ} (hr : r ∈ Icc 1 D) :
    (∑ k ∈ Icc 1 D with r ∣ k, coefficient D v k / k) = v r := by
  calc
    _ = ∑ k ∈ Icc 1 D with r ∣ k, ∑ d ∈ Icc 1 D with k ∣ d,
        (μ (d / k) : ℝ) * v d := by
      apply sum_congr rfl
      intro k hk
      have hk0 : 0 < k := (mem_Icc.mp (mem_filter.mp hk).1).1
      exact mul_div_cancel_left₀ _ (Nat.cast_ne_zero.mpr hk0.ne')
    _ = ∑ d ∈ Icc 1 D, ∑ k ∈ Icc 1 D with r ∣ k ∧ k ∣ d,
        (μ (d / k) : ℝ) * v d := by
      apply sum_comm'
      intro k d
      simp only [mem_filter]
      tauto
    _ = ∑ d ∈ Icc 1 D, if d = r then v d else 0 := by
      apply sum_congr rfl
      intro d hd
      rw [← sum_mul, moebius_between (mem_Icc.mp hr).1 hd, ite_mul, one_mul, zero_mul]
    _ = _ := by rw [sum_ite_eq', ite_eq_left hr]

theorem weight_one (D : ℕ) : weight D 1 = mass D := by
  simp only [weight, coefficient, mass, Nat.cast_one, one_mul, one_dvd, filter_true,
    Nat.div_one, ← mul_div_assoc, sq]

theorem weight_abs (D k : ℕ) : |weight D k| ≤ D := by
  have hm (n : ℕ) : |(μ n : ℝ)| ≤ 1 := by
    exact_mod_cast ArithmeticFunction.abs_moebius_le_one (n := n)
  unfold weight coefficient
  rw [mul_sum]
  refine (abs_sum_le_sum_abs _ _).trans ?_
  calc
    _ ≤ ∑ d ∈ Icc 1 D with k ∣ d, (1 : ℝ) := by
      apply sum_le_sum
      intro d hd
      obtain ⟨hd', hkd⟩ := mem_filter.mp hd
      have hd0 : 0 < d := (mem_Icc.mp hd').1
      rw [← mul_div_assoc, ← mul_div_assoc, abs_div, abs_mul, abs_mul,
        abs_of_nonneg (Nat.cast_nonneg (α := ℝ) k), abs_of_nonneg (Nat.cast_nonneg (α := ℝ) d),
        div_le_iff₀ (Nat.cast_pos.mpr hd0), one_mul]
      calc
        _ ≤ (k : ℝ) * (1 * 1) := by
          exact mul_le_mul_of_nonneg_left
            (mul_le_mul (hm _) (hm _) (abs_nonneg _) zero_le_one) (Nat.cast_nonneg _)
        _ ≤ _ := by simpa using (Nat.cast_le (α := ℝ)).mpr (Nat.le_of_dvd hd0 hkd)
    _ ≤ D := by
      rw [sum_const, nsmul_eq_mul, mul_one, Nat.cast_le]
      exact (card_filter_le _ _).trans (by simp [Nat.card_Icc])

#print axioms moebius_sum
#print axioms moebius_between
#print axioms inversion
#print axioms weight_one
#print axioms weight_abs

end Erdos688.ShortSieve
