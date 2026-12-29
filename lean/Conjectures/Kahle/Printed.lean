import Conjectures.Kahle.Constants
import Conjectures.Kahle.Deletion
import Conjectures.Kahle.PrintedBounds

/-!
Sharp upper bounds for the printed order-two constraints. The per-vertex
ratios throughout the argument belong to the same ambient set C, including
when AM–GM or averaging is applied to a subset of C.
-/

namespace Kahle
open Finset

namespace Printed

variable {k t c : ℕ} {μ : Finset (Fin k) → ℝ} {C D : Finset (Fin k)} {h r : ℝ}

/-- The size-t tests and AM–GM give a mean at least h on every size-t
subset. Averaging the bounds on the deletions proves the same statement on
every larger subset. Each vertex occurs in exactly one fewer summand than
the number of vertices. -/
theorem mean (hμ : Admissible 2 μ) (hr : 0 ≤ r) (ht : 3 ≤ t) (hh : 0 ≤ h)
    (hpow : h ^ t ≤ a t ^ 2 + r * b t ^ 2 * t + r * q t)
    (htest : ∀ B ⊆ C, B.card = t → value (.printed r) 2 μ B ≤ 1)
    (hD : D ⊆ C) (hcard : t ≤ D.card) :
    (D.card : ℝ) * h ≤ ∑ i ∈ D, Z μ C i := by
  induction D using Finset.strongInductionOn with
  | _ D ih =>
    by_cases he : D.card = t
    · have hv := htest D hD he
      rw [value_printed (ht.trans hcard)] at hv
      apply sum_of_prod (by omega) (fun i _ => (Z_pos hμ C i).le) hh
      refine le_trans ?_ (Z_prod hμ hD)
      rw [← he] at hpow
      refine hpow.trans (le_trans ?_ ((le_div_iff₀' (P_pos hμ D)).mpr hv))
      exact add_le_add
        (add_le_add le_rfl (mul_le_mul_of_nonneg_left (X_ge hμ D) (by positivity)))
        (mul_le_mul_of_nonneg_left (V_ge hμ D) hr)
    have hpos : (1 : ℝ) < D.card := by exact_mod_cast show 1 < D.card by omega
    apply le_of_mul_le_mul_left _ (sub_pos.mpr hpos)
    rw [← Kahle.sum_erase]
    calc
      _ = ∑ _i ∈ D, (((D.card : ℝ) - 1) * h) := by
        rw [sum_const, nsmul_eq_mul]
        ring
      _ ≤ _ := by
        refine sum_le_sum fun i hi => ?_
        have hdel := ih _ (erase_ssubset hi) ((erase_subset i D).trans hD)
          (by rw [card_erase_of_mem hi]; omega)
        rwa [card_erase_of_mem hi, Nat.cast_sub (show 1 ≤ D.card by omega), Nat.cast_one] at hdel

/-- Expand the sum of the deletion values, keeping the three kinds of
indices separate. -/
theorem sum_values (hμ : Admissible 2 μ) (hm : 4 ≤ C.card) (r : ℝ) :
    (∑ i ∈ C, value (.printed r) 2 μ (C.erase i)) =
    P 2 μ C *
      (((((C.card : ℝ) - 2) * ((C.card : ℝ) - 3) / 2) ^ 2 * ∑ i ∈ C, Z μ C i) +
       r * ((C.card : ℝ) - 3) ^ 2 * (∑ i ∈ C, Z μ C i * X μ (C.erase i)) +
       r * (∑ i ∈ C, Z μ C i * V μ (C.erase i))) := by
  simp only [mul_sum, ← sum_add_distrib]
  refine sum_congr rfl fun i hi => ?_
  have hP : P 2 μ (C.erase i) = P 2 μ C * Z μ C i := by
    rw [Z, mul_div_cancel₀ _ (P_pos hμ C).ne']
  rw [value_printed (by rw [card_erase_of_mem hi]; omega), hP, card_erase_of_mem hi]
  simp only [a, b, Nat.cast_sub (show 1 ≤ C.card by omega), Nat.cast_one]
  ring

/-- A deletion leaves the singleton reciprocal unchanged unless it
removes its vertex. The relevant mean is over the complement of that vertex. -/
theorem singleton_sum (hμ : Admissible 2 μ) (hm : t + 1 ≤ C.card)
    (hmean : ∀ D ⊆ C, t ≤ D.card → (D.card : ℝ) * h ≤ ∑ i ∈ D, Z μ C i) :
    (((C.card : ℝ) - 1) * h) * X μ C ≤ ∑ i ∈ C, Z μ C i * X μ (C.erase i) := by
  rw [deletion_X, X, mul_sum]
  refine sum_le_sum fun j hj => ?_
  have hp := (hμ {j} (singleton_nonempty _) (by simp)).1
  apply mul_le_mul_of_nonneg_right _ (one_div_pos.mpr hp).le
  have he := hmean _ (erase_subset j C) (by rw [card_erase_of_mem hj]; omega)
  rwa [card_erase_of_mem hj, Nat.cast_sub (show 1 ≤ C.card by omega), Nat.cast_one] at he

/-- For a pair the relevant mean is over its complement. -/
theorem pair_sum (hμ : Admissible 2 μ) (hm : t + 2 ≤ C.card)
    (hmean : ∀ D ⊆ C, t ≤ D.card → (D.card : ℝ) * h ≤ ∑ i ∈ D, Z μ C i) :
    (((C.card : ℝ) - 2) * h) * V μ C ≤ ∑ i ∈ C, Z μ C i * V μ (C.erase i) := by
  unfold V
  rw [deletion_sums, mul_sum]
  refine sum_le_sum fun B hB => ?_
  obtain ⟨hb, h₂⟩ := mem_powersetCard.mp hB
  have hp := (hμ B (card_pos.mp (by omega)) h₂.le).1
  apply mul_le_mul_of_nonneg_right _ (one_div_pos.mpr hp).le
  have he := hmean (C \ B) sdiff_subset (by rw [card_sdiff_of_subset hb, h₂]; omega)
  rwa [card_sdiff_of_subset hb, h₂, Nat.cast_sub (show 2 ≤ C.card by omega), Nat.cast_ofNat] at he

/-- The deletion inequality for the two printed systems. -/
theorem deletion (hμ : Admissible 2 μ) (hr : 0 ≤ r) (ht : 3 ≤ t) (hm : t + 2 ≤ C.card)
    (hmean : ∀ D ⊆ C, t ≤ D.card → (D.card : ℝ) * h ≤ ∑ i ∈ D, Z μ C i)
    (hcmp : Comparison r h C.card) :
    (C.card : ℝ) * value (.printed r) 2 μ C ≤
      ∑ i ∈ C, value (.printed r) 2 μ (C.erase i) := by
  rw [value_printed (by omega), mul_left_comm _ (P 2 μ C), sum_values hμ (by omega)]
  apply mul_le_mul_of_nonneg_left _ (P_pos hμ C).le
  refine (hcmp _ _ (X_ge hμ C) (V_ge hμ C)).trans ?_
  exact add_le_add
    (add_le_add (mul_le_mul_of_nonneg_left (hmean C (Subset.refl C) (by omega)) (sq_nonneg _))
      (mul_le_mul_of_nonneg_left (singleton_sum hμ (by omega) hmean) (by positivity)))
    (mul_le_mul_of_nonneg_left (pair_sum hμ hm hmean) hr)

/-- Strong induction starts from the given tests. For every larger set,
the sum of its deletion values is bounded by the number of deletions. -/
theorem sufficient (hr : 0 ≤ r) (ht : 3 ≤ t) (htc : t + 1 ≤ c) (hh : 0 ≤ h)
    (hpow : h ^ t ≤ a t ^ 2 + r * b t ^ 2 * t + r * q t)
    (hcmp : ∀ m : ℕ, c < m → Comparison r h m) : Sufficient (.printed r) 2 c := by
  intro k _ μ hμ htest C hc
  have htTest : ∀ D : Finset (Fin k), D.card = t → value (.printed r) 2 μ D ≤ 1 :=
    fun D hD => htest D (by omega) (by omega)
  induction C using Finset.strongInductionOn with
  | _ C ih =>
    by_cases hsmall : C.card ≤ c
    · exact htest C hc hsmall
    have hc' : c < C.card := lt_of_not_ge hsmall
    have hpos : (0 : ℝ) < C.card := by exact_mod_cast show 0 < C.card by omega
    apply le_of_mul_le_mul_left _ hpos
    refine (deletion hμ hr ht (by omega)
      (fun _ => mean hμ hr ht hh hpow (fun B _ => htTest B)) (hcmp _ hc')).trans ?_
    rw [← nsmul_eq_mul]
    exact sum_le_card_nsmul _ _ _ fun i hi =>
      ih _ (erase_ssubset hi) (by rw [card_erase_of_mem hi]; omega)

end Printed

/-- With the intercept normalized to one, tests through size five suffice. -/
theorem normalized_upper : Sufficient (.printed 1) 2 5 := by
  refine Printed.sufficient (t := 4) (h := 7 / 3) zero_le_one
    (by decide) (by decide) (by norm_num) ?_ (fun _ hm => Printed.normalized hm)
  have he : a 4 ^ 2 + 1 * b 4 ^ 2 * (4 : ℕ) + 1 * q 4 = (KahleChecks.L 4 : ℝ) := by
    rw [KahleChecks.l4]
    norm_num [a, b, q]
  rw [he, div_pow, div_le_iff₀ (by norm_num)]
  exact_mod_cast KahleChecks.bound4.le

/-- Tests through size seven suffice uniformly in the printed intercept.
Only positivity of the intercept is needed in the upper-bound argument. -/
theorem literal_upper {r : ℝ} (hr : 0 < r) (_hr' : r < 1) : Sufficient (.printed r) 2 7 := by
  refine Printed.sufficient (t := 5) (h := 2) hr.le
    (by decide) (by decide) (by norm_num) ?_ (fun _ hm => Printed.literal hr hm)
  norm_num [a, b, q]
  linarith only [hr]

end Kahle
