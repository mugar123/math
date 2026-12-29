import Conjectures.Kahle.CornerOptimal
import Conjectures.Kahle.Cutoffs

/-!
# D-optimality of the Poisson corner design

The ratio test is valid for unrestricted regression coefficients. The
reduction to a bounded number of layers uses the nonpositivity condition on
the nonempty coefficients, with no restriction on the log intercept.
-/

noncomputable section
namespace Kahle
open Finset Matrix Design

variable {d k c : ℕ} {r : ℝ} {μ β : Finset (Fin k) → ℝ} {C : Finset (Fin k)}

/-- The exponential of the regression vector paired with the coefficient
vector, as in equations (2.1) and (2.2). -/
def poisson (d : ℕ) (β : Finset (Fin k) → ℝ) (C : Finset (Fin k)) : ℝ :=
  Real.exp (row d C ⬝ᵥ fun B => β B.val)

theorem poisson_eq (d : ℕ) (β : Finset (Fin k) → ℝ) :
    poisson d β = intensity (Real.exp (β ∅)) d (fun A => Real.exp (β A)) := by
  funext C
  rw [poisson, intensity_eq, ← exp_intensity, ← sum_index, dotProduct]
  simp only [Design.row, ite_mul, one_mul, zero_mul]

theorem intensity_pos (hr : 0 < r)
    (hp : ∀ A : Finset (Fin k), A.Nonempty → A.card ≤ d → 0 < μ A) (C : Finset (Fin k)) :
    0 < intensity r d μ C := by
  rw [intensity_eq]
  exact mul_pos hr (prod_pos fun A ha =>
    hp A (mem_factors.mp ha).2.1 (mem_factors.mp ha).2.2)

/-- The corrected expression computes the off-support sensitivity at
every order and for every positive intercept. -/
theorem leverage_ratio (hr : 0 < r)
    (hp : ∀ A : Finset (Fin k), A.Nonempty → A.card ≤ d → 0 < μ A) (hc : d < C.card) :
    leverage d (intensity r d μ) C = value .ratio d μ C :=
  (leverage_off (intensity_pos hr hp) hc).trans (ratio_eq_intensities hr d μ C).symm

/-- Full determinant characterization, allowing individual factors greater
than one. All positive intercepts give the same criterion. -/
theorem dOptimal_iff_ratio (hr : 0 < r)
    (hp : ∀ A : Finset (Fin k), A.Nonempty → A.card ≤ d → 0 < μ A) :
    CornerDOptimal d (intensity r d μ) ↔
      ∀ C : Finset (Fin k), d < C.card → value .ratio d μ C ≤ 1 := by
  rw [corner_iff_ratios d (intensity_pos hr hp)]
  simp only [ratio_eq_intensities hr]

/-- The order-independent result in the original regression coordinates.
There is no sign condition in this equivalence. -/
theorem poisson_dOptimal_iff (d : ℕ) (β : Finset (Fin k) → ℝ) :
    CornerDOptimal d (poisson d β) ↔ ∀ C : Finset (Fin k), d < C.card →
      value .ratio d (fun A => Real.exp (β A)) C ≤ 1 := by
  rw [poisson_eq]
  exact dOptimal_iff_ratio (Real.exp_pos _) (fun _ _ _ => Real.exp_pos _)

/-- The matrix of the actual order-two design equals the matrix in the
original order-two sensitivity calculation. -/
theorem corner_information (r : ℝ) (μ : Finset (Fin k) → ℝ) :
    fisher 2 (intensity r 2 μ) (mass 2) = information r μ := by
  rw [fisher_mass, show intensity r 2 μ = fun C => r * P 2 μ C from funext (intensity_eq r 2 μ)]
  rfl

theorem dOptimal_iff_sensitivity (hr : 0 < r) (hμ : Admissible 2 μ) :
    CornerDOptimal 2 (intensity r 2 μ) ↔ ∀ C, sensitivity r μ C ≤ 1 := by
  rw [dOptimal_iff_ratio hr (fun A ha hb => (hμ A ha hb).1), sensitivity_iff hr hμ]

theorem dOptimal_iff_triple_sensitivity (hk : 2 ≤ k) (hr : 0 < r) (hμ : Admissible 2 μ) :
    CornerDOptimal 2 (intensity r 2 μ) ↔ ∀ C : Finset (Fin k), C.card = 3 →
      sensitivity r μ C ≤ 1 :=
  (dOptimal_iff_sensitivity hr hμ).trans (sensitivity_triples hk hr hμ)

/-- The corner design is D-optimal among all approximate designs if and
only if the corrected inequalities hold on triples. -/
theorem dOptimal_iff_triples (hk : 2 ≤ k) (hr : 0 < r) (hμ : Admissible 2 μ) :
    CornerDOptimal 2 (intensity r 2 μ) ↔
      ∀ C : Finset (Fin k), C.card = 3 → value .ratio 2 μ C ≤ 1 := by
  rw [dOptimal_iff_triple_sensitivity hk hr hμ]
  exact forall_congr' fun C => imp_congr_right fun hc => by
    rw [sensitivity_off hr hμ (by omega : 2 < C.card)]

