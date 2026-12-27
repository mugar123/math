import BandLimit

/-!
# Erdős 688 · Ley de inclusiones independientes

Para un conjunto finito de índices, se desarrolla el producto binomial
suprimiendo los términos de exclusión de los índices cuya presencia
se exige. Esto da el momento conjunto de cualquier subconjunto fijo.
-/

namespace Erdos688.Moment

open Finset

noncomputable def W (I : Finset ℕ) (w : ℕ → ℝ) (S : Finset ℕ) :=
  (∏ i ∈ S, w i) * ∏ i ∈ I \ S, (1 - w i)

theorem W_nonneg {I S : Finset ℕ} {w : ℕ → ℝ} (hw : ∀ i ∈ I, 0 ≤ w i ∧ w i ≤ 1)
    (hs : S ∈ I.powerset) : 0 ≤ W I w S :=
  mul_nonneg (prod_nonneg fun i hi => (hw i (mem_powerset.mp hs hi)).1)
    (prod_nonneg fun i hi => sub_nonneg.mpr (hw i (mem_sdiff.mp hi).1).2)

theorem W_inclusion {I A : Finset ℕ} (w : ℕ → ℝ) (ha : A ⊆ I) :
    (∑ S ∈ I.powerset with A ⊆ S, W I w S) = ∏ i ∈ A, w i := by
  let g := fun i => if i ∈ A then (0 : ℝ) else 1 - w i
  have he : (∏ i ∈ I, (w i + g i)) = ∏ i ∈ A, w i := by
    rw [← prod_subset ha (f := fun i => w i + g i) (fun i _ hi => by simp [g, hi])]
    exact prod_congr rfl fun i hi => by simp [g, hi]
  rw [← he, prod_add, sum_filter]
  apply sum_congr rfl
  intro S _
  by_cases h : A ⊆ S
  · rw [ite_eq_left h, W]
    apply congrArg ((∏ i ∈ S, w i) * ·)
    exact prod_congr rfl fun i hi =>
      (ite_eq_right (fun hai => (mem_sdiff.mp hi).2 (h hai))).symm
  · rw [ite_eq_right h]
    obtain ⟨i, hi, hni⟩ := Finset.not_subset.mp h
    rw [prod_eq_zero (mem_sdiff.mpr ⟨ha hi, hni⟩) (show g i = 0 by simp [g, hi]), mul_zero]

theorem W_sum (I : Finset ℕ) (w : ℕ → ℝ) :
    (∑ S ∈ I.powerset, W I w S) = 1 := by
  simpa using W_inclusion w (empty_subset I)

theorem W_single {I : Finset ℕ} (w : ℕ → ℝ) {i : ℕ} (hi : i ∈ I) :
    (∑ S ∈ I.powerset with i ∈ S, W I w S) = w i := by
  simpa only [singleton_subset_iff, prod_singleton] using
    W_inclusion w (singleton_subset_iff.mpr hi)

theorem W_pair {I : Finset ℕ} (w : ℕ → ℝ) {i j : ℕ} (hi : i ∈ I) (hj : j ∈ I)
    (hne : i ≠ j) :
    (∑ S ∈ I.powerset with i ∈ S ∧ j ∈ S, W I w S) = w i * w j := by
  have h : ({i, j} : Finset ℕ) ⊆ I := insert_subset_iff.mpr ⟨hi, singleton_subset_iff.mpr hj⟩
  simpa only [insert_subset_iff, singleton_subset_iff, prod_pair hne] using W_inclusion w h

theorem W_empty (I : Finset ℕ) (w : ℕ → ℝ) :
    W I w ∅ = ∏ i ∈ I, (1 - w i) := by simp [W]

theorem W_empty_zero {I : Finset ℕ} {w : ℕ → ℝ} {i : ℕ} (hi : i ∈ I) (hw : w i = 1) :
    W I w ∅ = 0 := by
  rw [W_empty]
  exact prod_eq_zero hi (sub_eq_zero.mpr hw.symm)

#print axioms W_nonneg
#print axioms W_inclusion
#print axioms W_sum
#print axioms W_single
#print axioms W_pair
#print axioms W_empty
#print axioms W_empty_zero

end Erdos688.Moment
