import Conjectures.Kahle.Regression
import Conjectures.Kahle.Blocks
import Conjectures.Kahle.Manuscript
import Conjectures.Kahle.Ratio
import Conjectures.Kahle.Table
import Conjectures.Kahle.Matrix

/-! The three cutoff predicates, with closed and strict upper endpoints for
nonempty parameters. The literal predicate quantifies over the intercept
*inside* the property whose least satisfying natural number is sought. -/

namespace Kahle
open Finset
variable {d c : ℕ}

def NormalizedCutoff (d c : ℕ) := Sufficient (.printed 1) d c
def RatioCutoff (d c : ℕ) := Sufficient .ratio d c
def LiteralCutoff (d c : ℕ) := ∀ r : ℝ, 0 < r → r < 1 → Sufficient (.printed r) d c

def StrictNormalizedCutoff (d c : ℕ) := StrictSufficient (.printed 1) d c
def StrictRatioCutoff (d c : ℕ) := StrictSufficient .ratio d c
def StrictLiteralCutoff (d c : ℕ) :=
  ∀ r : ℝ, 0 < r → r < 1 → StrictSufficient (.printed r) d c

/-- A common cutoff, chosen using the interaction order alone. -/
theorem finite_cutoffs (hd : 1 ≤ d) :
    ∃ c : ℕ, d + 1 ≤ c ∧
      NormalizedCutoff d c ∧ RatioCutoff d c ∧ LiteralCutoff d c ∧
      StrictNormalizedCutoff d c ∧ StrictRatioCutoff d c ∧ StrictLiteralCutoff d c := by
  obtain ⟨c, hc, h⟩ := uniform_finite hd
  have hn := h (.printed 1) (show (0 : ℝ) < 1 ∧ (1 : ℝ) ≤ 1 from ⟨zero_lt_one, le_rfl⟩)
  have hr := h .ratio trivial
  have hl : LiteralCutoff d c :=
    fun r h₀ h₁ => h (.printed r) (show 0 < r ∧ r ≤ 1 from ⟨h₀, h₁.le⟩)
  exact ⟨c, by omega, hn, hr, hl, hn.strict, hr.strict, fun r h₀ h₁ => (hl r h₀ h₁).strict⟩

theorem normalized_finite (hd : 1 ≤ d) : ∃ c, d + 1 ≤ c ∧ NormalizedCutoff d c := by
  obtain ⟨c, hc, h, _⟩ := finite_cutoffs hd
  exact ⟨c, hc, h⟩

theorem ratio_finite (hd : 1 ≤ d) : ∃ c, d + 1 ≤ c ∧ RatioCutoff d c := by
  obtain ⟨c, hc, _, h, _⟩ := finite_cutoffs hd
  exact ⟨c, hc, h⟩

theorem literal_finite (hd : 1 ≤ d) : ∃ c, d + 1 ≤ c ∧ LiteralCutoff d c := by
  obtain ⟨c, hc, _, _, h, _⟩ := finite_cutoffs hd
  exact ⟨c, hc, h⟩

theorem normalized_lower (hc : c < 5) : ¬ StrictNormalizedCutoff 2 c :=
  normalized_witness.excludes hc

theorem ratio_lower (hc : c < 3) : ¬ StrictRatioCutoff 2 c :=
  ratio_witness.excludes hc

theorem literal_lower (hc : c < 7) : ¬ StrictLiteralCutoff 2 c :=
  fun h => seven_witness.excludes hc (h _ (by norm_num) (by norm_num))

/-- The earlier size-six witness independently refutes cutoff five. -/
theorem literal_five_fails : ¬ StrictSufficient (.printed (1/1000)) 2 5 :=
  six_witness.excludes (by decide)

theorem normalized_sharp :
    IsLeast {c | NormalizedCutoff 2 c} 5 ∧ IsLeast {c | StrictNormalizedCutoff 2 c} 5 := by
  have hs : IsLeast {c | StrictNormalizedCutoff 2 c} 5 :=
    ⟨normalized_upper.strict, fun _ h => le_of_not_gt (fun hl => normalized_lower hl h)⟩
  exact ⟨⟨normalized_upper, fun _ h => hs.2 (Sufficient.strict h)⟩, hs⟩

theorem ratio_sharp :
    IsLeast {c | RatioCutoff 2 c} 3 ∧ IsLeast {c | StrictRatioCutoff 2 c} 3 := by
  have hs : IsLeast {c | StrictRatioCutoff 2 c} 3 :=
    ⟨ratio_upper.strict, fun _ h => le_of_not_gt (fun hl => ratio_lower hl h)⟩
  exact ⟨⟨ratio_upper, fun _ h => hs.2 (Sufficient.strict h)⟩, hs⟩

theorem literal_sharp :
    IsLeast {c | LiteralCutoff 2 c} 7 ∧ IsLeast {c | StrictLiteralCutoff 2 c} 7 := by
  have hu : LiteralCutoff 2 7 := fun _ h₀ h₁ => literal_upper h₀ h₁
  have hs : IsLeast {c | StrictLiteralCutoff 2 c} 7 :=
    ⟨fun r h₀ h₁ => (hu r h₀ h₁).strict, fun _ h => le_of_not_gt (fun hl => literal_lower hl h)⟩
  refine ⟨⟨hu, ?_⟩, hs⟩
  intro c h
  have he : StrictLiteralCutoff 2 c := fun r h₀ h₁ => (h r h₀ h₁).strict
  exact hs.2 he

