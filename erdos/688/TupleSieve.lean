import RowFractionBands
import Mathlib.Algebra.BigOperators.Ring.Finset

/-!
# Erdős 688 · Omitir una clase en cada primo de una lista

Se quita la clase menos poblada. No se impone ninguna estructura al
conjunto de entrada. El producto recoge la fracción que se conserva.
-/

namespace Erdos688.Tuple
open Finset Filter

def Omits (A : Finset ℕ) (p : ℕ) : Prop :=
  ∃ r : ℕ, r < p ∧ ∀ x ∈ A, x % p ≠ r

def Admissible (A : Finset ℕ) : Prop :=
  ∀ p : ℕ, p.Prime → Omits A p

/-- Hipótesis eventual para todos los conjuntos admisibles del intervalo. -/
def Upper (C : ℝ) : Prop :=
  ∀ᶠ M : ℕ in atTop, ∀ A : Finset ℕ, A ⊆ Icc 1 M → Admissible A →
    (A.card : ℝ) * Real.log M ≤ C * M

noncomputable def small (M : ℕ) : Finset ℕ :=
  (⌊(M:ℝ) ^ (1/25:ℝ)⌋₊).primesLE

noncomputable def retain (S : Finset ℕ) : ℝ :=
  ∏ p ∈ S, (1 - (p:ℝ)⁻¹)

theorem mem_small {M p : ℕ} :
    p ∈ small M ↔ (p:ℝ) ≤ (M:ℝ) ^ (1/25:ℝ) ∧ p.Prime := by
  rw [small, Nat.mem_primesLE, Nat.le_floor_iff (Real.rpow_nonneg (Nat.cast_nonneg _) _)]

theorem omits_subset {A B : Finset ℕ} {p : ℕ} (h : A ⊆ B) (hb : Omits B p) :
    Omits A p := by
  obtain ⟨r, hr, h'⟩ := hb
  exact ⟨r, hr, fun x hx => h' x (h hx)⟩

theorem retain_nonneg (S : Finset ℕ) (hs : ∀ p ∈ S, p.Prime) :
    0 ≤ retain S := by
  refine prod_nonneg fun p hp => sub_nonneg.mpr (inv_le_one_of_one_le₀ ?_)
  exact_mod_cast (hs p hp).one_lt.le

theorem keep_one (X : Finset ℕ) {p : ℕ} (hp : p.Prime) :
    ∃ A : Finset ℕ, A ⊆ X ∧ Omits A p ∧
        (1 - (p:ℝ)⁻¹) * X.card ≤ (A.card:ℝ) := by
  have hp' : 0 < (p:ℝ) := Nat.cast_pos.mpr hp.pos
  have hmap : ∀ x ∈ X, x % p ∈ range p := fun x _ => mem_range.mpr (Nat.mod_lt x hp.pos)
  have he : (∑ r ∈ range p, ((X.filter fun x => x % p = r).card:ℝ)) ≤
      ∑ _r ∈ range p, (p:ℝ)⁻¹ * X.card := by
    rw [sum_const, ← Nat.cast_sum, sum_card_fiberwise_eq_card_filter, filter_true_of_mem]
    · rw [card_range, nsmul_eq_mul, ← mul_assoc, mul_inv_cancel₀ hp'.ne', one_mul]
    · exact hmap
  obtain ⟨r,hr,h⟩ := exists_le_of_sum_le (nonempty_range_iff.mpr hp.ne_zero) he
  let B := X.filter fun x => x % p = r
  have hb : B ⊆ X := filter_subset _ _
  refine ⟨X \ B, sdiff_subset, ⟨r,mem_range.mp hr,?_⟩,?_⟩
  · intro x hx heq
    exact (mem_sdiff.mp hx).2 (mem_filter.mpr ⟨(mem_sdiff.mp hx).1, heq⟩)
  · rw [card_sdiff_of_subset hb, Nat.cast_sub (card_le_card hb)]
    change (B.card:ℝ) ≤ _ at h
    linarith only [h]

theorem keep (S X : Finset ℕ) (hs : ∀ p ∈ S, p.Prime) :
    ∃ A : Finset ℕ, A ⊆ X ∧ (∀ p ∈ S, Omits A p) ∧
        retain S * X.card ≤ (A.card:ℝ) := by
  induction S using Finset.induction_on generalizing X with
  | empty => exact ⟨X, Subset.rfl, by simp, by simp [retain]⟩
  | @insert p S hp ih =>
    have hp' := hs p (mem_insert_self _ _)
    have hS : ∀ q ∈ S, q.Prime := fun q hq => hs q (mem_insert_of_mem hq)
    obtain ⟨B,hb,hbp,hb'⟩ := keep_one X hp'
    obtain ⟨A,ha,hA,ha'⟩ := ih B hS
    refine ⟨A,ha.trans hb,?_,?_⟩
    · intro q hq
      rcases mem_insert.mp hq with rfl | hq
      · exact omits_subset ha hbp
      · exact hA q hq
    · have he := (mul_le_mul_of_nonneg_left hb' (retain_nonneg S hS)).trans ha'
      rw [retain, prod_insert hp]
      unfold retain at he
      convert he using 1
      ring

#print axioms mem_small
#print axioms omits_subset
#print axioms retain_nonneg
#print axioms keep_one
#print axioms keep
end Erdos688.Tuple
