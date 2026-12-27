import SieveBand
import Mathlib.Tactic.Push

/-!
# Descomposición del error por los subconjuntos de bandas

Solo se aplica a los primos el coste de sustituir la evitación exacta
por un mayorante. La suma recorre los subconjuntos no vacíos.
-/
namespace Erdos688.Sieve
open Finset

variable {ι : Type*} [DecidableEq ι]

noncomputable def price (s : Finset ι) (k v : ι → ℕ) (J : Finset ι) : ℝ :=
  (∏ i ∈ J, tail (k i) (v i)) * ∏ i ∈ s \ J, clear (v i)

noncomputable def bill (s : Finset ι) (k v : ι → ℕ) : ℝ :=
  ∑ J ∈ s.powerset.erase ∅, price s k v J

theorem price_empty (s : Finset ι) (k v : ι → ℕ) :
    price s k v ∅ = ∏ i ∈ s, clear (v i) := by
  simp [price]

theorem price_nonneg (s : Finset ι) (k v : ι → ℕ) (J : Finset ι) :
    0 ≤ price s k v J := by
  exact mul_nonneg (prod_nonneg fun _ _ => tail_nonneg _ _)
    (prod_nonneg fun _ _ => clear_nonneg _)

theorem expansion (s : Finset ι) (k v : ι → ℕ) :
    (∏ i ∈ s, (tail (k i) (v i) + clear (v i))) =
      bill s k v + ∏ i ∈ s, clear (v i) := by
  rw [prod_add (fun i => tail (k i) (v i)) (fun i => clear (v i)) s]
  rw [← price_empty s k v]
  exact (sum_erase_add _ (price s k v) (mem_powerset.mpr (empty_subset s))).symm

theorem product_cost (s : Finset ι) (k v : ι → ℕ) :
    (∏ i ∈ s, upper (k i) (v i)) - (∏ i ∈ s, clear (v i)) ≤ bill s k v := by
  rw [sub_le_iff_le_add, ← expansion]
  exact prod_le_prod₀ (fun _ _ => upper_nonneg _ _) fun _ _ => upper_cost _ _

omit [DecidableEq ι] in
theorem product_clear (s : Finset ι) (v : ι → ℕ) :
    (∏ i ∈ s, clear (v i)) = if ∀ i ∈ s, v i = 0 then 1 else 0 := by
  split
  · rename_i h
    exact prod_eq_one fun i hi => by simp [clear,h i hi]
  · rename_i h
    push Not at h
    obtain ⟨i,hi,hv⟩ := h
    exact prod_eq_zero hi (by simp [clear,hv])

#print axioms expansion
#print axioms product_cost
#print axioms product_clear
end Erdos688.Sieve
