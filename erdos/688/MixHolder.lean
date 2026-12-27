import OverlapKernel

/-!
# Producto de dos grados y tres momentos ponderados

Descomposición en tres aplicaciones de Cauchy. No se normalizan los
pesos. En particular, se permite que el segundo grado sea cero fuera
del soporte del primero.
-/

namespace Erdos688.Mix
open Finset

theorem product_cube {ι : Type*} (I : Finset ι) (w x z : ι → ℝ)
    (hw : ∀ i ∈ I, 0 ≤ w i) (hx : ∀ i ∈ I, 0 ≤ x i) (hz : ∀ i ∈ I, 0 ≤ z i) :
    (∑ i ∈ I, w i * (x i * z i))^3 ≤
      (∑ i ∈ I, w i * x i^3) * (∑ i ∈ I, w i * z i^2) * (∑ i ∈ I, w i * z i) := by
  let P := ∑ i ∈ I, w i * (x i * z i)
  let A := ∑ i ∈ I, w i * (x i^2 * Real.sqrt (z i))
  let C := ∑ i ∈ I, w i * (z i * Real.sqrt (z i))
  let X := ∑ i ∈ I, w i * x i^3
  let Y := ∑ i ∈ I, w i * z i^2
  let Z := ∑ i ∈ I, w i * z i
  have hp : ∀ i ∈ I, 0 ≤ w i * (x i * z i) :=
    fun i hi => mul_nonneg (hw i hi) (mul_nonneg (hx i hi) (hz i hi))
  have hX : ∀ i ∈ I, 0 ≤ w i * x i^3 :=
    fun i hi => mul_nonneg (hw i hi) (pow_nonneg (hx i hi) _)
  have hY : ∀ i ∈ I, 0 ≤ w i * z i^2 :=
    fun i hi => mul_nonneg (hw i hi) (sq_nonneg _)
  have hZ : ∀ i ∈ I, 0 ≤ w i * z i :=
    fun i hi => mul_nonneg (hw i hi) (hz i hi)
  have h₁ : P^2 ≤ A*C := by
    refine sum_sq_le_sum_mul_sum_of_sq_le_mul _
      (fun i hi => mul_nonneg (hw i hi) (mul_nonneg (sq_nonneg (x i)) (Real.sqrt_nonneg (z i))))
      (fun i hi => mul_nonneg (hw i hi) (mul_nonneg (hz i hi) (Real.sqrt_nonneg (z i)))) ?_
    intro i hi
    apply le_of_eq
    linear_combination -(w i^2 * x i^2 * z i) * Real.sq_sqrt (hz i hi)
  have h₂ : A^2 ≤ X*P := by
    refine sum_sq_le_sum_mul_sum_of_sq_le_mul _ hX hp ?_
    intro i hi
    apply le_of_eq
    linear_combination (w i^2 * x i^4) * Real.sq_sqrt (hz i hi)
  have h₃ : C^2 ≤ Y*Z := by
    refine sum_sq_le_sum_mul_sum_of_sq_le_mul _ hY hZ ?_
    intro i hi
    apply le_of_eq
    linear_combination (w i^2 * z i^2) * Real.sq_sqrt (hz i hi)
  have hP : 0 ≤ P := sum_nonneg hp
  have hxp : 0 ≤ X * P := mul_nonneg (sum_nonneg hX) hP
  change P^3 ≤ X*Y*Z
  rcases hP.eq_or_lt with he|he
  · rw [← he, zero_pow (by decide : 3 ≠ 0)]
    exact mul_nonneg (mul_nonneg (sum_nonneg hX) (sum_nonneg hY)) (sum_nonneg hZ)
  apply le_of_mul_le_mul_right _ he
  calc
    _ = (P^2)^2 := by ring
    _ ≤ (A*C)^2 := pow_le_pow_left₀ (sq_nonneg _) h₁ _
    _ = A^2 * C^2 := mul_pow A C 2
    _ ≤ X * P * (Y * Z) := mul_le_mul h₂ h₃ (sq_nonneg _) hxp
    _ = _ := by ring

#print axioms product_cube

end Erdos688.Mix
