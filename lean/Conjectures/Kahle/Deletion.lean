import Conjectures.Kahle.Basic

/-! Order two. The product removed in a deletion is computed relative to
the entire ambient set, including when we sum over a smaller subset. -/
noncomputable section
namespace Kahle
open Finset
variable {k : ℕ} {μ : Finset (Fin k) → ℝ} {C D B : Finset (Fin k)}

def Z (μ : Finset (Fin k) → ℝ) (C : Finset (Fin k)) (i : Fin k) : ℝ := P 2 μ (C.erase i) / P 2 μ C

/-- Real coefficients in the tested range. Subtraction here is signed. -/
def a (m : ℕ) : ℝ := (m - 1 : ℝ) * (m - 2) / 2
def b (m : ℕ) : ℝ := (m : ℝ) - 2
def q (m : ℕ) : ℝ := (m : ℝ) * (m - 1) / 2

def X (μ : Finset (Fin k) → ℝ) (C : Finset (Fin k)) := ∑ i ∈ C, 1 / μ {i}
def V (μ : Finset (Fin k) → ℝ) (C : Finset (Fin k)) := ∑ B ∈ C.powersetCard 2, 1 / μ B
def Y (μ : Finset (Fin k) → ℝ) (C : Finset (Fin k)) := ∑ B ∈ C.powersetCard 2, 1 / P 2 μ B

theorem Z_pos (hμ : Admissible 2 μ) (C : Finset (Fin k)) (i : Fin k) : 0 < Z μ C i :=
  div_pos (P_pos hμ _) (P_pos hμ _)

