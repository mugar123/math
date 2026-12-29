import Conjectures.Kahle.Printed

/-!
The variable-size estimate in the manuscript and the supplementary proof.
Here only the proper subsets of one ambient set need to satisfy the tests.
The bounds on the two means can be chosen independently.
-/
noncomputable section
namespace Kahle.Printed
open Finset
variable {k : ℕ} {μ : Finset (Fin k) → ℝ} {C : Finset (Fin k)} {h h' r : ℝ}

/-- Lower bound on the parenthesized factor of a size-t constraint.
For r = 1 this is L. Keeping just its square term works uniformly in r. -/
def M (r : ℝ) (t : ℕ) : ℝ := a t ^ 2 + r * b t ^ 2 * t + r * q t

private theorem local_mean {t : ℕ} (hμ : Admissible 2 μ) (hr : 0 ≤ r)
    (ht : 3 ≤ t) (htm : t < C.card)
    (hsub : ∀ D ⊂ C, 3 ≤ D.card → value (.printed r) 2 μ D ≤ 1)
    (hh : 0 ≤ h) (hpow : h ^ t ≤ M r t) :
    ∀ D ⊆ C, t ≤ D.card → (D.card : ℝ) * h ≤ ∑ i ∈ D, Z μ C i := by
  intro D hD hcard
  refine mean hμ hr ht hh hpow ?_ hD hcard
  intro B hB he
  refine hsub B ((ssubset_iff_of_subset hB).mpr ?_) (by omega)
  exact exists_mem_notMem_of_card_lt_card (by omega)

/-- Equation (3) with any certified lower bounds for the two roots.
The mean on one-point deletions also controls the constant term on C. -/
theorem estimate (hμ : Admissible 2 μ) (hr : 0 ≤ r) (hm : 6 ≤ C.card)
    (hsub : ∀ D ⊂ C, 3 ≤ D.card → value (.printed r) 2 μ D ≤ 1)
    (hh : 0 ≤ h) (hh' : 0 ≤ h')
    (hpow : h ^ (C.card - 1) ≤ M r (C.card - 1))
    (hpow' : h' ^ (C.card - 2) ≤ M r (C.card - 2)) :
    a (C.card - 1) ^ 2 * h +
      r * (((C.card : ℝ) - 1) / C.card) * b (C.card - 1) ^ 2 * h * X μ C +
      r * (((C.card : ℝ) - 2) / C.card) * h' * V μ C ≤
    (∑ i ∈ C, value (.printed r) 2 μ (C.erase i)) / (C.card * P 2 μ C) := by
  have h₁ := local_mean hμ hr (by omega) (by omega) hsub hh hpow
  have h₂ := local_mean hμ hr (by omega) (by omega) hsub hh' hpow'
  have hz := h₁ C (Subset.refl C) (by omega)
  have hx := singleton_sum hμ (by omega) h₁
  have hv := pair_sum hμ (by omega) h₂
  have hc : (0 : ℝ) < C.card := by exact_mod_cast show 0 < C.card by omega
  rw [le_div_iff₀' (mul_pos hc (P_pos hμ C)), mul_comm _ (P 2 μ C), mul_assoc,
    sum_values hμ (by omega)]
  apply mul_le_mul_of_nonneg_left _ (P_pos hμ C).le
  refine le_trans ?_ (add_le_add
    (add_le_add (mul_le_mul_of_nonneg_left hz (sq_nonneg _))
      (mul_le_mul_of_nonneg_left hx (by positivity)))
    (mul_le_mul_of_nonneg_left hv hr))
  apply le_of_eq
  simp only [a, b, Nat.cast_sub (show 1 ≤ C.card by omega), Nat.cast_one]
  field_simp
  ring

/-- The two choices of M in the supplementary proof. -/
def paperM (r : ℝ) (t : ℕ) : ℝ := if r = 1 then M 1 t else a t ^ 2

def scale (r : ℝ) (t : ℕ) : ℝ := paperM r t ^ ((t : ℝ)⁻¹)

theorem scale_bounds {t : ℕ} (hr : 0 ≤ r) (ht : 3 ≤ t) :
    0 ≤ scale r t ∧ scale r t ^ t ≤ M r t := by
  have ht' : (1 : ℝ) ≤ t := by exact_mod_cast show 1 ≤ t by omega
  have hq : 0 ≤ q t := by unfold q; have := sub_nonneg.mpr ht'; positivity
  have hM : 0 ≤ paperM r t ∧ paperM r t ≤ M r t := by
    unfold paperM M
    split
    · subst r
      exact ⟨by positivity, le_rfl⟩
    · exact ⟨sq_nonneg _, (le_add_of_nonneg_right (by positivity)).trans
        (le_add_of_nonneg_right (by positivity))⟩
  unfold scale
  rw [Real.rpow_inv_natCast_pow hM.1 (by omega)]
  exact ⟨Real.rpow_nonneg hM.1 _, hM.2⟩

/-- Equation (3) with the actual t-th roots used in the paper. -/
theorem estimate_roots (hμ : Admissible 2 μ) (hr : 0 ≤ r) (hm : 6 ≤ C.card)
    (hsub : ∀ D ⊂ C, 3 ≤ D.card → value (.printed r) 2 μ D ≤ 1) :
    a (C.card - 1) ^ 2 * scale r (C.card - 1) +
      r * (((C.card : ℝ) - 1) / C.card) * b (C.card - 1) ^ 2 *
        scale r (C.card - 1) * X μ C +
      r * (((C.card : ℝ) - 2) / C.card) * scale r (C.card - 2) * V μ C ≤
    (∑ i ∈ C, value (.printed r) 2 μ (C.erase i)) / (C.card * P 2 μ C) := by
  obtain ⟨h₁, hp₁⟩ := scale_bounds hr (show 3 ≤ C.card - 1 by omega)
  obtain ⟨h₂, hp₂⟩ := scale_bounds hr (show 3 ≤ C.card - 2 by omega)
  exact estimate hμ hr hm hsub h₁ h₂ hp₁ hp₂

private theorem deletion_of_estimate (hμ : Admissible 2 μ) (hm : 6 ≤ C.card)
    (hsub : ∀ D ⊂ C, 3 ≤ D.card → value (.printed r) 2 μ D ≤ 1)
    (hest : a C.card ^ 2 + r * b C.card ^ 2 * X μ C + r * V μ C ≤
      (∑ i ∈ C, value (.printed r) 2 μ (C.erase i)) / (C.card * P 2 μ C)) :
    value (.printed r) 2 μ C ≤ (∑ i ∈ C, value (.printed r) 2 μ (C.erase i)) / C.card ∧
      (∑ i ∈ C, value (.printed r) 2 μ (C.erase i)) / C.card ≤ 1 := by
  constructor
  · rw [← div_div] at hest
    rw [value_printed (by omega)]
    exact (le_div_iff₀' (P_pos hμ C)).mp hest
  · have hc : (0 : ℝ) < C.card := by exact_mod_cast show 0 < C.card by omega
    rw [div_le_iff₀' hc, ← nsmul_eq_mul]
    exact sum_le_card_nsmul _ _ _ fun i hi =>
      hsub _ (erase_ssubset hi) (by rw [card_erase_of_mem hi]; omega)

/-- Coefficientwise comparison (4). The singleton estimate uses the
difference between (m − 1)³ and m(m − 2)². -/
private theorem coefficients {m x v : ℝ} (hm : 6 ≤ m) (hr : 0 ≤ r)
    (hx : 0 ≤ x) (hv : 0 ≤ v)
    (ha : ((m - 1) / (m - 3)) ^ 2 ≤ h) (hp : m / (m - 2) ≤ h') :
    ((m - 1) * (m - 2) / 2) ^ 2 + r * (m - 2) ^ 2 * x + r * v ≤
    ((m - 2) * (m - 3) / 2) ^ 2 * h +
      r * ((m - 1) / m) * (m - 3) ^ 2 * h * x + r * ((m - 2) / m) * h' * v := by
  have hm₀ : 0 < m := by linarith
  have hm₁ : 0 < m - 1 := by linarith
  have hm₂ : 0 < m - 2 := by linarith
  have hm₃ : 0 < m - 3 := by linarith
  rw [div_pow, div_le_iff₀ (by positivity)] at ha
  rw [div_le_iff₀' hm₂] at hp
  have hu : m * (m - 2) ^ 2 ≤ (m - 1) ^ 3 := by
    nlinarith only [sq_nonneg (m - 2), hm]
  refine add_le_add (add_le_add ?_ ?_) ?_
  · linear_combination (m - 2) ^ 2 / 4 * ha
  · have he : (m - 2) ^ 2 ≤ (m - 1) / m * (m - 3) ^ 2 * h := by
      calc
        _ ≤ (m - 1) ^ 3 / m := (le_div_iff₀' hm₀).mpr hu
        _ = (m - 1) / m * (m - 1) ^ 2 := by ring
        _ ≤ (m - 1) / m * (h * (m - 3) ^ 2) := mul_le_mul_of_nonneg_left ha (by positivity)
        _ = _ := by ring
    linear_combination r * x * he
  · have he : 1 ≤ (m - 2) / m * h' := by
      rwa [div_mul_eq_mul_div, le_div_iff₀ hm₀, one_mul]
    linear_combination r * v * he

/-- Local deletion theorem under the two comparisons (4). -/
theorem deletion_of_bounds (hμ : Admissible 2 μ) (hr : 0 ≤ r) (hm : 6 ≤ C.card)
    (hsub : ∀ D ⊂ C, 3 ≤ D.card → value (.printed r) 2 μ D ≤ 1)
    (hh : 0 ≤ h) (hh' : 0 ≤ h')
    (hpow : h ^ (C.card - 1) ≤ M r (C.card - 1))
    (hpow' : h' ^ (C.card - 2) ≤ M r (C.card - 2))
    (ha : (((C.card : ℝ) - 1) / ((C.card : ℝ) - 3)) ^ 2 ≤ h)
    (hp : (C.card : ℝ) / ((C.card : ℝ) - 2) ≤ h') :
    value (.printed r) 2 μ C ≤ (∑ i ∈ C, value (.printed r) 2 μ (C.erase i)) / C.card ∧
      (∑ i ∈ C, value (.printed r) 2 μ (C.erase i)) / C.card ≤ 1 := by
  have hm' : (6 : ℝ) ≤ C.card := by exact_mod_cast hm
  have hx : 0 ≤ X μ C := (Nat.cast_nonneg _).trans (X_ge hμ C)
  have hv : 0 ≤ V μ C := by
    refine le_trans ?_ (V_ge hμ C)
    have hc : 0 ≤ (C.card : ℝ) - 1 := by linarith
    unfold q
    positivity
  apply deletion_of_estimate hμ hm hsub
  refine le_trans ?_ (estimate hμ hr hm hsub hh hh' hpow hpow')
  have e₁ : a (C.card - 1) = ((C.card : ℝ) - 2) * ((C.card : ℝ) - 3) / 2 := by
    rw [a, Nat.cast_sub (show 1 ≤ C.card by omega), Nat.cast_one]
    ring
  have e₂ : b (C.card - 1) = (C.card : ℝ) - 3 := by
    rw [b, Nat.cast_sub (show 1 ≤ C.card by omega), Nat.cast_one]
    ring
  rw [e₁, e₂]
  exact coefficients hm' hr hx hv ha hp

/-- With the manuscript's rational bounds, the surplus at six points
is at least 101/15 after dividing the mean by the ambient product. -/
theorem six_surplus (hμ : Admissible 2 μ) (hm : C.card = 6)
    (hsub : ∀ D ⊂ C, 3 ≤ D.card → value (.printed 1) 2 μ D ≤ 1) :
    a C.card ^ 2 + 1 * b C.card ^ 2 * X μ C + 1 * V μ C + 101 / 15 ≤
      (∑ i ∈ C, value (.printed 1) 2 μ (C.erase i)) / (C.card * P 2 μ C) := by
  have h₁ : (12 / 5 : ℝ) ^ (C.card - 1) ≤ M 1 (C.card - 1) := by
    have e : M 1 5 = (KahleChecks.L 5 : ℝ) := by
      rw [KahleChecks.l5]
      norm_num [M, a, b, q]
    rw [hm, show 6 - 1 = (5 : ℕ) by decide, e, div_pow, div_le_iff₀ (by norm_num)]
    exact_mod_cast KahleChecks.bound5.le
  have h₂ : (7 / 3 : ℝ) ^ (C.card - 2) ≤ M 1 (C.card - 2) := by
    have e : M 1 4 = (KahleChecks.L 4 : ℝ) := by
      rw [KahleChecks.l4]
      norm_num [M, a, b, q]
    rw [hm, show 6 - 2 = (4 : ℕ) by decide, e, div_pow, div_le_iff₀ (by norm_num)]
    exact_mod_cast KahleChecks.bound4.le
  refine le_trans ?_ (estimate hμ zero_le_one hm.ge hsub (by norm_num) (by norm_num) h₁ h₂)
  have hx := X_ge hμ C
  have hv := V_ge hμ C
  norm_num [hm, a, b, q] at hx hv ⊢
  linarith only [hx, hv]

/-- At size six the singleton and pair surpluses cover the constant deficit. -/
theorem deletion_six (hμ : Admissible 2 μ) (hm : C.card = 6)
    (hsub : ∀ D ⊂ C, 3 ≤ D.card → value (.printed 1) 2 μ D ≤ 1) :
    value (.printed 1) 2 μ C ≤ (∑ i ∈ C, value (.printed 1) 2 μ (C.erase i)) / C.card ∧
      (∑ i ∈ C, value (.printed 1) 2 μ (C.erase i)) / C.card ≤ 1 := by
  apply deletion_of_estimate hμ hm.ge hsub
  exact (le_add_of_nonneg_right (by norm_num)).trans (six_surplus hμ hm hsub)

end Kahle.Printed
