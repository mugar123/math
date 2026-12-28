# Verificación aislada del recorte de grados

[B-382, D](informe.md). Dado el recuento de pares de posiciones distintas que comparten un primo, el primer lema aísla la desigualdad escalar y el segundo deduce el coste de borrar los sitios de grado alto. El tercero controla el momento mixto por Cauchy. La justificación aritmética de las hipótesis, el resultado polinómico de B-253, las estimaciones de Fourier y el argumento asintótico tienen prueba escrita.

Se reproduce desde la raíz compilada del proyecto 688 con [el verificador](verificar_lean.py) y Lean 4.36.0. El [registro](lean.log) informa de la reproducción del núcleo y de los axiomas. Este bloque no prueba la cota inferior de (D4).

~~~lean
import OverlapSync

/-! B-382. Poda de incidencias y estimación de la media cuadrática. -/
namespace Erdos688.RowTrim
open Finset
noncomputable section

theorem scalar_trim {s h k m : ℝ} (hs : 0 ≤ s)
    (hh : 0 ≤ h) (hk : 0 ≤ k) (hm : h*k ≤ m)
    (hc : 2*s ≤ h^2) (hpair : m^2 ≤ s*(m+k^2)) :
    m ≤ 2*s := by
  have h1 : (h*k)^2 ≤ m^2 := pow_le_pow_left₀ (mul_nonneg hh hk) hm 2
  rw [mul_pow] at h1
  have h2 := mul_le_mul_of_nonneg_right hc (sq_nonneg k)
  by_contra! hbad
  have h3 : 0 < m := by linarith
  nlinarith only [h1, h2, hpair, mul_pos h3 (sub_pos.mpr hbad)]

theorem trim_columns {α : Type*} (P : Finset α) (a : α → ℝ)
    (h k : ℝ) (hh : 0 ≤ h) (hk : 0 ≤ k)
    (hd : h*k ≤ ∑ p ∈ P, a p) (hc : 2*(P.card:ℝ) ≤ h^2)
    (hp : (∑ p ∈ P, a p * (a p - 1)) ≤ k^2) :
    (∑ p ∈ P, a p) ≤ 2*(P.card:ℝ) := by
  have h1 : (∑ p ∈ P, a p)^2 ≤
      (∑ _p ∈ P, (1:ℝ)) * (∑ p ∈ P, (a p)^2) := by
    refine sum_sq_le_sum_mul_sum_of_sq_le_mul P (r := a) (f := fun _ => 1)
      (g := fun p => (a p)^2) (fun _ _ => by norm_num) (fun _ _ => sq_nonneg _) ?_
    intro p _
    rw [one_mul]
  have h2 : (∑ p ∈ P, (a p)^2) ≤ (∑ p ∈ P, a p) + k^2 := by
    apply sub_le_iff_le_add'.mp
    rw [← sum_sub_distrib]
    refine le_trans (le_of_eq ?_) hp
    exact sum_congr rfl fun p _ => by ring
  have hc1 : (∑ _p ∈ P, (1:ℝ)) = P.card := by simp
  rw [hc1] at h1
  apply scalar_trim (by positivity) hh hk hd hc
  exact h1.trans (mul_le_mul_of_nonneg_left h2 (by positivity))

theorem mixed_square {α : Type*} (I : Finset α) (d s : α → ℝ) (h : ℝ)
    (hd : ∀ i ∈ I, 0 ≤ d i) (hs : ∀ i ∈ I, d i ≤ h) :
    (∑ i ∈ I, (d i)^2*s i)^2 ≤
    (h * ∑ i ∈ I, (d i)^3) * (∑ i ∈ I, (s i)^2) := by
  have hs1 : h * (∑ i ∈ I, (d i)^3) = ∑ i ∈ I, h*(d i)^3 := by rw [mul_sum]
  rw [hs1]
  refine sum_sq_le_sum_mul_sum_of_sq_le_mul I
    (r := fun i => (d i)^2*s i) (f := fun i => h * (d i)^3)
    (g := fun i => (s i)^2) ?_ (fun _ _ => sq_nonneg _) ?_
  · intro i hi
    exact mul_nonneg ((hd i hi).trans (hs i hi)) (pow_nonneg (hd i hi) 3)
  · intro i hi
    rw [mul_pow]
    refine mul_le_mul_of_nonneg_right ?_ (sq_nonneg _)
    calc
      ((d i)^2)^2 = d i * (d i)^3 := by ring
      _ ≤ h * (d i)^3 := mul_le_mul_of_nonneg_right (hs i hi) (pow_nonneg (hd i hi) 3)

#print axioms scalar_trim
#print axioms trim_columns
#print axioms mixed_square
end
end Erdos688.RowTrim
~~~