theorem poisson_dOptimal_triples (hk : 2 ≤ k)
    (hb : ∀ A : Finset (Fin k), A.Nonempty → A.card ≤ 2 → β A ≤ 0) :
    CornerDOptimal 2 (poisson 2 β) ↔ ∀ C : Finset (Fin k), C.card = 3 →
      value .ratio 2 (fun A => Real.exp (β A)) C ≤ 1 := by
  rw [poisson_eq]
  exact dOptimal_iff_triples hk (Real.exp_pos _) fun A ha hd =>
    ⟨Real.exp_pos _, Real.exp_le_one_iff.mpr (hb A ha hd)⟩

/-- At fixed parameters, test determinant optimality using just the
layers with cardinalities strictly above d and at most c. -/
def TestedOptimal (d c : ℕ) (r : ℝ) (μ : Finset (Fin k) → ℝ) : Prop :=
  CornerDOptimal d (intensity r d μ) ↔
    ∀ C : Finset (Fin k), d < C.card → C.card ≤ c → leverage d (intensity r d μ) C ≤ 1

def DCutoff (d c : ℕ) : Prop :=
  ∀ k, d ≤ k → ∀ μ : Finset (Fin k) → ℝ, Admissible d μ → ∀ r : ℝ, 0 < r → TestedOptimal d c r μ

def StrictDCutoff (d c : ℕ) : Prop :=
  ∀ k, d ≤ k → ∀ μ : Finset (Fin k) → ℝ, Strict d μ → ∀ r : ℝ, 0 < r → TestedOptimal d c r μ

private theorem tested_iff (hr : 0 < r) (hμ : Admissible d μ) :
    TestedOptimal d c r μ ↔
      ((∀ C : Finset (Fin k), d < C.card → C.card ≤ c → value .ratio d μ C ≤ 1) →
        ∀ C : Finset (Fin k), d < C.card → value .ratio d μ C ≤ 1) := by
  have hp := fun A ha hb => (hμ A ha hb).1
  rw [TestedOptimal, dOptimal_iff_ratio hr hp]
  constructor
  · intro h ht
    exact h.mpr fun C hc hcc => by rw [leverage_ratio hr hp hc]; exact ht C hc hcc
  · intro h
    constructor
    · intro ht C hc _
      rw [leverage_ratio hr hp hc]
      exact ht C hc
    · intro ht
      exact h fun C hc hcc => by rw [← leverage_ratio hr hp hc]; exact ht C hc hcc

theorem dCutoff_iff (d c : ℕ) : DCutoff d c ↔ RatioCutoff d c := by
  constructor
  · exact fun h k hk μ hμ => (tested_iff zero_lt_one hμ).mp (h k hk μ hμ 1 zero_lt_one)
  · exact fun h k hk μ hμ _ hr => (tested_iff hr hμ).mpr (h k hk μ hμ)

theorem strictDCutoff_iff (d c : ℕ) : StrictDCutoff d c ↔ StrictRatioCutoff d c := by
  constructor
  · exact fun h k hk μ hμ =>
      (tested_iff zero_lt_one hμ.admissible).mp (h k hk μ hμ 1 zero_lt_one)
  · exact fun h k hk μ hμ _ hr => (tested_iff hr hμ.admissible).mpr (h k hk μ hμ)

theorem dOptimal_finite (hd : 1 ≤ d) :
    ∃ c, d + 1 ≤ c ∧ DCutoff d c ∧ StrictDCutoff d c := by
  obtain ⟨c, hc, _, hr, _, _, hs, _⟩ := finite_cutoffs hd
  exact ⟨c, hc, (dCutoff_iff d c).mpr hr, (strictDCutoff_iff d c).mpr hs⟩

theorem dOptimal_sharp :
    IsLeast {c | DCutoff 2 c} 3 ∧ IsLeast {c | StrictDCutoff 2 c} 3 := by
  simp only [dCutoff_iff, strictDCutoff_iff]
  exact ratio_sharp

/-- All normalized printed tests pass on this cube, but some genuine
probability vector strictly improves the corner determinant. -/
theorem printed_passes_but_suboptimal :
    let μ : Finset (Fin 3) → ℝ := symmetric (2/3) (2/3)
    (∀ C : Finset (Fin 3), 2 < C.card → value (.printed 1) 2 μ C ≤ 1) ∧
    ∃ w : Finset (Fin 3) → ℝ, (∀ C, 0 ≤ w C) ∧ ∑ C, w C = 1 ∧
      (fisher 2 (intensity 1 2 μ) (mass 2)).det < (fisher 2 (intensity 1 2 μ) w).det := by
  let μ : Finset (Fin 3) → ℝ := symmetric (2/3) (2/3)
  constructor
  · intro C hc
    have := card_le_univ C
    rw [Fintype.card_fin] at this
    rw [(triple_distinction (C := C) (by omega)).1]
    norm_num
  · have hμ : Admissible 2 μ := ratio_witness.2.1.admissible
    have h : ¬ CornerDOptimal 2 (intensity 1 2 μ) := fun hd =>
      ratio_witness.2.2.2.not_ge ((dOptimal_iff_triples (by decide : 2 ≤ 3) zero_lt_one hμ).mp hd
        univ (by simp))
    unfold CornerDOptimal at h
    push Not at h
    exact h