/-- Only indices containing the deleted vertex contribute to the ratio. -/
theorem Z_factors (hμ : Admissible 2 μ) (C : Finset (Fin k)) (i : Fin k) :
    Z μ C i = 1 / ∏ A ∈ factors 2 C with i ∈ A, μ A := by
  have he : factors 2 (C.erase i) = (factors 2 C).filter (i ∉ ·) := by
    ext A
    simp only [mem_factors, mem_filter, subset_erase]
    tauto
  have hp : (∏ A ∈ factors 2 C with i ∈ A, μ A) * P 2 μ (C.erase i) = P 2 μ C := by
    unfold P
    rw [he]
    exact prod_filter_mul_prod_filter_not _ _ _
  rw [Z, ← hp, mul_comm, ← div_div]
  simp [(P_pos hμ (C.erase i)).ne']

theorem Z_mono (hμ : Admissible 2 μ) (h : D ⊆ C) (i : Fin k) :
    Z μ D i ≤ Z μ C i := by
  rw [Z_factors hμ, Z_factors hμ]
  refine one_div_le_one_div_of_le (prod_pos fun A ha =>
    (factor_bounds hμ (mem_filter.mp ha).1).1) ?_
  apply prod_le_prod_of_subset_of_le_one₀
  · intro A ha
    simp only [mem_filter, mem_factors] at ha ⊢
    exact ⟨⟨ha.1.1.trans h, ha.1.2⟩, ha.2⟩
  · exact fun _ ha => (factor_bounds hμ (mem_filter.mp ha).1).1.le
  · exact fun _ ha _ => (factor_bounds hμ (mem_filter.mp ha).1).2

/-- Telescope deletions inside D and compare each step with deletion in C. -/
theorem Z_prod (hμ : Admissible 2 μ) (h : D ⊆ C) :
    1 / P 2 μ D ≤ ∏ i ∈ D, Z μ C i := by
  induction D using Finset.induction_on with
  | empty => simp
  | @insert i D hi ih =>
    rw [prod_insert hi]
    refine le_trans ?_ (mul_le_mul (Z_mono hμ h i) (ih ((subset_insert i D).trans h))
      (one_div_pos.mpr (P_pos hμ D)).le (Z_pos hμ C i).le)
    rw [Z, erase_insert hi]
    exact le_of_eq (by field_simp [(P_pos hμ D).ne'])

theorem sum_erase (g : Fin k → ℝ) (C : Finset (Fin k)) :
    (∑ i ∈ C, ∑ j ∈ C.erase i, g j) = ((C.card : ℝ) - 1) * ∑ j ∈ C, g j := by
  have e : (∑ i ∈ C, ∑ j ∈ C.erase i, g j) = ∑ i ∈ C, ((∑ j ∈ C, g j) - g i) :=
    sum_congr rfl fun _ hi => sum_erase_eq_sub hi
  rw [e, sum_sub_distrib, sum_const, nsmul_eq_mul, sub_mul, one_mul]

theorem deletion_sums (f : Finset (Fin k) → ℝ) (g : Fin k → ℝ) (C : Finset (Fin k)) (j : ℕ) :
    (∑ i ∈ C, g i * ∑ B ∈ (C.erase i).powersetCard j, f B) =
      ∑ B ∈ C.powersetCard j, (∑ i ∈ C \ B, g i) * f B := by
  have e (i : Fin k) :
      (C.erase i).powersetCard j = (C.powersetCard j).filter (i ∉ ·) := by
    ext B
    simp only [mem_powersetCard, subset_erase, mem_filter]
    tauto
  have e' (B : Finset (Fin k)) : C \ B = C.filter (· ∉ B) := by ext; simp
  simp_rw [e, e', sum_filter, mul_sum, sum_mul, mul_ite, ite_mul, mul_zero, zero_mul]
  rw [sum_comm]

theorem deletion_X (μ : Finset (Fin k) → ℝ) (g : Fin k → ℝ) (C : Finset (Fin k)) :
    (∑ i ∈ C, g i * X μ (C.erase i)) =
      ∑ j ∈ C, (∑ i ∈ C.erase j, g i) * (1 / μ {j}) := by
  simpa only [X, powersetCard_one, sum_map, Function.Embedding.coeFn_mk,
    sdiff_singleton_eq_erase] using deletion_sums (fun B => 1 / μ B) g C 1

private theorem card_le_recip {α : Type} (s : Finset α) (f : α → ℝ)
    (h : ∀ i ∈ s, 0 < f i ∧ f i ≤ 1) : (s.card : ℝ) ≤ ∑ i ∈ s, 1 / f i := by
  calc
    _ = ∑ _i ∈ s, (1 : ℝ) := by simp
    _ ≤ _ := sum_le_sum fun i hi => (le_div_iff₀ (h i hi).1).mpr (by simpa using (h i hi).2)

theorem X_ge (hμ : Admissible 2 μ) (C : Finset (Fin k)) : (C.card : ℝ) ≤ X μ C :=
  card_le_recip C (fun i => μ {i}) fun _ _ => hμ _ (singleton_nonempty _) (by simp)

theorem V_ge (hμ : Admissible 2 μ) (C : Finset (Fin k)) : q C.card ≤ V μ C := by
  rw [q, ← Nat.cast_choose_two, ← card_powersetCard]
  apply card_le_recip
  intro B hB
  have he := (mem_powersetCard.mp hB).2
  exact hμ B (card_pos.mp (by omega)) he.le

theorem Y_ge (hμ : Admissible 2 μ) (C : Finset (Fin k)) : q C.card ≤ Y μ C := by
  rw [q, ← Nat.cast_choose_two, ← card_powersetCard]
  exact card_le_recip _ _ fun _ _ => ⟨P_pos hμ _, P_le_one hμ _⟩

theorem factors_two (C : Finset (Fin k)) :
    factors 2 C = C.powersetCard 1 ∪ C.powersetCard 2 := by
  ext B
  simp only [mem_factors, mem_union, mem_powersetCard, ← card_pos]
  by_cases h : B ⊆ C <;> simp only [h, true_and, false_and, or_self]
  omega

theorem layers_disjoint (C : Finset (Fin k)) :
    Disjoint (C.powersetCard 1) (C.powersetCard 2) := by
  refine disjoint_left.mpr fun B h₁ h₂ => ?_
  have h := (mem_powersetCard.mp h₁).2.symm.trans (mem_powersetCard.mp h₂).2
  omega

theorem P_two (μ : Finset (Fin k) → ℝ) (C : Finset (Fin k)) :
    P 2 μ C = (∏ i ∈ C, μ {i}) * ∏ B ∈ C.powersetCard 2, μ B := by
  rw [P, factors_two, prod_union (layers_disjoint C), powersetCard_one, prod_map]
  rfl

@[simp] theorem P_singleton (μ : Finset (Fin k) → ℝ) (i : Fin k) :
    P 2 μ {i} = μ {i} := by
  have he : powersetCard 2 {i} = ∅ := by
    rw [← card_eq_zero, card_powersetCard, card_singleton]
    decide
  simp [P_two, he]

theorem P_pair (μ : Finset (Fin k) → ℝ) (h : B.card = 2) :
    P 2 μ B = (∏ i ∈ B, μ {i}) * μ B := by
  have he : B.powersetCard 2 = {B} := by
    rw [← h, powersetCard_self]
  simp [P_two, he]

theorem W_zero {m : ℕ} (hm : 3 ≤ m) : W 2 m 0 = a m ^ 2 := by
  simp only [W, Nat.sub_zero, Nat.cast_choose_two, Nat.cast_sub (show 1 ≤ m by omega),
    Nat.cast_one, a]
  ring

theorem W_one {m : ℕ} (hm : 3 ≤ m) : W 2 m 1 = b m ^ 2 := by
  simp only [W, show 2-1 = (1:ℕ) by decide, Nat.choose_one_right,
    show m-1-1 = m-2 by omega, Nat.cast_sub (show 2 ≤ m by omega), Nat.cast_ofNat, b]

theorem W_two (m : ℕ) : W 2 m 2 = 1 := by simp [W]

theorem sum_indices_two (f : Finset (Fin k) → ℝ) (C : Finset (Fin k)) :
    ∑ B ∈ indices 2 C, f B = f ∅ + (∑ i ∈ C, f {i}) + ∑ B ∈ C.powersetCard 2, f B := by
  rw [← add_sum_erase (indices 2 C) f (show ∅ ∈ indices 2 C by simp), ← factors,
    factors_two, sum_union (layers_disjoint C), powersetCard_one, sum_map, add_assoc]
  rfl

theorem value_printed (h : 3 ≤ C.card) (μ : Finset (Fin k) → ℝ) (r : ℝ) :
    value (.printed r) 2 μ C =
      P 2 μ C * (a C.card ^ 2 + r * b C.card ^ 2 * X μ C + r * V μ C) := by
  rw [value, sum_indices_two, X, V, mul_add, mul_add]
  simp only [card_empty, W_zero h, coef_empty, mul_one, card_singleton, W_one h, mul_sum]
  refine congrArg₂ (· + ·) (congrArg₂ (· + ·) (mul_comm _ _) ?_) ?_
  · refine sum_congr rfl fun i _ => ?_
    simp only [coef, singleton_ne_empty, ↓reduceIte]
    ring
  · refine sum_congr rfl fun B hB => ?_
    have he := (mem_powersetCard.mp hB).2
    have hn : B ≠ ∅ := (card_pos.mp (by omega)).ne_empty
    rw [he, W_two, coef, ite_eq_right hn]
    ring

theorem value_ratio (h : 3 ≤ C.card) (μ : Finset (Fin k) → ℝ) :
    value .ratio 2 μ C =
      P 2 μ C * (a C.card ^ 2 + b C.card ^ 2 * X μ C + Y μ C) := by
  rw [value, sum_indices_two, X, Y, mul_add, mul_add]
  simp only [card_empty, W_zero h, coef_empty, mul_one, card_singleton, W_one h, mul_sum]
  refine congrArg₂ (· + ·) (congrArg₂ (· + ·) (mul_comm _ _) ?_) ?_
  · refine sum_congr rfl fun i _ => ?_
    rw [coef, P_singleton]
    ring
  · refine sum_congr rfl fun B hB => ?_
    rw [(mem_powersetCard.mp hB).2, W_two, coef, one_mul]

end Kahle
