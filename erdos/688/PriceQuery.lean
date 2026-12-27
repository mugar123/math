import PricePenalty

/-!
# La consulta de un residuo en la muestra

Se conserva exactamente la exclusión de la etiqueta consultada en la
comparación con el grado verdadero. Se usa una sola cota por clase para
poder sumar frente a cualquier perfil, elegido después de la muestra.
-/

namespace Erdos688.Price
open Finset Window Sync Redundancy Recover
open Energy (degree)

noncomputable def estimated (n : ℕ) (P : Finset ℕ) (a : ℕ → ℕ)
    (T : Batch) (p z : ℕ) : ℝ :=
  Recover.total n T (fun j x => slope (degree P a x) *
    (if p ∈ unmarked P T j then (if z%p=x%p then (1:ℝ) else 0) else 0))

noncomputable def reference (n : ℕ) (P : Finset ℕ) (a : ℕ → ℕ) (p z : ℕ) : ℝ :=
  ∑ x ∈ interval n, (if z%p=x%p then (1:ℝ) else 0) * tariff P a x p

def Queries (n : ℕ) (P : Finset ℕ) (a : ℕ → ℕ) (T : Batch) (e : ℝ) : Prop :=
  ∀ p ∈ P, ∀ z < p, estimated n P a T p z ≤ reference n P a p z + 2*e*(p : ℝ)⁻¹

/-- La condición de soporte expresa que las dos anclas son correctas
donde tienen peso. No se afirma que cualquier palabra la cumpla. -/
def Sample (n : ℕ) (P : Finset ℕ) (a : ℕ → ℕ) (T : Batch) (e : ℝ) : Prop :=
  (∀ j ∈ T.ids, ∀ x ∈ interval n, 0 ≤ T.mass j x ∧
    (0 < T.mass j x → 2 ≤ degree P a x ∧ rest P T j a x = (degree P a x : ℝ)-2)) ∧
  (∑ x ∈ interval n, base (degree P a x)) - e ≤
    Recover.total n T (fun _ x => slope (degree P a x)*((degree P a x : ℝ)-2)) ∧
  Queries n P a T e

noncomputable def bill (n : ℕ) (P : Finset ℕ) (a b : ℕ → ℕ) : ℝ :=
  ∑ x ∈ interval n, ∑ p ∈ P, hit b x p * tariff P a x p

noncomputable def probe (n : ℕ) (P : Finset ℕ) (a b : ℕ → ℕ) (T : Batch) : ℝ :=
  Recover.total n T (fun j x => slope (degree P a x)*rest P T j b x)

theorem estimated_sum (n : ℕ) (P : Finset ℕ) (a b : ℕ → ℕ) (T : Batch) :
    (∑ p ∈ P, estimated n P a T p (b p)) = probe n P a b T := by
  unfold estimated probe Recover.total
  rw [sum_comm]
  apply sum_congr rfl
  intro j _
  rw [sum_comm]
  apply sum_congr rfl
  intro x _
  rw [← mul_sum, ← mul_sum]
  exact congrArg (fun z : ℝ => T.mass j x * (slope (degree P a x)*z)) (unmarked_sum P T j b x)

theorem reference_sum (n : ℕ) (P : Finset ℕ) (a b : ℕ → ℕ) :
    (∑ p ∈ P, reference n P a p (b p)) = bill n P a b := by
  unfold reference bill
  rw [sum_comm]
  rfl

theorem probe_bound {n : ℕ} {P : Finset ℕ} {a : ℕ → ℕ} {T : Batch} {e : ℝ}
    (hp : ∀ p ∈ P, p.Prime) (hs : weight P ≤ 1) (he : 0 ≤ e)
    (hq : Queries n P a T e) (b : ℕ → ℕ) :
    probe n P a b T ≤ bill n P a b + 2*e := by
  have hc (p : ℕ) (h : p ∈ P) : estimated n P a T p (b p) ≤
      reference n P a p (b p) + 2*e*(p : ℝ)⁻¹ := by
    have hu := hq p h (b p % p) (Nat.mod_lt _ (hp p h).pos)
    simpa only [estimated, reference, Nat.mod_mod] using hu
  have hu := sum_le_sum hc
  rw [estimated_sum, sum_add_distrib, reference_sum, ← mul_sum] at hu
  exact hu.trans (add_le_add le_rfl (mul_le_of_le_one_right (by positivity) hs))

theorem probe_mean (n : ℕ) (P : Finset ℕ) (a : ℕ → ℕ) (T : Batch) (B : Blend) :
    mean B (fun i => probe n P a (B.pick i) T) =
      Recover.total n T (fun j x => slope (degree P a x)*mixed P T B j x) := by
  unfold probe Recover.total
  rw [mean_sum]
  apply sum_congr rfl
  intro j _
  rw [mean_sum]
  apply sum_congr rfl
  intro x _
  rw [mean_mul, mean_mul]
  rfl

#print axioms estimated_sum
#print axioms reference_sum
#print axioms probe_bound
#print axioms probe_mean
end Erdos688.Price
