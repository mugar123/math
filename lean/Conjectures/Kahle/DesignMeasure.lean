import Mathlib.Analysis.Convex.Integral
import Mathlib.MeasureTheory.Function.LocallyIntegrable

/-! Probability designs realize the convex hull of the point information
matrices when that hull is closed. This argument works in any real Banach
space. The reverse inclusion only requires mixtures of point masses. -/

noncomputable section
namespace Kahle.Optimal
open MeasureTheory

variable {X E : Type*} [MeasurableSpace X] [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- Means of the information function over all probability measures
for which the function is integrable. -/
def achievable (A : X → E) : Set E :=
  {M | ∃ ν : Measure X, IsProbabilityMeasure ν ∧ Integrable A ν ∧ (∫ x, A x ∂ν) = M}

variable {A : X → E}

/-- Mixing two probability designs realizes the same mixture of their means. -/
theorem convex_achievable (A : X → E) : Convex ℝ (achievable A) := by
  rintro _ ⟨μ, hμ, hi, rfl⟩ _ ⟨ν, hν, hj, rfl⟩ a b ha hb hab
  have haμ := hi.smul_measure (ENNReal.ofReal_ne_top (r := a))
  have hbν := hj.smul_measure (ENNReal.ofReal_ne_top (r := b))
  refine ⟨ENNReal.ofReal a • μ + ENNReal.ofReal b • ν, ?_, haμ.add_measure hbν, ?_⟩
  · constructor
    simp only [Measure.add_apply, Measure.smul_apply, measure_univ, smul_eq_mul, mul_one,
      ← ENNReal.ofReal_add ha hb, hab, ENNReal.ofReal_one]
  · rw [integral_add_measure haμ hbν, integral_smul_measure, integral_smul_measure,
      ENNReal.toReal_ofReal ha, ENNReal.toReal_ofReal hb]

variable [CompleteSpace E]

private theorem achievable_eq_of_points (hc : IsClosed (convexHull ℝ (Set.range A)))
    (hp : ∀ x, A x ∈ achievable A) : achievable A = convexHull ℝ (Set.range A) := by
  refine Set.Subset.antisymm ?_ (convexHull_min (Set.range_subset_iff.mpr hp)
    (convex_achievable A))
  rintro _ ⟨ν, hν, hi, rfl⟩
  exact (convex_convexHull ℝ (Set.range A)).integral_mem hc
    (Filter.Eventually.of_forall fun x => subset_convexHull ℝ _ (Set.mem_range_self x)) hi

/-- On spaces with measurable singletons every point mass is available,
even for information functions without a global measurability hypothesis. -/
theorem achievable_eq [MeasurableSingletonClass X]
    (hc : IsClosed (convexHull ℝ (Set.range A))) :
    achievable A = convexHull ℝ (Set.range A) :=
  achievable_eq_of_points hc fun x =>
    ⟨Measure.dirac x, inferInstance, integrable_dirac (by finiteness), integral_dirac A x⟩

variable [TopologicalSpace X] [CompactSpace X] [OpensMeasurableSpace X]

omit [CompleteSpace E] in
/-- In a continuous compact design problem every probability design is admissible. -/
theorem mem_achievable (hA : Continuous A) (ν : Measure X) [IsProbabilityMeasure ν] :
    (∫ x, A x ∂ν) ∈ achievable A := by
  refine ⟨ν, inferInstance, ?_, rfl⟩
  exact integrableOn_univ.mp
    (hA.continuousOn.integrableOn_compact' isCompact_univ MeasurableSet.univ)

/-- Continuity on a compact design space also suffices to realize all points. -/
theorem achievable_eq_of_continuous (hA : Continuous A)
    (hc : IsClosed (convexHull ℝ (Set.range A))) :
    achievable A = convexHull ℝ (Set.range A) := by
  apply achievable_eq_of_points hc
  intro x
  have hm := mem_achievable hA (Measure.dirac x)
  rw [integral_dirac' A x (hA.stronglyMeasurable_of_support_subset_isCompact
    isCompact_univ (Set.subset_univ _))] at hm
  exact hm

end Kahle.Optimal
