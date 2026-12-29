import Conjectures.Kahle.CornerMatrix

/-! The order-two corner design. Both rows and columns are indexed by subsets
of at most two elements. We use inclusion and cardinality directly, without
fixing an arbitrary ordering within each layer. -/

noncomputable section
namespace Kahle
open Finset Matrix

abbrev Corner (k : ℕ) := {B : Finset (Fin k) // B.card ≤ 2}

variable {k : ℕ} {C : Finset (Fin k)}

def feature (C : Finset (Fin k)) (A : Corner k) : ℝ :=
  if A.val ⊆ C then 1 else 0

def supportMatrix (k : ℕ) : Matrix (Corner k) (Corner k) ℝ :=
  Matrix.of fun B => feature B.val

/-- Inclusion makes the support matrix block triangular by set size.
In each diagonal block, inclusion is equality. -/
theorem support_det (k : ℕ) : (supportMatrix k).det = 1 :=
  Design.incidence_det 2 k

theorem support_isUnit (k : ℕ) : IsUnit (supportMatrix k) := by
  rw [Matrix.isUnit_iff_isUnit_det, support_det]
  exact isUnit_one

/-- Reindex the sum over support points whose predictor sets are subsets of C. -/
theorem sum_corner (C : Finset (Fin k)) (g : Finset (Fin k) → ℝ) :
    (∑ B : Corner k, if B.val ⊆ C then g B.val else 0) = ∑ B ∈ indices 2 C, g B :=
  Design.sum_index 2 C g

/-- Signed coordinates off the support, for an index contained in the test set. -/
def backCoefficient (m j : ℕ) : ℝ :=
  if j = 0 then ((m - 1).choose 2 : ℝ) else if j = 1 then 2 - (m : ℝ) else 1

theorem backCoefficient_sq {m j : ℕ} (hm : 2 < m) (hj : j ≤ 2) :
    backCoefficient m j ^ 2 = W 2 m j := by
  have hj' : j = 0 ∨ j = 1 ∨ j = 2 := by omega
  rcases hj' with rfl | rfl | rfl
  · simp [backCoefficient, W]
  · have hs : m - 1 - 1 = m - 2 := by omega
    simp [backCoefficient, W, hs, Nat.cast_sub hm.le]
    ring
  · simp [backCoefficient, W]

/-- On the support the coordinate vector is a standard basis vector. -/
def coordinates (C : Finset (Fin k)) : Corner k → ℝ :=
  if h : C.card ≤ 2 then Pi.single (⟨C, h⟩ : Corner k) 1
  else fun B => if B.val ⊆ C then backCoefficient C.card B.val.card else 0

theorem coordinates_support (h : C.card ≤ 2) :
    coordinates C = Pi.single (⟨C, h⟩ : Corner k) 1 := by
  simp [coordinates, h]

theorem coordinates_off (h : 2 < C.card) (B : Corner k) :
    coordinates C B = if B.val ⊆ C then backCoefficient C.card B.val.card else 0 := by
  simp [coordinates, h.not_ge]

/-- Count the indices of each size in an interval of the inclusion poset. -/
private theorem interval_layer (A C : Finset (Fin k)) (ha : A ⊆ C)
    (j : ℕ) (hj : j ≤ 2) :
    (∑ B ∈ indices 2 C with B.card = j,
      if A ⊆ B then backCoefficient C.card B.card else 0) =
    (if A.card ≤ j then ((C.card - A.card).choose (j - A.card) : ℝ) else 0) *
      backCoefficient C.card j := by
  have hs : (indices 2 C).filter (fun B => B.card = j) = C.powersetCard j := by
    ext B
    simp only [mem_filter, mem_indices, mem_powersetCard]
    exact ⟨fun h => ⟨h.1.1, h.2⟩, fun h => ⟨⟨h.1, h.2 ▸ hj⟩, h.2⟩⟩
  rw [hs, ← sum_filter]
  by_cases h : A.card ≤ j
  · rw [ite_eq_left h]
    calc
      _ = ∑ _B ∈ C.powersetCard j with A ⊆ _B, backCoefficient C.card j := by
        refine sum_congr rfl ?_
        intro B hb
        rw [(mem_powersetCard.mp (mem_filter.mp hb).1).2]
      _ = _ := by
        rw [sum_const, nsmul_eq_mul, card_filter_powersetCard_subset A C j ha h]
  · rw [ite_eq_right h, zero_mul]
    refine sum_eq_zero ?_
    intro B hB
    obtain ⟨hb, haB⟩ := mem_filter.mp hB
    exact (h ((card_le_card haB).trans (mem_powersetCard.mp hb).2.le)).elim

private theorem interval_sum {A C : Finset (Fin k)} (hc : 2 < C.card) (ha : A.card ≤ 2) :
    (∑ B ∈ indices 2 C, if A ⊆ B then backCoefficient C.card B.card else 0) =
    if A ⊆ C then (1 : ℝ) else 0 := by
  by_cases h : A ⊆ C
  · have hm : ∀ B ∈ indices 2 C, B.card ∈ range 3 :=
      fun B hb => mem_range.mpr (Nat.lt_succ_of_le (mem_indices.mp hb).2)
    rw [ite_eq_left h, ← sum_fiberwise_of_maps_to (g := Finset.card) hm,
      sum_range_succ, sum_range_succ, sum_range_succ, sum_range_zero, zero_add,
      interval_layer A C h 0 (by decide), interval_layer A C h 1 (by decide),
      interval_layer A C h 2 (by decide)]
    have h1 : 1 ≤ C.card := by omega
    have hcases : A.card = 0 ∨ A.card = 1 ∨ A.card = 2 := by omega
    rcases hcases with hA | hA | hA <;>
      norm_num [hA, backCoefficient, Nat.cast_choose_two, Nat.cast_sub h1]
    ring
  · rw [ite_eq_right h]
    exact sum_eq_zero fun B hb => ite_eq_right (fun hs => h (hs.trans (mem_indices.mp hb).1))

/-- The order-two back substitution solves the support system for every test point. -/
theorem coordinates_solve (C : Finset (Fin k)) :
    (supportMatrix k)ᵀ *ᵥ coordinates C = feature C := by
  by_cases h : C.card ≤ 2
  · rw [coordinates_support h, mulVec_single_one]
    rfl
  have hc := lt_of_not_ge h
  funext A
  calc
    _ = ∑ B : Corner k, if B.val ⊆ C then
        (if A.val ⊆ B.val then backCoefficient C.card B.val.card else 0) else 0 := by
      unfold mulVec dotProduct
      refine sum_congr rfl ?_
      intro B _
      change feature B.val A * coordinates C B = _
      rw [feature, coordinates_off hc]
      split_ifs <;> simp
    _ = ∑ B ∈ indices 2 C, if A.val ⊆ B then backCoefficient C.card B.card else 0 :=
      sum_corner C (fun B => if A.val ⊆ B then backCoefficient C.card B.card else 0)
    _ = _ := interval_sum hc A.property

end Kahle
