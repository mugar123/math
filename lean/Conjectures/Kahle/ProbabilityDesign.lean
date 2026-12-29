import Conjectures.Kahle.KieferWolfowitz
import Conjectures.Kahle.DesignMeasure
import Mathlib.Analysis.Matrix.Normed
import Mathlib.MeasureTheory.Measure.Support
import Mathlib.MeasureTheory.Integral.Bochner.ContinuousLinearMap

/-!
# Kiefer–Wolfowitz for probability designs

Continuity of the point information on a compact experimental space makes
every probability measure admissible. In particular, competitors need
neither finite support nor a density with respect to a reference measure.
-/

noncomputable section
namespace Kahle.Optimal
open MeasureTheory Matrix
open scoped Matrix.Norms.Elementwise

variable {X ι : Type*} [Fintype ι] [DecidableEq ι] [MeasurableSpace X]
variable {A : X → Matrix ι ι ℝ} {ν : Measure X}

/-- Information of an approximate design represented by a probability measure. -/
def meanInfo (A : X → Matrix ι ι ℝ) (ν : Measure X) : Matrix ι ι ℝ := ∫ x, A x ∂ν

def DOptimalMeasure (A : X → Matrix ι ι ℝ) (ν : Measure X) : Prop :=
  ∀ ξ : Measure X, IsProbabilityMeasure ξ → (meanInfo A ξ).det ≤ (meanInfo A ν).det

def GOptimalMeasure (A : X → Matrix ι ι ℝ) (ν : Measure X) : Prop :=
  IsUnit (meanInfo A ν) ∧ ∀ ξ : Measure X, IsProbabilityMeasure ξ → IsUnit (meanInfo A ξ) →
    worst A (meanInfo A ν) ≤ worst A (meanInfo A ξ)

variable [TopologicalSpace X] [CompactSpace X] [OpensMeasurableSpace X]

omit [DecidableEq ι] in
theorem feasible_measure_iff (hA : Continuous A) {M : Matrix ι ι ℝ} :
    M ∈ feasible A ↔ ∃ ξ : Measure X, IsProbabilityMeasure ξ ∧ meanInfo A ξ = M := by
  rw [feasible, ← achievable_eq_of_continuous hA (compact_hull (isCompact_range hA)).isClosed]
  constructor
  · rintro ⟨ξ, h, _, he⟩
    exact ⟨ξ, h, he⟩
  · rintro ⟨ξ, h, rfl⟩
    exact mem_achievable hA ξ

theorem dOptimalMeasure_iff (hA : Continuous A) :
    DOptimalMeasure A ν ↔ DMax A (meanInfo A ν) := by
  constructor
  · intro h B hb
    obtain ⟨ξ, hξ, rfl⟩ := (feasible_measure_iff hA).mp hb
    exact h ξ hξ
  · exact fun h ξ hξ => h _ ((feasible_measure_iff hA).mpr ⟨ξ, hξ, rfl⟩)

theorem gOptimalMeasure_iff (hA : Continuous A) :
    GOptimalMeasure A ν ↔ GMin A (meanInfo A ν) := by
  unfold GOptimalMeasure GMin
  apply and_congr_right
  intro _
  constructor
  · intro h B hb
    obtain ⟨ξ, hξ, rfl⟩ := (feasible_measure_iff hA).mp hb
    exact h ξ hξ
  · exact fun h ξ hξ => h _ ((feasible_measure_iff hA).mpr ⟨ξ, hξ, rfl⟩)

variable [IsProbabilityMeasure ν] [Nonempty ι]

