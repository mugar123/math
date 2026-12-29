import Conjectures.Kahle.Basic
import Conjectures.Kahle.BlocksDecay

/-! A common cutoff for all three systems and every positive interaction order.

We take blocks of size `d + 2` so that even the empty-index summand alone
gives a contraction. This makes the cutoff uniform in the intercept. -/

namespace Kahle
open Finset

variable {k d : ℕ} {μ : Finset (Fin k) → ℝ} {C D B : Finset (Fin k)} {f : Form}

/-- Bounding the full product by the product over any subfamily of factors. -/
private theorem P_le_partial (hμ : Admissible d μ)
    {s : Finset (Finset (Fin k))} (hs : s ⊆ factors d C) :
    P d μ C ≤ ∏ A ∈ s, μ A := by
  exact prod_le_prod_of_subset_of_le_one₀ hs (fun _ h => (factor_bounds hμ h).1.le)
    (fun _ h _ => (factor_bounds hμ h).2)

/-- Two disjoint vertex sets have disjoint families of nonempty factors.
Factors meeting both parts can only decrease the product. -/
private theorem P_split (hμ : Admissible d μ) (hD : D ⊆ C) :
    P d μ C ≤ P d μ (C \ D) * P d μ D := by
  have hd : Disjoint (factors d (C \ D)) (factors d D) := by
    refine disjoint_left.mpr ?_
    intro A h₁ h₂
    obtain ⟨hA, ⟨i, hi⟩, _⟩ := mem_factors.mp h₁
    exact (mem_sdiff.mp (hA hi)).2 ((mem_factors.mp h₂).1 hi)
  unfold P
  rw [← prod_union hd]
  apply P_le_partial hμ
  intro A hA
  rcases mem_union.mp hA with h | h
  · obtain ⟨h, ha, hc⟩ := mem_factors.mp h
    exact mem_factors.mpr ⟨h.trans sdiff_subset, ha, hc⟩
  · obtain ⟨h, ha, hc⟩ := mem_factors.mp h
    exact mem_factors.mpr ⟨h.trans hD, ha, hc⟩

private theorem coef_le_reciprocal (hf : f.Valid) (hμ : Admissible d μ)
    (hB : B.card ≤ d) : coef f d μ B ≤ 1 / P d μ B := by
  cases f with
  | ratio => exact le_rfl
  | printed r =>
    by_cases h : B = ∅
    · simp [h]
    have hn := nonempty_iff_ne_empty.mpr h
    have hp : P d μ B ≤ μ B := by
      have hsub : {B} ⊆ factors d B :=
        singleton_subset_iff.mpr (mem_factors.mpr ⟨Subset.rfl, hn, hB⟩)
      simpa using P_le_partial hμ hsub
    have hr : r ≤ 1 := (show 0 < r ∧ r ≤ 1 from hf).2
    rw [coef, ite_eq_right h]
    exact (div_le_div_of_nonneg_right hr (hμ B hn hB).1.le).trans
      (one_div_le_one_div_of_le (P_pos hμ B) hp)

/-- All factors supported outside the summation index survive cancellation. -/
theorem index_product_le (hf : f.Valid) (hμ : Admissible d μ) (hB : B ∈ indices d C) :
    P d μ C * coef f d μ B ≤ P d μ (C \ B) := by
  obtain ⟨hs, hc⟩ := mem_indices.mp hB
  calc
    _ ≤ P d μ C * (1 / P d μ B) :=
      mul_le_mul_of_nonneg_left (coef_le_reciprocal hf hμ hc) (P_pos hμ C).le
    _ = P d μ C / P d μ B := by rw [← mul_div_assoc, mul_one]
    _ ≤ P d μ (C \ B) := (div_le_iff₀ (P_pos hμ B)).mpr (P_split hμ hs)

/-- At size `d + 2` the empty summand has weight `(d + 1)^2`, at least four. -/
theorem block_quarter (hd : 1 ≤ d) (hf : f.Valid) (hμ : Admissible d μ)
    (hD : D.card = d + 2) (h : value f d μ D ≤ 1) : P d μ D ≤ 1 / 4 := by
  have he : (∅ : Finset (Fin k)) ∈ indices d D := by simp
  have hterm : W d D.card (∅ : Finset (Fin k)).card * P d μ D * coef f d μ ∅ ≤ 1 := by
    refine le_trans (single_le_sum (f := fun B =>
      W d D.card B.card * P d μ D * coef f d μ B) ?_ he) h
    intro B hB
    exact mul_nonneg (mul_nonneg (sq_nonneg _) (P_pos hμ D).le)
      (coef_pos hf hμ (mem_indices.mp hB).2).le
  rw [coef_empty, mul_one, card_empty, W, hD, Nat.sub_zero, Nat.sub_zero,
      show d + 2 - 1 = d + 1 by omega, Nat.choose_succ_self_right] at hterm
  have h2 : (2 : ℝ) ≤ ↑(d + 1) := by exact_mod_cast (show 2 ≤ d + 1 by omega)
  have h4 : (4 : ℝ) ≤ (↑(d + 1) : ℝ)^2 := by nlinarith
  linarith [mul_le_mul_of_nonneg_right h4 (P_pos hμ D).le]

