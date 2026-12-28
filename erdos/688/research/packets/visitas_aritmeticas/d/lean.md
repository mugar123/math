# Control de la transferencia de predicciones

B-380, D. Esta comprobación aislada cubre el paso de la puntuación individual a la desigualdad global (D2) en [el informe](informe.md), para grados naturales y números de pares admitidos entre cero y el total de pares ordenados. Se comprueba la cota de la contribución en cada sitio y la aplicación de Cauchy. La justificación probabilística, las listas, el cálculo de las progresiones y las consecuencias asintóticas tienen prueba escrita. La verificación no establece (L).

Se reproduce con [este programa](verificar_lean.py) desde la raíz del proyecto 688 compilado con Lean 4.36.0. El [registro](lean.log) informa de la reproducción del núcleo y de los axiomas. El ensayo no pertenece a los módulos permanentes.

~~~lean
import OverlapSync

/-! Control focal B-380. El dato e es un número de parejas ordenadas
que satisfacen una predicción. El presupuesto aritmético va por separado. -/
namespace Erdos688.Prediction
open Finset
noncomputable section

def missed (k d t s : ℕ) : ℝ := if t ≤ k then (d : ℝ) * s else 0
def charge (k d t s : ℕ) : ℝ :=
  (s:ℝ) * (s - 1 : ℕ) + missed k d t s + (t : ℝ)*s/(k+1:ℝ)
def score (d s : ℕ) (e : ℝ) : ℝ :=
  if 2 ≤ d then e / ((d:ℝ)-1) * s else 0

theorem charge_nn (k d t s : ℕ) : 0 ≤ charge k d t s := by
  unfold charge missed
  split <;> positivity

theorem charge_bound (k d t s : ℕ) (hd : 1 ≤ d) :
    (s:ℝ)^2 ≤ charge k d t s := by
  have he : (s:ℝ)^2 = (s:ℝ) * (s - 1 : ℕ) + s := by
    cases s with
    | zero => simp
    | succ y => simp only [Nat.succ_sub_one, Nat.cast_succ]; ring
  rw [he, charge, add_assoc]
  apply add_le_add le_rfl
  by_cases h : t ≤ k
  · simp only [missed, h, ↓reduceIte]
    have h' : (1:ℝ) ≤ d := by exact_mod_cast hd
    exact le_trans (le_mul_of_one_le_left (by positivity) h')
      (le_add_of_nonneg_right (by positivity))
  · simp only [missed, h, ↓reduceIte, zero_add]
    apply (le_div_iff₀ (by positivity : 0 < (k:ℝ)+1)).mpr
    rw [mul_comm]
    have h' : (k:ℝ)+1 ≤ t := by exact_mod_cast (show k+1 ≤ t by omega)
    exact mul_le_mul_of_nonneg_right h' (by positivity)

theorem score_bound (k d t s : ℕ) {e : ℝ} (he : 0 ≤ e)
    (hu : e ≤ (d:ℝ) * ((d:ℝ)-1)) :
    (score d s e)^2 ≤ (2*e) * charge k d t s := by
  rw [score]
  split
  next hd =>
    have h2 : (2:ℝ) ≤ d := by exact_mod_cast hd
    have h1 : (0:ℝ) < (d:ℝ)-1 := by linarith
    have h3 : e ≤ 2*((d:ℝ)-1)^2 := by
      exact hu.trans (by nlinarith [mul_nonneg (sub_nonneg.mpr h2) h1.le])
    have hv : (e / ((d:ℝ)-1))^2 ≤ 2*e := by
      rw [div_pow]
      apply (div_le_iff₀ (sq_pos_of_pos h1)).mpr
      nlinarith only [mul_le_mul_of_nonneg_left h3 he]
    rw [mul_pow]
    exact mul_le_mul hv (charge_bound k d t s (by omega)) (sq_nonneg _)
      (by positivity)
  next =>
    rw [zero_pow (by decide : 2 ≠ 0)]
    exact mul_nonneg (by positivity) (charge_nn _ _ _ _)

theorem prediction_bound {α : Type*} (I : Finset α) (k : ℕ)
    (d t s : α → ℕ) (e : α → ℝ)
    (he : ∀ i ∈ I, 0 ≤ e i)
    (hu : ∀ i ∈ I, e i ≤ (d i:ℝ) * ((d i:ℝ)-1)) :
    (∑ i ∈ I, score (d i) (s i) (e i))^2 ≤
      (2 * ∑ i ∈ I, e i) * (∑ i ∈ I, charge k (d i) (t i) (s i)) := by
  have expand : 2 * (∑ i ∈ I, e i) = ∑ i ∈ I, 2 * e i := by rw [mul_sum]
  rw [expand]
  refine sum_sq_le_sum_mul_sum_of_sq_le_mul I
    (r := fun i => score (d i) (s i) (e i))
    (f := fun i => 2 * e i) (g := fun i => charge k (d i) (t i) (s i)) ?_ ?_ ?_
  · exact fun i hi => mul_nonneg (by norm_num) (he i hi)
  · exact fun i _ => charge_nn k (d i) (t i) (s i)
  · exact fun i hi => score_bound k (d i) (t i) (s i) (he i hi) (hu i hi)

#print axioms charge_nn
#print axioms charge_bound
#print axioms score_bound
#print axioms prediction_bound
end
end Erdos688.Prediction
~~~
