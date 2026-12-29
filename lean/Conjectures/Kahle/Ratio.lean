import Conjectures.Kahle.Deletion

/-! The ratio criterion at order two. Every triple constraint gives both a
lower bound on the sum of the three ambient deletion ratios and a bound on
the contribution of the three opposite pairs. Repeated deletion counts the
incidences inside larger sets without requiring an order on the vertices. -/

namespace Kahle
open Finset
noncomputable section

variable {k : ℕ} {μ : Finset (Fin k) → ℝ} {C U T : Finset (Fin k)}

namespace Ratio

/-- Sum of the three terms on the right of the pair estimate, with the
multiplicities of the empty set, each vertex and each pair among triples. -/
def bound (m x y : ℝ) : ℝ :=
  3 * (m * (m - 1) * (m - 2) / 6 + (m - 1) * (m - 2) / 2 * x + (m - 2) * y)

/-- The coefficient comparison, including the two small cases where the
constant coefficient on its own would give the wrong sign. -/
private theorem comparison {m x y : ℝ} (hm : 4 ≤ m) (hx : m ≤ x)
    (hy : m * (m - 1) / 2 ≤ y) :
    m * (((m - 1) * (m - 2) / 2)^2 + (m - 2)^2 * x + y) <
    ((m - 2) * (m - 3) / 2)^2 * (3 * m) +
      (m - 3)^2 * (3 * (m - 1) * x) + bound m x y := by
  let t := m - 4
  let u := x - m
  let v := y - m * (m - 1) / 2
  have ht : 0 ≤ t := sub_nonneg.mpr hm
  have hu : 0 ≤ u := sub_nonneg.mpr hx
  have hv : 0 ≤ v := sub_nonneg.mpr hy
  rw [← sub_pos]
  calc
    0 < t^5 / 2 + 6 * t^4 + 53 * t^3 / 2 + 51 * t^2 + 38 * t + 8
          + (2 * t^3 + 17 * t^2 / 2 + 17 * t / 2 + 2) * u
          + (2 * t + 2) * v := by positivity
    _ = _ := by unfold bound t u v; ring

/-- A bound on triples propagates to all larger sets if both sides count
the same number of times in the sum over deletions. -/
private theorem propagate (f g : Finset (Fin k) → ℝ) (r : ℝ) (hr : r ≤ 3)
    (base : ∀ T ⊆ C, T.card = 3 → f T ≤ g T)
    (hf : ∀ D, 4 ≤ D.card → (∑ i ∈ D, f (D.erase i)) = ((D.card : ℝ) - r) * f D)
    (hg : ∀ D, 4 ≤ D.card → (∑ i ∈ D, g (D.erase i)) = ((D.card : ℝ) - r) * g D)
    (hU : U ⊆ C) (h : 3 ≤ U.card) : f U ≤ g U := by
  induction U using Finset.strongInductionOn with
  | _ D ih =>
    by_cases h3 : D.card = 3
    · exact base D hU h3
    have h4 : 4 ≤ D.card := by omega
    have hd : (4 : ℝ) ≤ D.card := by exact_mod_cast h4
    apply le_of_mul_le_mul_left _ (show 0 < (D.card : ℝ) - r by linarith)
    rw [← hf D h4, ← hg D h4]
    exact sum_le_sum fun i hi => ih _ (erase_ssubset hi) ((erase_subset i D).trans hU)
      (by rw [card_erase_of_mem hi]; omega)

/-- On a triple the three pair indices are precisely the vertex deletions. -/
private theorem triple_pairs (h : T.card = 3) (f : Finset (Fin k) → ℝ) :
    (∑ i ∈ T, f (T.erase i)) = ∑ B ∈ T.powersetCard 2, f B := by
  refine sum_bij (fun i _ => T.erase i) ?_ ?_ ?_ (fun _ _ => rfl)
  · intro i hi
    exact mem_powersetCard.mpr ⟨erase_subset i T, by rw [card_erase_of_mem hi, h]⟩
  · intro i hi j _ he
    exact (T.erase_inj hi).mp he
  · intro B hB
    obtain ⟨hb, h2⟩ := mem_powersetCard.mp hB
    have hc : (T \ B).card = 1 := by rw [card_sdiff_of_subset hb, h, h2]
    obtain ⟨i, hi⟩ := card_pos.mp (show 0 < (T \ B).card by omega)
    obtain ⟨hit, hib⟩ := mem_sdiff.mp hi
    refine ⟨i, hit, Eq.symm (eq_of_subset_of_card_le ?_ ?_)⟩
    · exact subset_erase.mpr ⟨hb, hib⟩
    · rw [card_erase_of_mem hit, h, h2]