/-- Equivalence of the D criterion, the G criterion, the exact maximum p
and the pointwise sensitivity bound. Each comparison is over probability
measures on the whole design space. -/
theorem measure_kieferWolfowitz (hA : Continuous A) (hp : ∀ x, (A x).PosSemidef)
    (hu : IsUnit (meanInfo A ν)) :
    (DOptimalMeasure A ν ↔ GOptimalMeasure A ν) ∧
    (DOptimalMeasure A ν ↔ IsGreatest (Set.range fun x => dispersion (meanInfo A ν) (A x))
      (Fintype.card ι : ℝ)) ∧
    (DOptimalMeasure A ν ↔ ∀ x, dispersion (meanInfo A ν) (A x) ≤ (Fintype.card ι : ℝ)) := by
  have hm := (feasible_measure_iff hA).mpr ⟨ν, inferInstance, rfl⟩
  have hc := isCompact_range hA
  have hk := (dOptimalMeasure_iff hA).trans (kieferWolfowitz hp hm hu)
  refine ⟨(dOptimalMeasure_iff hA).trans ((kieferWolfowitz_G hc hp hm hu).trans
    (gOptimalMeasure_iff hA).symm), ⟨fun h => ?_, fun h => hk.mpr fun x =>
      h.2 (Set.mem_range_self x)⟩, hk⟩
  rw [← (dMax_iff_worst hc hp hm hu).mp ((dOptimalMeasure_iff hA).mp h)]
  exact worst_greatest hc hm

/-- Attainment of both optima whenever the model admits a nonsingular design. -/
theorem exists_measure_optimum (hA : Continuous A) (hp : ∀ x, (A x).PosSemidef)
    (hu : IsUnit (meanInfo A ν)) :
    ∃ ξ : Measure X, IsProbabilityMeasure ξ ∧ IsUnit (meanInfo A ξ) ∧
      DOptimalMeasure A ξ ∧ GOptimalMeasure A ξ := by
  have hm := (feasible_measure_iff hA).mpr ⟨ν, inferInstance, rfl⟩
  obtain ⟨_, hb, hv, hd⟩ := exists_DMax (isCompact_range hA) hp hm hu
  obtain ⟨ξ, hξ, rfl⟩ := (feasible_measure_iff hA).mp hb
  have h := (dOptimalMeasure_iff hA).mpr hd
  exact ⟨ξ, hξ, hv, h, (measure_kieferWolfowitz hA hp hv).1.mp h⟩

omit [Nonempty ι] in
private theorem integrable_point {E : Type*} [NormedAddCommGroup E] {f : X → E}
    (hf : Continuous f) (ν : Measure X) [IsProbabilityMeasure ν] : Integrable f ν :=
  integrableOn_univ.mp
    (hf.continuousOn.integrableOn_compact' isCompact_univ MeasurableSet.univ)

/-- Equality holds at every point of the topological support of a
D-optimal probability measure, including points of zero individual mass. -/
theorem equality_on_measure_support (hA : Continuous A) (hp : ∀ x, (A x).PosSemidef)
    (hu : IsUnit (meanInfo A ν)) (hd : DOptimalMeasure A ν) {x : X} (hx : x ∈ ν.support) :
    dispersion (meanInfo A ν) (A x) = (Fintype.card ι : ℝ) := by
  let L : Matrix ι ι ℝ →L[ℝ] ℝ :=
    { toFun := dispersion (meanInfo A ν)
      map_add' := by intros; simp only [dispersion, mul_add, trace_add]
      map_smul' := by intros; simp only [dispersion, Matrix.mul_smul, trace_smul, RingHom.id_apply]
      cont := (continuous_const.matrix_mul continuous_id).matrix_trace }
  have hi := integrable_point hA ν
  have he : (∫ y, L (A y) ∂ν) = (Fintype.card ι : ℝ) := by
    exact (L.integral_comp_comm hi).trans (dispersion_self hu)
  have h := (measure_kieferWolfowitz hA hp hu).2.2.mp hd
  have ha : (fun y => L (A y)) =ᵐ[ν] (fun _ => (Fintype.card ι : ℝ)) := by
    apply (integral_eq_iff_of_ae_le (L.integrable_comp hi) (integrable_const _)
      (Filter.Eventually.of_forall h)).mp
    simpa using! he
  exact Measure.support_subset_of_isClosed (μ := ν)
    (isClosed_eq (L.continuous.comp hA) continuous_const) ha hx

end Kahle.Optimal
