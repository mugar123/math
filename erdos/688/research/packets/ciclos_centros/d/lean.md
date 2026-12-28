# B-384 · Los incrementos de cobertura al revelar las columnas

En el [informe de D](informe.md) se acota la masa de una columna después del recorte de grados. Para la revelación de columnas independientes, el incremento de cobertura disminuye con el número de aciertos previos. Sumando en orden inverso los incrementos sin esos aciertos previos se paga a lo sumo el umbral. El cuarto lema estima la varianza condicional en una ley finita.

El [verificador](verificar_lean.py) extrae el bloque desde la raíz compilada, ejecuta Lean 4.36.0 y reproduce los teoremas en el núcleo. El [registro](lean.log) informa de los axiomas. El origen aritmético de las premisas, la concentración exponencial y el paso a los ciclos se verifican por escrito.

~~~lean
import OverlapSync

namespace Erdos688.CoverClock
open Finset
noncomputable section

theorem column_mass {α : Type*} (I : Finset α) (w : α → ℝ) (D C : ℝ)
    (hd : 0 ≤ D) (hw : ∀ i ∈ I, w i ≤ D) (hc : (I.card : ℝ) ≤ C) :
    (∑ i ∈ I, w i) ≤ C * D := by
  calc
    _ ≤ ∑ _i ∈ I, D := sum_le_sum hw
    _ = (I.card : ℝ) * D := by simp
    _ ≤ _ := mul_le_mul_of_nonneg_right hc hd

theorem cap_increment (h k m b : ℕ) :
    min h (k + m + b) - min h (k + m) ≤ min h (k + b) - min h k := by
  omega

theorem cap_budget (h n : ℕ) (b : ℕ → ℕ) :
    (∑ j ∈ range n, (min h ((∑ i ∈ range j, b i) + b j) -
       min h (∑ i ∈ range j, b i))) ≤ h := by
  suffices (∑ j ∈ range n, (min h ((∑ i ∈ range j, b i) + b j) -
       min h (∑ i ∈ range j, b i))) = min h (∑ i ∈ range n, b i) from
    this.trans_le (min_le_left _ _)
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, ih, sum_range_succ b]
    omega

theorem variance_cap {α : Type*} (I : Finset α) (p f : α → ℝ) (b m : ℝ)
    (hp : ∀ i ∈ I, 0 ≤ p i) (hs : ∑ i ∈ I, p i = 1)
    (hl : ∀ i ∈ I, 0 ≤ f i) (hu : ∀ i ∈ I, f i ≤ b)
    (hm : ∑ i ∈ I, p i * f i = m) :
    (∑ i ∈ I, p i * (f i - m)^2) ≤ b*m := by
  have t : (∑ i ∈ I, p i * (f i)^2) ≤ b*m := by
    conv_rhs => rw [← hm, mul_sum]
    refine sum_le_sum fun i hi => ?_
    have h := mul_le_mul_of_nonneg_left (hu i hi)
      (mul_nonneg (hp i hi) (hl i hi))
    nlinarith only [h]
  have e : (∑ i ∈ I, p i * (f i - m)^2) =
      (∑ i ∈ I, p i * (f i)^2) - 2*m*(∑ i ∈ I, p i*f i) +
      m^2*(∑ i ∈ I, p i) := by
    rw [mul_sum, mul_sum, ← sum_sub_distrib, ← sum_add_distrib]
    exact sum_congr rfl fun i _ => by ring
  rw [e, hs, hm]
  nlinarith only [t, sq_nonneg m]

#print axioms column_mass
#print axioms cap_increment
#print axioms cap_budget
#print axioms variance_cap
end
end Erdos688.CoverClock
~~~
