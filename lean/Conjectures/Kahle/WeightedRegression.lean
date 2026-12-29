import Conjectures.Kahle.FiniteDesign
import Conjectures.Kahle.ProbabilityDesign

/-! Rank-one information for regression with a nonnegative intensity.
The usual linear regression criterion is the special case of unit intensity. -/

noncomputable section
namespace Kahle.Optimal
open Matrix MeasureTheory

variable {X ι : Type*} {l : X → ℝ} {f : X → ι → ℝ}

/-- The elementary contribution λ(x) f(x) f(x)ᵀ. -/
def pointInfo (l : X → ℝ) (f : X → ι → ℝ) (x : X) : Matrix ι ι ℝ :=
  l x • vecMulVec (f x) (f x)

theorem pointInfo_psd [Fintype ι] (hl : ∀ x, 0 ≤ l x) (f : X → ι → ℝ) (x : X) :
    (pointInfo l f x).PosSemidef := by
  have hp : (vecMulVec (f x) (f x)).PosSemidef := by
    simpa using posSemidef_vecMulVec_self_star (f x)
  exact hp.smul (hl x)

theorem continuous_pointInfo [TopologicalSpace X] (hl : Continuous l) (hf : Continuous f) :
    Continuous (pointInfo l f) := by
  refine continuous_matrix fun i j => ?_
  exact hl.mul (((continuous_apply i).comp hf).mul ((continuous_apply j).comp hf))

variable [Fintype ι] [DecidableEq ι]

theorem dispersion_pointInfo (M : Matrix ι ι ℝ) (l : X → ℝ) (f : X → ι → ℝ) (x : X) :
    dispersion M (pointInfo l f x) = l x * (f x ⬝ᵥ (M⁻¹ *ᵥ f x)) := by
  rw [dispersion, pointInfo, Matrix.mul_smul, trace_smul, mul_vecMulVec, trace_vecMulVec,
    smul_eq_mul, dotProduct_comm]

variable [Nonempty ι]

/-- Regression version, for arbitrary settings and finite mixtures. -/
theorem regression_kieferWolfowitz (hl : ∀ x, 0 ≤ l x) {M : Matrix ι ι ℝ}
    (hm : M ∈ feasible (pointInfo l f)) (hu : IsUnit M) :
    DMax (pointInfo l f) M ↔
      ∀ x, l x * (f x ⬝ᵥ (M⁻¹ *ᵥ f x)) ≤ (Fintype.card ι : ℝ) := by
  rw [kieferWolfowitz (pointInfo_psd hl f) hm hu]
  simp only [dispersion_pointInfo]

/-- Regression version on a finite experimental space. -/
theorem finite_regression [Fintype X] (hl : ∀ x, 0 ≤ l x) {w : X → ℝ}
    (hw : w ∈ weights X) (hu : IsUnit (info (pointInfo l f) w)) :
    DOptimal (pointInfo l f) w ↔
      ∀ x, l x * (f x ⬝ᵥ ((info (pointInfo l f) w)⁻¹ *ᵥ f x)) ≤ (Fintype.card ι : ℝ) :=
  dOptimal_iff.trans (regression_kieferWolfowitz hl (info_mem _ hw) hu)

/-- Classical continuous regression version. The G criterion ranges over
all nonsingular probability designs and the D criterion over all probability
designs. Neither criterion restricts the competitor to the candidate support. -/
theorem compact_regression [TopologicalSpace X] [CompactSpace X]
    [MeasurableSpace X] [OpensMeasurableSpace X] (hl : Continuous l) (hf : Continuous f)
    (hp : ∀ x, 0 ≤ l x) {ν : Measure X} [IsProbabilityMeasure ν]
    (hu : IsUnit (meanInfo (pointInfo l f) ν)) :
    (DOptimalMeasure (pointInfo l f) ν ↔ GOptimalMeasure (pointInfo l f) ν) ∧
    (DOptimalMeasure (pointInfo l f) ν ↔ IsGreatest
      (Set.range fun x => l x * (f x ⬝ᵥ ((meanInfo (pointInfo l f) ν)⁻¹ *ᵥ f x)))
      (Fintype.card ι : ℝ)) ∧
    (DOptimalMeasure (pointInfo l f) ν ↔
      ∀ x, l x * (f x ⬝ᵥ ((meanInfo (pointInfo l f) ν)⁻¹ *ᵥ f x)) ≤ (Fintype.card ι : ℝ)) := by
  simpa only [dispersion_pointInfo] using
    measure_kieferWolfowitz (continuous_pointInfo hl hf) (pointInfo_psd hp f) hu

end Kahle.Optimal