/-- Pack whole blocks one by one. The recursive call uses the set difference,
so no chosen vertex or nonempty factor can occur in two blocks. -/
private theorem pack_blocks (hμ : Admissible d μ)
    (hblock : ∀ D ⊆ C, D.card = d + 2 → P d μ D ≤ 1 / 4)
    {n : ℕ} (hD : D ⊆ C) (hn : n * (d + 2) ≤ D.card) :
    P d μ D ≤ (1 / 4 : ℝ) ^ n := by
  induction n generalizing D with
  | zero => simpa using P_le_one hμ D
  | succ n ih =>
    rw [Nat.succ_mul] at hn
    obtain ⟨T, ht, hc⟩ := exists_subset_card_eq (show d + 2 ≤ D.card by omega)
    have hrem : n * (d + 2) ≤ (D \ T).card := by
      rw [card_sdiff_of_subset ht, hc]
      omega
    rw [pow_succ]
    exact (P_split hμ ht).trans (mul_le_mul (ih (sdiff_subset.trans hD) hrem)
      (hblock T (ht.trans hD) hc) (P_pos hμ T).le (by positivity))

/-- Group the weights by the size of the summation index. -/
theorem sum_weights_le (hm : d < C.card) :
    (∑ B ∈ indices d C, W d C.card B.card) ≤
      ((d : ℝ) + 1) * (C.card : ℝ) ^ (2 * d) := by
  have hmapping : ∀ B ∈ indices d C, B.card ∈ range (d + 1) :=
    fun B hB => mem_range.mpr (Nat.lt_succ_of_le (mem_indices.mp hB).2)
  rw [← sum_fiberwise_of_maps_to' (g := Finset.card) hmapping (W d C.card)]
  calc
    _ ≤ ∑ _j ∈ range (d + 1), (C.card : ℝ) ^ (2 * d) := by
      refine sum_le_sum ?_
      intro j hj
      have hj' := Nat.le_of_lt_succ (mem_range.mp hj)
      have hset : (indices d C).filter (fun B => B.card = j) = C.powersetCard j := by
        ext B
        simp only [mem_filter, mem_indices, mem_powersetCard]
        exact ⟨fun h => ⟨h.1.1, h.2⟩, fun h => ⟨⟨h.1, h.2 ▸ hj'⟩, h.2⟩⟩
      rw [hset, sum_const, card_powersetCard, nsmul_eq_mul]
      exact layer_weight_le hm hj'
    _ = _ := by simp

/-- Uniform block estimate, valid for arbitrary (not necessarily symmetric)
admissible parameters. It needs only the constraints on blocks in `C`. -/
theorem blocks_bound (hd : 1 ≤ d) (hf : f.Valid) (hμ : Admissible d μ)
    (hm : d < C.card)
    (hblock : ∀ D ⊆ C, D.card = d + 2 → value f d μ D ≤ 1) :
    value f d μ C ≤ ((d : ℝ) + 1) * (C.card : ℝ) ^ (2 * d) *
      (1 / 4 : ℝ) ^ ((C.card - d) / (d + 2)) := by
  let n := (C.card - d) / (d + 2)
  have hs : ∀ D ⊆ C, D.card = d + 2 → P d μ D ≤ 1 / 4 :=
    fun D hD hc => block_quarter hd hf hμ hc (hblock D hD hc)
  calc
    _ ≤ ∑ B ∈ indices d C, W d C.card B.card * (1 / 4 : ℝ) ^ n := by
      apply sum_le_sum
      intro B hB
      obtain ⟨hb, hc⟩ := mem_indices.mp hB
      have hn : n * (d + 2) ≤ (C \ B).card := by
        rw [card_sdiff_of_subset hb]
        exact (Nat.div_mul_le_self (C.card - d) (d + 2)).trans (Nat.sub_le_sub_left hc _)
      rw [mul_assoc]
      exact mul_le_mul_of_nonneg_left
        ((index_product_le hf hμ hB).trans (pack_blocks hμ hs sdiff_subset hn)) (sq_nonneg _)
    _ = (∑ B ∈ indices d C, W d C.card B.card) * (1 / 4 : ℝ) ^ n := by rw [sum_mul]
    _ ≤ _ := mul_le_mul_of_nonneg_right (sum_weights_le hm) (by positivity)

/-- One finite cutoff for all numbers of predictors, parameter assignments,
and all valid forms, including every allowed literal intercept. -/
theorem uniform_finite (hd : 1 ≤ d) :
    ∃ c : ℕ, d + 2 ≤ c ∧ ∀ f : Form, f.Valid → Sufficient f d c := by
  obtain ⟨c, hc, htail⟩ := blocks_decay d
  refine ⟨c, hc, ?_⟩
  intro f hf k _ μ hμ hsmall C hm
  by_cases h : C.card ≤ c
  · exact hsmall C hm h
  · apply le_trans _ (htail C.card (lt_of_not_ge h))
    exact blocks_bound hd hf hμ hm fun D _ hD => hsmall D (by omega) (by omega)

end Kahle
