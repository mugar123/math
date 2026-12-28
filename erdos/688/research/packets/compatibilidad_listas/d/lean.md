# Control de la optimización con sumas armónicas

B-381, D. El [informe](informe.md) deduce una cota simultánea para cualquier vector de residuos alternativos a partir de la imposibilidad de mejorar cambiando una sola clase. Este bloque formaliza ese paso en cuatro lemas. Los grados de la elección inicial son sumas de indicadores naturales. Los vectores alternativos son indicadores. Los pesos de los sitios son reales no negativos, sin normalización obligatoria. Se usa $0/0=0$ para la retirada cuando el grado es cero.

La finitud de la optimización, la interpretación de la cota como suma de máximos, el muestreo, la aritmética de las listas y las implicaciones asintóticas tienen prueba escrita. Lean no certifica (L).

Se reproduce con [este programa](verificar_lean.py) desde la raíz compilada del proyecto 688 en Lean 4.36.0. El [registro](lean.log) informa de la reproducción del núcleo y de los axiomas. El ensayo no pertenece a los módulos permanentes.

~~~lean
import OverlapSync

/-! B-381. Cambio de una columna y comparación simultánea
con cualquier otra selección de una columna por etiqueta. -/
namespace Erdos688.HarmonicChoice
open Finset
noncomputable section

def reward : ℕ → ℝ
  | 0 => 0
  | m + 1 => reward m + 1 / ((m:ℝ)+1)

theorem swap_point (t a b : ℕ) (ha : a ≤ 1) (hb : b ≤ 1) (hat : a ≤ t) :
    (b:ℝ) / ((t:ℝ)+1) - (a:ℝ) / (t:ℝ) ≤ reward (t-a+b) - reward t := by
  rcases Nat.le_one_iff_eq_zero_or_eq_one.mp ha with rfl | rfl
  · rcases Nat.le_one_iff_eq_zero_or_eq_one.mp hb with rfl | rfl
    · simp
    · simp [reward]
  · cases t with
    | zero => omega
    | succ y =>
      rcases Nat.le_one_iff_eq_zero_or_eq_one.mp hb with rfl | rfl
      · simp [reward]
      · simp only [Nat.succ_sub_one, Nat.cast_succ, Nat.cast_zero, zero_add, sub_self]
        exact sub_nonpos.mpr (one_div_le_one_div_of_le
          (show (0:ℝ) < (y:ℝ)+1 by positivity)
          (show (y:ℝ)+1 ≤ (y:ℝ)+1+1 by linarith))

variable {α β : Type*}

theorem one_column (I : Finset α) (w : α → ℝ) (t a b : α → ℕ)
    (hw : ∀ x ∈ I, 0 ≤ w x) (ha : ∀ x ∈ I, a x ≤ 1)
    (hb : ∀ x ∈ I, b x ≤ 1) (hat : ∀ x ∈ I, a x ≤ t x)
    (hop : (∑ x ∈ I, w x * reward (t x - a x + b x)) ≤
           ∑ x ∈ I, w x * reward (t x)) :
    (∑ x ∈ I, w x * ((b x:ℝ) / ((t x:ℝ)+1))) ≤
    ∑ x ∈ I, w x * ((a x:ℝ) / (t x:ℝ)) := by
  apply sub_nonpos.mp
  apply le_trans _ (sub_nonpos.mpr hop)
  rw [← sum_sub_distrib, ← sum_sub_distrib]
  refine sum_le_sum fun x hx => ?_
  rw [← mul_sub, ← mul_sub]
  exact mul_le_mul_of_nonneg_left
    (swap_point _ _ _ (ha x hx) (hb x hx) (hat x hx)) (hw x hx)

theorem row (Q : Finset β) (w : ℝ) (t : ℕ) (a : β → ℕ)
    (hw : 0 ≤ w) (ht : ∑ q ∈ Q, a q = t) :
    (∑ q ∈ Q, w * ((a q:ℝ) / (t:ℝ))) ≤ w := by
  rw [← mul_sum, ← sum_div, ← Nat.cast_sum, ht]
  by_cases h : t = 0
  · simpa [h] using hw
  · rw [div_self (by exact_mod_cast h : (t:ℝ) ≠ 0), mul_one]

theorem all_choices (I : Finset α) (Q : Finset β)
    (w : α → ℝ) (t : α → ℕ) (a b : β → α → ℕ)
    (hw : ∀ x ∈ I, 0 ≤ w x)
    (ht : ∀ x ∈ I, ∑ q ∈ Q, a q x = t x)
    (ha : ∀ q ∈ Q, ∀ x ∈ I, a q x ≤ 1)
    (hb : ∀ q ∈ Q, ∀ x ∈ I, b q x ≤ 1)
    (hop : ∀ q ∈ Q, (∑ x ∈ I, w x * reward (t x - a q x + b q x)) ≤
           ∑ x ∈ I, w x * reward (t x)) :
    (∑ q ∈ Q, ∑ x ∈ I, w x * ((b q x:ℝ) / ((t x:ℝ)+1))) ≤
    ∑ x ∈ I, w x := by
  have hat : ∀ q ∈ Q, ∀ x ∈ I, a q x ≤ t x := by
    intro q hq x hx
    rw [← ht x hx]
    exact single_le_sum (f := fun i => a i x) (fun i _ => Nat.zero_le _) hq
  have h := sum_le_sum (s := Q) fun q hq =>
    one_column I w t (a q) (b q) hw (ha q hq) (hb q hq) (hat q hq) (hop q hq)
  refine h.trans ?_
  rw [sum_comm]
  exact sum_le_sum fun x hx => row Q (w x) (t x) (fun q => a q x) (hw x hx) (ht x hx)

#print axioms swap_point
#print axioms one_column
#print axioms row
#print axioms all_choices
end
end Erdos688.HarmonicChoice
~~~