end Kahle

-- Explicit checks for the equivalence theorem and its application.
#print axioms Kahle.Optimal.det_le_one_of_trace_le
#print axioms Kahle.Optimal.det_le_of_trace_le
#print axioms Kahle.Optimal.trace_le_of_max
#print axioms Kahle.Optimal.compact_weights
#print axioms Kahle.Optimal.compact_hull
#print axioms Kahle.Optimal.feasible_psd
#print axioms Kahle.Optimal.det_pos
#print axioms Kahle.Optimal.DMax.isUnit
#print axioms Kahle.Optimal.dispersion_le
#print axioms Kahle.Optimal.dispersion_self
#print axioms Kahle.Optimal.kieferWolfowitz
#print axioms Kahle.Optimal.kieferWolfowitz_all
#print axioms Kahle.Optimal.worst_greatest
#print axioms Kahle.Optimal.card_le_worst
#print axioms Kahle.Optimal.exists_DMax
#print axioms Kahle.Optimal.dMax_iff_worst
#print axioms Kahle.Optimal.kieferWolfowitz_G
#print axioms Kahle.Optimal.kieferWolfowitz_G_all
#print axioms Kahle.Optimal.info_mem
#print axioms Kahle.Optimal.feasible_iff
#print axioms Kahle.Optimal.dOptimal_iff
#print axioms Kahle.Optimal.gOptimal_iff
#print axioms Kahle.Optimal.dispersion_mean
#print axioms Kahle.Optimal.finite_kieferWolfowitz
#print axioms Kahle.Optimal.finite_equivalence
#print axioms Kahle.Optimal.equality_on_support
#print axioms Kahle.Optimal.exists_finite_optimum
#print axioms Kahle.Optimal.convex_achievable
#print axioms Kahle.Optimal.achievable_eq
#print axioms Kahle.Optimal.mem_achievable
#print axioms Kahle.Optimal.achievable_eq_of_continuous
#print axioms Kahle.Optimal.feasible_measure_iff
#print axioms Kahle.Optimal.dOptimalMeasure_iff
#print axioms Kahle.Optimal.gOptimalMeasure_iff
#print axioms Kahle.Optimal.measure_kieferWolfowitz
#print axioms Kahle.Optimal.exists_measure_optimum
#print axioms Kahle.Optimal.equality_on_measure_support
#print axioms Kahle.Optimal.pointInfo_psd
#print axioms Kahle.Optimal.continuous_pointInfo
#print axioms Kahle.Optimal.dispersion_pointInfo
#print axioms Kahle.Optimal.regression_kieferWolfowitz
#print axioms Kahle.Optimal.finite_regression
#print axioms Kahle.Optimal.compact_regression
#print axioms Kahle.Design.incidence_det
#print axioms Kahle.Design.sum_index
#print axioms Kahle.Design.dimension_pos
#print axioms Kahle.Design.matrix_isUnit
#print axioms Kahle.Design.leverage_sum
#print axioms Kahle.Design.leverage_on
#print axioms Kahle.Design.interval_sum
#print axioms Kahle.Design.mass_mem
#print axioms Kahle.Design.fisher_eq
#print axioms Kahle.Design.fisher_mass
#print axioms Kahle.Design.corner_iff
#print axioms Kahle.Design.fisher_isUnit
#print axioms Kahle.Design.corner_iff_leverage
#print axioms Kahle.Design.corner_iff_G
#print axioms Kahle.Design.back_solve
#print axioms Kahle.Design.leverage_off
#print axioms Kahle.Design.corner_iff_ratios
#print axioms Kahle.poisson_eq
#print axioms Kahle.intensity_pos
#print axioms Kahle.leverage_ratio
#print axioms Kahle.dOptimal_iff_ratio
#print axioms Kahle.poisson_dOptimal_iff
#print axioms Kahle.corner_information
#print axioms Kahle.dOptimal_iff_sensitivity
#print axioms Kahle.dOptimal_iff_triple_sensitivity
#print axioms Kahle.dOptimal_iff_triples
#print axioms Kahle.poisson_dOptimal_triples
#print axioms Kahle.dCutoff_iff
#print axioms Kahle.strictDCutoff_iff
#print axioms Kahle.dOptimal_finite
#print axioms Kahle.dOptimal_sharp
#print axioms Kahle.printed_passes_but_suboptimal
