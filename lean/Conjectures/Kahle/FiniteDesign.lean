import Conjectures.Kahle.KieferWolfowitz

/-! Approximate designs on a finite experimental space. The determinant
comparison uses arbitrary nonnegative real weights summing to one. -/

noncomputable section
namespace Kahle.Optimal
open Finset Matrix

variable {X ι : Type*} [Fintype X] [Fintype ι] [DecidableEq ι]
variable {A : X → Matrix ι ι ℝ} {M : Matrix ι ι ℝ} {w : X → ℝ}

/-- Mean information under a weight vector. -/
def info (A : X → Matrix ι ι ℝ) (w : X → ℝ) := ∑ x, w x • A x

omit [Fintype ι] [DecidableEq ι] in
theorem info_mem (A : X → Matrix ι ι ℝ) (hw : w ∈ weights X) : info A w ∈ feasible A :=
  mem_convexHull_of_exists_fintype w A hw.1 hw.2 (fun x => Set.mem_range_self x) rfl

omit [Fintype ι] [DecidableEq ι] in
theorem feasible_iff : M ∈ feasible A ↔ ∃ v ∈ weights X, info A v = M := by
  classical
  refine ⟨?_, fun ⟨_, hv, he⟩ => he ▸ info_mem _ hv⟩
  rw [feasible, convexHull_range_eq_exists_affineCombination]
  rintro ⟨s, v, hv, hs, he⟩
  refine ⟨fun x => if x ∈ s then v x else 0, ⟨?_, ?_⟩, ?_⟩
  · intro x
    dsimp
    split
    · exact hv x ‹_›
    · exact le_rfl
  · simpa only [← sum_filter, filter_mem_eq_inter, univ_inter] using hs
  · rw [affineCombination_eq_centerMass hs, centerMass_eq_of_sum_1 _ _ hs] at he
    simpa only [info, ite_smul, zero_smul, ← sum_filter, filter_mem_eq_inter, univ_inter] using he

/-- D-optimality is the determinant comparison with every design. -/
def DOptimal (A : X → Matrix ι ι ℝ) (w : X → ℝ) : Prop :=
  ∀ v ∈ weights X, (info A v).det ≤ (info A w).det

/-- G-optimality compares the maxima over settings, on the nonsingular domain. -/
def GOptimal (A : X → Matrix ι ι ℝ) (w : X → ℝ) : Prop :=
  IsUnit (info A w) ∧ ∀ v ∈ weights X, IsUnit (info A v) →
    worst A (info A w) ≤ worst A (info A v)

theorem dOptimal_iff : DOptimal A w ↔ DMax A (info A w) := by
  constructor
  · intro h N hn
    obtain ⟨v, hv, rfl⟩ := feasible_iff.mp hn
    exact h v hv
  · exact fun h v hv => h _ (info_mem _ hv)

theorem gOptimal_iff : GOptimal A w ↔ GMin A (info A w) := by
  unfold GOptimal GMin
  apply and_congr_right
  intro _
  constructor
  · intro h N hn
    obtain ⟨v, hv, rfl⟩ := feasible_iff.mp hn
    exact h v hv
  · exact fun h v hv => h _ (info_mem _ hv)

/-- The weighted average of the sensitivities is the model dimension. -/
theorem dispersion_mean (hu : IsUnit (info A w)) :
    ∑ x, w x * dispersion (info A w) (A x) = (Fintype.card ι : ℝ) := by
  conv_rhs => rw [← dispersion_self hu, dispersion, info]
  simp only [dispersion, info, Finset.mul_sum, Matrix.mul_smul, trace_sum, trace_smul,
    smul_eq_mul]

variable [Nonempty ι]

theorem finite_kieferWolfowitz (hA : ∀ x, (A x).PosSemidef) (hw : w ∈ weights X)
    (hu : IsUnit (info A w)) :
    DOptimal A w ↔ ∀ x, dispersion (info A w) (A x) ≤ (Fintype.card ι : ℝ) :=
  dOptimal_iff.trans (kieferWolfowitz hA (info_mem _ hw) hu)

/-- The maximum is realized, and its minimum over nonsingular designs is p. -/
theorem finite_equivalence (hA : ∀ x, (A x).PosSemidef) (hw : w ∈ weights X)
    (hu : IsUnit (info A w)) :
    (DOptimal A w ↔ GOptimal A w) ∧
    (DOptimal A w ↔ IsGreatest (Set.range fun x => dispersion (info A w) (A x))
      (Fintype.card ι : ℝ)) := by
  have hc := (Set.finite_range A).isCompact
  have hm := info_mem A hw
  refine ⟨dOptimal_iff.trans ((kieferWolfowitz_G hc hA hm hu).trans gOptimal_iff.symm),
    fun h => ?_, fun h => (finite_kieferWolfowitz hA hw hu).mpr fun x => h.2 (Set.mem_range_self x)⟩
  rw [← (dMax_iff_worst hc hA hm hu).mp (dOptimal_iff.mp h)]
  exact worst_greatest hc hm

/-- Every setting with positive mass attains equality at an optimum. -/
theorem equality_on_support (hA : ∀ x, (A x).PosSemidef) (hw : w ∈ weights X)
    (hu : IsUnit (info A w)) (hd : DOptimal A w) {x : X} (hx : 0 < w x) :
    dispersion (info A w) (A x) = (Fintype.card ι : ℝ) := by
  have h := (finite_kieferWolfowitz hA hw hu).mp hd
  have hz : ∑ y, w y * ((Fintype.card ι : ℝ) - dispersion (info A w) (A y)) = 0 := by
    simp only [mul_sub, sum_sub_distrib, ← sum_mul, hw.2, one_mul, dispersion_mean hu, sub_self]
  have hi := (sum_eq_zero_iff_of_nonneg (fun y _ => mul_nonneg (hw.1 y)
    (sub_nonneg.mpr (h y)))).mp hz x (mem_univ _)
  exact (sub_eq_zero.mp ((mul_eq_zero.mp hi).resolve_left hx.ne')).symm

/-- A finite design problem admitting one nonsingular design has an optimal
design for both criteria. -/
theorem exists_finite_optimum (hA : ∀ x, (A x).PosSemidef) (hw : w ∈ weights X)
    (hu : IsUnit (info A w)) :
    ∃ v ∈ weights X, IsUnit (info A v) ∧ DOptimal A v ∧ GOptimal A v := by
  obtain ⟨_, hb, hv, hd⟩ := exists_DMax (Set.finite_range A).isCompact hA (info_mem A hw) hu
  obtain ⟨v, hw', rfl⟩ := feasible_iff.mp hb
  have h := dOptimal_iff.mpr hd
  exact ⟨v, hw', hv, h, (finite_equivalence hA hw' hv).1.mp h⟩

end Kahle.Optimal
