import Conjectures.Kahle.Basic
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Data.Nat.Choose.Sum

/-! Inclusion inversion for corner designs of arbitrary order. Grouping by
the number of new elements gives the signed binomial coefficient off the
support. A second sum over a full inclusion interval cancels every term
except its lower endpoint. -/

namespace Kahle.Design
open Finset

variable {k d : ℕ} {A B C D : Finset (Fin k)}

/-- In the truncated interval above A there are choose(|C|−|A|,j)
indices with j additional elements. -/
private theorem layers (hAC : A ⊆ C) (ha : A.card ≤ d) (f : ℕ → ℝ) :
    (∑ D ∈ indices d C with A ⊆ D, f (D.card - A.card)) =
      ∑ j ∈ range (d - A.card + 1), f j * ((C.card - A.card).choose j : ℝ) := by
  let S := (indices d C).filter (A ⊆ ·)
  have hm : ∀ D ∈ S, D.card - A.card ∈ range (d - A.card + 1) := by
    intro D hD
    have hd := (mem_indices.mp (mem_filter.mp hD).1).2
    exact mem_range_succ_iff.mpr (Nat.sub_le_sub_right hd _)
  rw [← sum_fiberwise_of_maps_to' (s := S) (t := range (d - A.card + 1))
    (g := fun D : Finset (Fin k) => D.card - A.card) hm f]
  refine sum_congr rfl fun j hj => ?_
  have hj' := mem_range_succ_iff.mp hj
  have he : S.filter (fun D => D.card - A.card = j) =
      (C.powersetCard (j + A.card)).filter (A ⊆ ·) := by
    ext D
    simp only [S, mem_filter, mem_indices, mem_powersetCard]
    constructor
    · rintro ⟨⟨⟨hdc, _⟩, had⟩, heq⟩
      have := card_le_card had
      exact ⟨⟨hdc, by omega⟩, had⟩
    · rintro ⟨⟨hdc, heq⟩, had⟩
      exact ⟨⟨⟨hdc, by omega⟩, had⟩, by omega⟩
  rw [sum_const, nsmul_eq_mul', he, card_filter_powersetCard_subset _ _ _ hAC (by omega),
    Nat.add_sub_cancel]

/-- Summing the inclusion inverse over a truncated column gives the
off-support coefficient for B. -/
private theorem truncated_column (hc : d < C.card) (hb : B ∈ indices d C) :
    (∑ D ∈ indices d C with B ⊆ D, (-1 : ℝ) ^ (D.card - B.card)) =
      (-1 : ℝ) ^ (d - B.card) * ((C.card - B.card - 1).choose (d - B.card) : ℝ) := by
  obtain ⟨hbc, hm⟩ := mem_indices.mp hb
  rw [layers hbc hm (fun j => (-1 : ℝ) ^ j)]
  have he := Int.alternating_sum_range_choose_eq_choose
    (n := C.card - B.card - 1) (m := d - B.card)
  rw [show C.card - B.card - 1 + 1 = C.card - B.card by omega] at he
  exact_mod_cast he

/-- On a full interval the alternating sum vanishes unless A = D. -/
private theorem full_interval (had : A ⊆ D) :
    (∑ B ∈ indices D.card D with A ⊆ B, (-1 : ℝ) ^ (D.card - B.card)) =
      if A = D then (1 : ℝ) else 0 := by
  have ha := card_le_card had
  calc
    _ = ∑ B ∈ indices D.card D with A ⊆ B,
          (-1 : ℝ) ^ (D.card - A.card - (B.card - A.card)) := by
      refine sum_congr rfl fun B hB => ?_
      have := card_le_card (mem_filter.mp hB).2
      rw [show D.card - A.card - (B.card - A.card) = D.card - B.card by omega]
    _ = ∑ j ∈ range (D.card - A.card + 1),
          (-1 : ℝ) ^ j * ((D.card - A.card).choose j : ℝ) := by
      rw [layers had ha (fun j => (-1 : ℝ) ^ (D.card - A.card - j)),
        ← sum_range_reflect]
      refine sum_congr rfl fun j hj => ?_
      have hj' := mem_range_succ_iff.mp hj
      rw [Nat.add_sub_cancel, Nat.sub_sub_self hj', Nat.choose_symm hj']
    _ = _ := by
      have he := Int.alternating_sum_range_choose (n := D.card - A.card)
      have hz : D.card - A.card = 0 ↔ A = D :=
        ⟨fun h => eq_of_subset_of_card_le had (by omega), fun h => by rw [h, Nat.sub_self]⟩
      simp only [hz] at he
      exact_mod_cast he

/-- The signed coefficients solve the transposed support system, tested at
the column for any admissible interaction A. -/
theorem interval_sum (hc : d < C.card) (ha : A.card ≤ d) :
    (∑ B ∈ indices d C, if A ⊆ B then
      (-1 : ℝ) ^ (d - B.card) * ((C.card - B.card - 1).choose (d - B.card) : ℝ)
      else 0) = if A ⊆ C then (1 : ℝ) else 0 := by
  by_cases hAC : A ⊆ C
  · rw [ite_eq_left hAC, ← sum_filter]
    let S := (indices d C).filter (A ⊆ ·)
    calc
      _ = ∑ B ∈ S, ∑ D ∈ indices d C with B ⊆ D, (-1 : ℝ) ^ (D.card - B.card) :=
        sum_congr rfl fun B hB => (truncated_column hc (mem_filter.mp hB).1).symm
      _ = ∑ D ∈ S, ∑ B ∈ indices D.card D with A ⊆ B, (-1 : ℝ) ^ (D.card - B.card) := by
        apply sum_comm'
        intro B D
        simp only [S, mem_filter, mem_indices]
        constructor
        · rintro ⟨⟨_, hab⟩, ⟨hdc, hd⟩, hbd⟩
          exact ⟨⟨⟨hbd, card_le_card hbd⟩, hab⟩, ⟨hdc, hd⟩, hab.trans hbd⟩
        · rintro ⟨⟨⟨hbd, _⟩, hab⟩, ⟨hdc, hd⟩, _⟩
          exact ⟨⟨⟨hbd.trans hdc, (card_le_card hbd).trans hd⟩, hab⟩, ⟨hdc, hd⟩, hbd⟩
      _ = ∑ D ∈ S, if A = D then (1 : ℝ) else 0 :=
        sum_congr rfl fun D hD => full_interval (mem_filter.mp hD).2
      _ = 1 := by simp [S, hAC, ha]
  · rw [ite_eq_right hAC]
    exact sum_eq_zero fun B hb => ite_eq_right (fun hs => hAC (hs.trans (mem_indices.mp hb).1))

end Kahle.Design