/-- For order two the matrix test at every setting reduces to the tests on
triples. This identity concerns sensitivity and uses no optimality theorem. -/
theorem sensitivity_triples {k : ℕ} (hk : 2 ≤ k) {μ : Finset (Fin k) → ℝ} {r : ℝ}
    (hr : 0 < r) (hμ : Admissible 2 μ) :
    (∀ C, sensitivity r μ C ≤ 1) ↔
      ∀ C : Finset (Fin k), C.card = 3 → sensitivity r μ C ≤ 1 := by
  refine ⟨fun h C _ => h C, fun h => (sensitivity_iff hr hμ).mpr ?_⟩
  apply ratio_upper k hk μ hμ
  intro C hc hc'
  rw [← sensitivity_off hr hμ hc]
  exact h C (by omega)

/-- Remark 2.6 and Example 3.4 set the intercept to zero in log coordinates. -/
theorem normalized_beta_iff :
    BetaCutoff {0} d c ↔ StrictNormalizedCutoff d c := by
  simp [betaCutoff_iff, StrictNormalizedCutoff]

/-- On the literal all-negative reading, the exponential of the intercept
ranges over the full open unit interval. -/
theorem literal_beta_iff :
    BetaCutoff (Set.Iio 0) d c ↔ StrictLiteralCutoff d c := by
  rw [betaCutoff_iff]
  constructor
  · intro h r hp hlt
    simpa only [Real.exp_log hp] using h (Real.log r) (Real.log_neg hp hlt)
  · intro h u hu
    exact h _ (Real.exp_pos u) (Real.exp_lt_one_iff.mpr hu)

theorem beta_finite (hd : 1 ≤ d) :
    ∃ c : ℕ, d + 1 ≤ c ∧ BetaCutoff {0} d c ∧ BetaCutoff (Set.Iio 0) d c := by
  obtain ⟨c, hc, _, _, _, hn, _, hl⟩ := finite_cutoffs hd
  exact ⟨c, hc, normalized_beta_iff.mpr hn, literal_beta_iff.mpr hl⟩

theorem normalized_beta_sharp : IsLeast {c | BetaCutoff {0} 2 c} 5 := by
  simp only [normalized_beta_iff]
  exact normalized_sharp.2

theorem literal_beta_sharp : IsLeast {c | BetaCutoff (Set.Iio 0) 2 c} 7 := by
  simp only [literal_beta_iff]
  exact literal_sharp.2

end Kahle

-- Explicit transitive axiom checks for the results and their principal bridges.
#print axioms Kahle.finite_cutoffs
#print axioms Kahle.uniform_finite
#print axioms Kahle.normalized_finite
#print axioms Kahle.ratio_finite
#print axioms Kahle.literal_finite
#print axioms Kahle.blocks_bound
#print axioms Kahle.blocks_decay
#print axioms Kahle.normalized_sharp
#print axioms Kahle.normalized_upper
#print axioms Kahle.normalized_lower
#print axioms Kahle.ratio_sharp
#print axioms Kahle.ratio_upper
#print axioms Kahle.ratio_lower
#print axioms Kahle.ratio_deletion
#print axioms Kahle.ratio_strict
#print axioms Kahle.literal_sharp
#print axioms Kahle.literal_upper
#print axioms Kahle.literal_lower
#print axioms Kahle.literal_five_fails
#print axioms Kahle.equation31_eq
#print axioms Kahle.intensity_eq
#print axioms Kahle.intensity_cancel
#print axioms Kahle.ratio_eq_intensities
#print axioms Kahle.exp_intensity
#print axioms Kahle.printedBeta_eq
#print axioms Kahle.betaCutoff_iff
#print axioms Kahle.normalized_beta_iff
#print axioms Kahle.literal_beta_iff
#print axioms Kahle.beta_finite
#print axioms Kahle.normalized_beta_sharp
#print axioms Kahle.literal_beta_sharp
#print axioms Kahle.P_two
#print axioms Kahle.P_pair
#print axioms Kahle.value_printed
#print axioms Kahle.value_ratio
#print axioms Kahle.Z_explicit
#print axioms Kahle.Z_prod
#print axioms Kahle.prod_P_erase
#print axioms Kahle.P_pow_le_prod_erase
#print axioms Kahle.Printed.estimate_roots
#print axioms Kahle.Printed.thresholds
#print axioms Kahle.Printed.six_surplus
#print axioms Kahle.manuscript_deletion
#print axioms Kahle.manuscript_local
#print axioms Kahle.symmetric_printed
#print axioms Kahle.symmetric_ratio
#print axioms Kahle.scalar_num
#print axioms Kahle.scalar_unnum
#print axioms Kahle.normalized_real
#print axioms Kahle.literal_real
#print axioms Kahle.normalized_witness
#print axioms Kahle.ratio_witness
#print axioms Kahle.six_witness
#print axioms Kahle.seven_witness
#print axioms Kahle.triple_distinction
#print axioms Kahle.normalized_table
#print axioms Kahle.literal_table
#print axioms Kahle.support_det
#print axioms Kahle.support_isUnit
#print axioms Kahle.coordinates_support
#print axioms Kahle.coordinates_off
#print axioms Kahle.coordinates_solve
#print axioms Kahle.backCoefficient_sq
#print axioms Kahle.information_isUnit
#print axioms Kahle.sensitivity_sum
#print axioms Kahle.sensitivity_support
#print axioms Kahle.sensitivity_off
#print axioms Kahle.sensitivity_iff
#print axioms Kahle.sensitivity_test
#print axioms Kahle.sensitivity_triples
