# B-385 · Coste de las visitas descartadas

El [informe D](informe.md) aplica una comparación cuadrática a los minimizadores de lista corta. Los lemas de esta página prueban el paso de tres cotas de momentos a una cota para el cuadrado de la diferencia, el control por el denominador de marcas, el coste puntual de eliminar una visita y su suma. El origen aritmético de las hipótesis, las estimaciones asintóticas y la elección de las listas se comprueban por escrito.

En el tercer lema, $d,s$ son los grados, $g=(d-1)_+$ y $H$ el umbral. El último lema suma sobre el conjunto descartado. [Verificador](verificar_lean.py) y [salida del núcleo y de la auditoría](lean.log).

~~~lean
import OverlapSync

namespace Erdos688.MarkMass
open Finset
noncomputable section

theorem sync_bound {α : Type*} (I : Finset α) (g y : α → ℝ)
    (c B E M : ℝ) (hc : 0 ≤ c)
    (hy : (∑ i ∈ I, y i ^ 2) ≤ c^2 * B + M + E)
    (hgy : c * B - M - E ≤ ∑ i ∈ I, g i * y i)
    (hg : (∑ i ∈ I, g i ^ 2) ≤ B + E) :
    (∑ i ∈ I, (y i - c * g i)^2) ≤ (1+2*c)*M + (1+c)^2*E := by
  have he : (∑ i ∈ I, (y i - c * g i)^2) =
      (∑ i ∈ I, y i ^ 2) - 2*c*(∑ i ∈ I, g i * y i) +
      c^2*(∑ i ∈ I, g i ^ 2) := by
    rw [mul_sum, mul_sum, ← sum_sub_distrib, ← sum_add_distrib]
    refine sum_congr rfl fun i _ => ?_
    ring
  rw [he]
  linarith only [hy, mul_le_mul_of_nonneg_left hgy hc,
    mul_le_mul_of_nonneg_left hg (sq_nonneg c)]

theorem weighted_square (c g y m L : ℝ)
    (hy : 0 ≤ y) (hm : 0 ≤ m) (hL : 0 ≤ L) (hl : y ≤ L * m) :
    c^2*g^2/(1+m) ≤ 2*(y - c*g)^2 + 2*L*y := by
  apply (div_le_iff₀ (by linarith : 0 < 1+m)).2
  have h1 := mul_le_mul_of_nonneg_left hl hy
  have h2 := mul_nonneg hm (sq_nonneg (y-c*g))
  linarith only [h1,h2,sq_nonneg (2*y-c*g), mul_nonneg hL hy]

theorem discard_point (d s g H m : ℝ)
    (hd : 0 ≤ d) (hs : 0 ≤ s) (hH : 1 ≤ H) (hm : 0 ≤ m)
    (dg : d ≤ 1 ∨ d ≤ 2*g)
    (out : 2 ≤ s ∨ (s = 0 ∨ (s = 1 ∧ H < d))) :
    H * (d*s/(1+m)) ≤ 4*(g^2/(1+m)) + H^2*(s*(s-1)) := by
  have hp : 0 < 1+m := by linarith
  have h0 : 0 ≤ H := by linarith
  rw [← mul_div_assoc, ← mul_div_assoc, add_comm (4*g^2/(1+m)) _, ← sub_le_iff_le_add, ← sub_div]
  apply (div_le_iff₀ hp).2
  rcases out with h | h | ⟨h,hh⟩
  · have hs2 : 0 ≤ s*(s-1) := mul_nonneg hs (by linarith)
    have hx := mul_nonneg (mul_nonneg (sq_nonneg H) hs2) hm
    rcases dg with h1 | h2
    · have eq := mul_le_mul_of_nonneg_left h1 (mul_nonneg h0 hs)
      have ee : 1 ≤ H*(s-1) := one_le_mul_of_one_le_of_one_le hH (by linarith)
      linarith only [hx,eq,sq_nonneg g,mul_le_mul_of_nonneg_left ee (mul_nonneg h0 hs)]
    · have hg := mul_nonneg (sub_nonneg.mpr h2) (show 0 ≤ 2*g+d by linarith)
      have he := mul_nonneg (mul_nonneg (sq_nonneg H) hs) (sub_nonneg.mpr h)
      linarith only [hx,hg,he,sq_nonneg (d-H*s),sq_nonneg d]
  · subst s
    linarith only [sq_nonneg g]
  · subst s
    have h2 := dg.resolve_left (by linarith)
    have hg := mul_nonneg (sub_nonneg.mpr h2) (show 0 ≤ 2*g+d by linarith)
    linarith only [hg, mul_le_mul_of_nonneg_left hh.le hd]

theorem discard_sum {α : Type*} (I : Finset α) (H A B : ℝ)
    (f g j : α → ℝ)
    (point : ∀ i ∈ I, H * f i ≤ 4*g i + H^2*j i)
    (hg : (∑ i ∈ I, g i) ≤ A)
    (hj : (∑ i ∈ I, j i) ≤ B) :
    H * (∑ i ∈ I, f i) ≤ 4*A + H^2*B := by
  have he := sum_le_sum point
  rw [sum_add_distrib, ← mul_sum, ← mul_sum, ← mul_sum] at he
  linarith only [he,hg,mul_le_mul_of_nonneg_left hj (sq_nonneg H)]

#print axioms sync_bound
#print axioms weighted_square
#print axioms discard_point
#print axioms discard_sum
end
end Erdos688.MarkMass
~~~