/-- The order of erasing the two distinct vertices can be exchanged. -/
private theorem swap_erasures (D : Finset (Fin k)) (z : Fin k → ℝ)
    (f : Finset (Fin k) → ℝ) :
    (∑ j ∈ D, ∑ i ∈ D.erase j, z i * f ((D.erase j).erase i)) =
    ∑ i ∈ D, z i * ∑ j ∈ D.erase i, f ((D.erase i).erase j) := by
  have hd : ∀ j i, j ∈ D ∧ i ∈ D.erase j ↔ j ∈ D.erase i ∧ i ∈ D := by
    intro j i
    simp only [mem_erase]
    grind
  rw [sum_comm' hd]
  refine sum_congr rfl fun i _ => ?_
  rw [mul_sum]
  exact sum_congr rfl fun j _ => by rw [erase_right_comm]

private theorem sum_X (μ : Finset (Fin k) → ℝ) (D : Finset (Fin k)) :
    (∑ i ∈ D, X μ (D.erase i)) = ((D.card : ℝ) - 1) * X μ D :=
  Kahle.sum_erase (fun i => 1 / μ {i}) D

private theorem sum_Y (μ : Finset (Fin k) → ℝ) (D : Finset (Fin k)) :
    (∑ i ∈ D, Y μ (D.erase i)) = ((D.card : ℝ) - 2) * Y μ D := by
  have hs := deletion_sums (fun B => 1 / P 2 μ B) (fun _ => 1) D 2
  simp only [one_mul, sum_const, nsmul_eq_mul, mul_one] at hs
  unfold Y
  rw [hs, mul_sum]
  refine sum_congr rfl fun B hB => ?_
  obtain ⟨hb, h2⟩ := mem_powersetCard.mp hB
  rw [card_sdiff_of_subset hb, Nat.cast_sub (card_le_card hb), h2, Nat.cast_ofNat]

/-- Every triple on the right of the pair estimate survives exactly
`card D - 3` deletions. -/
private theorem sum_bound (μ : Finset (Fin k) → ℝ) (D : Finset (Fin k)) (h : 4 ≤ D.card) :
    (∑ i ∈ D, bound (D.erase i).card (X μ (D.erase i)) (Y μ (D.erase i))) =
      ((D.card : ℝ) - 3) * bound D.card (X μ D) (Y μ D) := by
  calc
    _ = ∑ i ∈ D, bound (D.card - 1 : ℝ) (X μ (D.erase i)) (Y μ (D.erase i)) := by
      refine sum_congr rfl fun i hi => ?_
      rw [card_erase_of_mem hi, Nat.cast_sub (by omega), Nat.cast_one]
    _ = _ := by
      unfold bound
      simp only [← mul_sum, sum_add_distrib, sum_const, nsmul_eq_mul, sum_X, sum_Y]
      ring

/-- A deleted vertex together with a pair in its complement also uses
exactly three indices. Here z is fixed independently of the erasures. -/
private theorem sum_pairs (μ : Finset (Fin k) → ℝ) (z : Fin k → ℝ)
    (D : Finset (Fin k)) (h : 4 ≤ D.card) :
    (∑ j ∈ D, ∑ i ∈ D.erase j, z i * Y μ ((D.erase j).erase i)) =
      ((D.card : ℝ) - 3) * ∑ i ∈ D, z i * Y μ (D.erase i) := by
  rw [swap_erasures D z (Y μ), mul_sum]
  refine sum_congr rfl fun i hi => ?_
  rw [sum_Y, card_erase_of_mem hi, Nat.cast_sub (by omega), Nat.cast_one]
  ring

/-- The order-two inequality on a triple after dividing by its product. -/
private theorem triple_value (hμ : Admissible 2 μ) (h : T.card = 3)
    (ht : value .ratio 2 μ T ≤ 1) : 1 + X μ T + Y μ T ≤ 1 / P 2 μ T := by
  rw [value_ratio h.ge μ, h] at ht
  norm_num [a, b] at ht
  rw [le_div_iff₀ (P_pos hμ T), mul_comm]
  exact ht

/-- The sum of the three reciprocal deletion ratios on a triple is bounded
by its pair contribution. -/
private theorem triple_recip (hμ : Admissible 2 μ) (hT : T ⊆ C) (h : T.card = 3)
    (ht : value .ratio 2 μ T ≤ 1) : (∑ i ∈ T, 1 / Z μ C i) ≤ 1 := by
  calc
    _ ≤ ∑ i ∈ T, P 2 μ T * (1 / P 2 μ (T.erase i)) := by
      refine sum_le_sum fun i _ => ?_
      calc
        _ ≤ 1 / Z μ T i := one_div_le_one_div_of_le (Z_pos hμ T i) (Z_mono hμ hT i)
        _ = _ := by rw [Z, one_div, inv_div, one_div, div_eq_mul_inv]
    _ = P 2 μ T * Y μ T := by
      rw [← mul_sum, triple_pairs h (fun B => 1 / P 2 μ B)]
      rfl
    _ ≤ 1 := by
      have hy : Y μ T ≤ 1 / P 2 μ T := by
        have hx := X_ge hμ T
        rw [h] at hx
        have ht' := triple_value hμ h ht
        push_cast at hx
        linarith
      exact (le_div_iff₀' (P_pos hμ T)).mp hy

/-- The tangent estimate z ≥ 6 − 9/z, summed over the three vertices,
gives the needed arithmetic / harmonic mean comparison. -/
private theorem triple_z (hμ : Admissible 2 μ) (hT : T ⊆ C) (h : T.card = 3)
    (ht : value .ratio 2 μ T ≤ 1) : 3 * (T.card : ℝ) ≤ ∑ i ∈ T, Z μ C i := by
  have hz : (∑ i ∈ T, (6 - 9 * (1 / Z μ C i))) ≤ ∑ i ∈ T, Z μ C i := by
    refine sum_le_sum fun i _ => ?_
    have hp := Z_pos hμ C i
    field_simp
    nlinarith [sq_nonneg (Z μ C i - 3)]
  have hs := triple_recip hμ hT h ht
  rw [sum_sub_distrib, sum_const, nsmul_eq_mul, ← mul_sum, h] at hz
  rw [h]
  push_cast at hz ⊢
  linarith

/-- The product of the deletion ratio at i with the reciprocal weight of
the opposite pair dominates the entire reciprocal product on the triple. -/
private theorem triple_pair_bound (hμ : Admissible 2 μ) (hT : T ⊆ C) (h : T.card = 3)
    (ht : value .ratio 2 μ T ≤ 1) :
    bound T.card (X μ T) (Y μ T) ≤ ∑ i ∈ T, Z μ C i * Y μ (T.erase i) := by
  calc
    _ = ∑ _i ∈ T, (1 + X μ T + Y μ T) := by
      rw [sum_const, nsmul_eq_mul, h]
      norm_num [bound]
    _ ≤ _ := by
      refine sum_le_sum fun i hi => ?_
      have hc : (T.erase i).card = 2 := by rw [card_erase_of_mem hi, h]
      have hy : Y μ (T.erase i) = 1 / P 2 μ (T.erase i) := by
        unfold Y
        rw [← hc, powersetCard_self, sum_singleton]
      rw [hy]
      calc
        _ ≤ 1 / P 2 μ T := triple_value hμ h ht
        _ = Z μ T i * (1 / P 2 μ (T.erase i)) := by
          have hp := P_pos hμ (T.erase i)
          have hp' := P_pos hμ T
          unfold Z
          field_simp
        _ ≤ _ := mul_le_mul_of_nonneg_right (Z_mono hμ hT i)
          (one_div_pos.mpr (P_pos hμ _)).le

private theorem z_estimate (hμ : Admissible 2 μ)
    (ht : ∀ T ⊆ C, T.card = 3 → value .ratio 2 μ T ≤ 1) (hU : U ⊆ C) (h : 3 ≤ U.card) :
    3 * (U.card : ℝ) ≤ ∑ i ∈ U, Z μ C i := by
  refine propagate (fun D => 3 * (D.card : ℝ)) (fun D => ∑ i ∈ D, Z μ C i)
    1 (by norm_num) (fun T hs he => triple_z hμ hs he (ht T hs he)) ?_
    (fun D _ => Kahle.sum_erase (Z μ C) D) hU h
  intro D hD
  calc
    _ = ∑ _i ∈ D, 3 * ((D.card : ℝ) - 1) := by
      refine sum_congr rfl fun i hi => ?_
      rw [card_erase_of_mem hi, Nat.cast_sub (by omega), Nat.cast_one]
    _ = _ := by rw [sum_const, nsmul_eq_mul]; ring

private theorem x_estimate (hμ : Admissible 2 μ)
    (ht : ∀ T ⊆ C, T.card = 3 → value .ratio 2 μ T ≤ 1) (hC : 4 ≤ C.card) :
    3 * ((C.card : ℝ) - 1) * X μ C ≤ ∑ i ∈ C, Z μ C i * X μ (C.erase i) := by
  rw [deletion_X, X, mul_sum]
  refine sum_le_sum fun i hi => ?_
  have hd : 3 ≤ (C.erase i).card := by rw [card_erase_of_mem hi]; omega
  have hz := z_estimate hμ ht (erase_subset i C) hd
  rw [card_erase_of_mem hi, Nat.cast_sub (by omega), Nat.cast_one] at hz
  exact mul_le_mul_of_nonneg_right hz
    (one_div_pos.mpr (hμ {i} (singleton_nonempty i) (by simp)).1).le

private theorem y_estimate (hμ : Admissible 2 μ)
    (ht : ∀ T ⊆ C, T.card = 3 → value .ratio 2 μ T ≤ 1) (hC : 3 ≤ C.card) :
    bound C.card (X μ C) (Y μ C) ≤ ∑ i ∈ C, Z μ C i * Y μ (C.erase i) :=
  propagate (fun D => bound D.card (X μ D) (Y μ D))
    (fun D => ∑ i ∈ D, Z μ C i * Y μ (D.erase i)) 3 le_rfl
    (fun T hs he => triple_pair_bound hμ hs he (ht T hs he)) (sum_bound μ)
    (sum_pairs μ (Z μ C)) (Subset.refl C) hC

private theorem summed_value (hμ : Admissible 2 μ) (hC : 4 ≤ C.card) :
    (∑ i ∈ C, value .ratio 2 μ (C.erase i)) =
    P 2 μ C * (a (C.card - 1)^2 * (∑ i ∈ C, Z μ C i) +
      b (C.card - 1)^2 * (∑ i ∈ C, Z μ C i * X μ (C.erase i)) +
      ∑ i ∈ C, Z μ C i * Y μ (C.erase i)) := by
  rw [mul_sum, mul_sum, ← sum_add_distrib, ← sum_add_distrib, mul_sum]
  refine sum_congr rfl fun i hi => ?_
  have hd : 3 ≤ (C.erase i).card := by rw [card_erase_of_mem hi]; omega
  have hp := P_pos hμ C
  rw [value_ratio hd μ, card_erase_of_mem hi, Z]
  field_simp

end Ratio

/-- Under the triple constraints every larger ratio expression is strictly
less than the mean of its one-point deletions. -/
theorem ratio_deletion (hμ : Admissible 2 μ)
    (ht : ∀ T ⊆ C, T.card = 3 → value .ratio 2 μ T ≤ 1) (hC : 4 ≤ C.card) :
    (C.card : ℝ) * value .ratio 2 μ C < ∑ i ∈ C, value .ratio 2 μ (C.erase i) := by
  have h3 : 3 ≤ C.card := by omega
  have hz := Ratio.z_estimate hμ ht (Subset.refl C) h3
  have hx := Ratio.x_estimate hμ ht hC
  have hy := Ratio.y_estimate hμ ht h3
  rw [Ratio.summed_value hμ hC, value_ratio h3 μ, mul_left_comm]
  apply mul_lt_mul_of_pos_left _ (P_pos hμ C)
  refine lt_of_lt_of_le ?_ (add_le_add (add_le_add
    (mul_le_mul_of_nonneg_left hz (sq_nonneg _))
    (mul_le_mul_of_nonneg_left hx (sq_nonneg _))) hy)
  have he := Ratio.comparison (show (4 : ℝ) ≤ C.card by exact_mod_cast hC)
    (X_ge hμ C) (Y_ge hμ C)
  unfold a b
  rw [Nat.cast_sub (by omega), Nat.cast_one, show (C.card : ℝ) - 1 - 1 =
    (C.card : ℝ) - 2 by ring, show (C.card : ℝ) - 1 - 2 = (C.card : ℝ) - 3 by ring]
  exact he

/-- All larger constraints are strict, even when some parameters equal one
and some triple constraints hold with equality. -/
theorem ratio_strict (hμ : Admissible 2 μ)
    (ht : ∀ T ⊆ C, T.card = 3 → value .ratio 2 μ T ≤ 1) (hC : 4 ≤ C.card) :
    value .ratio 2 μ C < 1 := by
  induction C using Finset.strongInductionOn with
  | _ D ih =>
    have hd : 0 < (D.card : ℝ) := by exact_mod_cast (show 0 < D.card by omega)
    apply (mul_lt_mul_iff_right₀ hd).mp
    refine lt_of_lt_of_le (ratio_deletion hμ ht hC) ?_
    have hs : (∑ i ∈ D, value .ratio 2 μ (D.erase i)) ≤ ∑ _i ∈ D, (1 : ℝ) := by
      refine sum_le_sum fun i hi => ?_
      by_cases h3 : (D.erase i).card = 3
      · exact ht _ (erase_subset i D) h3
      · refine (ih _ (erase_ssubset hi) (fun T hs => ht T (hs.trans (erase_subset i D))) ?_).le
        rw [card_erase_of_mem hi] at h3 ⊢
        omega
    simpa using hs

/-- At interaction order two all intensity-ratio constraints follow from
the triple constraints, uniformly in the number of predictors. -/
theorem ratio_upper : Sufficient .ratio 2 3 := by
  intro k _ μ hμ ht C hC
  by_cases h : C.card ≤ 3
  · exact ht C hC h
  · exact (ratio_strict hμ (fun T _ he => ht T (by omega) he.le) (by omega)).le

end
end Kahle
