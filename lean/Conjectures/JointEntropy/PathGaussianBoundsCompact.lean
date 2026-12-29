import Conjectures.JointEntropy.PathGaussianBounds

/-! Compact families of Gaussian columns admit common bounds on their
centers, variances and logarithms. A common lower bound at zero is included
in the resulting lower Gaussian profile. -/

open Real MeasureTheory Set
open scoped SchwartzMap
noncomputable section
namespace JointEntropy.Path.Gaussian

variable {f : S} {K : Set S} {B : ℝ}

private theorem continuous_eval (x : ℝ) : Continuous (fun g : S => g x) :=
  ((BoundedContinuousFunction.evalCLM ℝ x).comp
    (SchwartzMap.toBoundedContinuousFunctionCLM ℝ ℝ ℂ)).continuous

private theorem quotient_continuousOn (hg : ∀ g ∈ K, IsGaussian g) (x : ℝ) :
    ContinuousOn (fun g => P g x / g x) K :=
  ((continuous_eval x).comp P.continuous).continuousOn.div (continuous_eval x).continuousOn
    (fun g h => (hg g h).ne_zero x)

theorem offset_continuousOn (hg : ∀ g ∈ K, IsGaussian g) :
    ContinuousOn offset K := quotient_continuousOn hg 0

theorem slope_continuousOn (hg : ∀ g ∈ K, IsGaussian g) :
    ContinuousOn slope K := (quotient_continuousOn hg 1).sub (offset_continuousOn hg)

theorem center_continuousOn (hg : ∀ g ∈ K, IsGaussian g) :
    ContinuousOn center K :=
  (Complex.continuous_im.comp_continuousOn (offset_continuousOn hg)).neg.div
    (Complex.continuous_im.comp_continuousOn (slope_continuousOn hg))
    (fun g h => (relation (hg g h)).2)

theorem variance_continuousOn (hg : ∀ g ∈ K, IsGaussian g) :
    ContinuousOn variance K :=
  ((continuousOn_const (c := (2 : ℝ))).mul
    (Complex.continuous_im.comp_continuousOn (slope_continuousOn hg))).inv₀
    (fun g h => mul_ne_zero (by norm_num : (2 : ℝ) ≠ 0) (relation (hg g h)).2)

theorem logSize_continuousOn (hg : ∀ g ∈ K, IsGaussian g) :
    ContinuousOn logSize K := by
  have hc : ContinuousOn (fun g : S => log (‖g 0‖^2)) K :=
    ((continuous_eval 0).norm.pow 2).continuousOn.log (fun g h => ((hg g h).density_pos 0).ne')
  exact (hc.abs.add (Complex.continuous_im.comp_continuousOn (slope_continuousOn hg)).abs).add
    (Complex.continuous_im.comp_continuousOn (offset_continuousOn hg)).abs

/-- All four quantities fit under a single continuous majorant. -/
def majorant (f : S) : ℝ :=
  |center f| + |variance f| + |(variance f)⁻¹| + logSize f

theorem majorant_nonneg (f : S) : 0 ≤ majorant f := by
  unfold majorant logSize
  positivity

theorem majorant_continuousOn (hg : ∀ g ∈ K, IsGaussian g) :
    ContinuousOn majorant K := by
  have hv := variance_continuousOn hg
  exact (((center_continuousOn hg).abs.add hv.abs).add
    (hv.inv₀ (fun g h => (variance_pos (hg g h)).ne')).abs).add (logSize_continuousOn hg)

/-- The bounds keep the weight in the column itself. -/
structure Bounds (f : S) (B : ℝ) : Prop where
  gaussian : IsGaussian f
  center_le : |center f| ≤ B
  variance_ge : B⁻¹ ≤ variance f
  variance_le : variance f ≤ B
  logarithm : ∀ y, |log (‖f y‖^2)| ≤ B * (1+y^2)

theorem bounds_of_le (hf : IsGaussian f) (hb : 0 < B) (h : majorant f ≤ B) :
    Bounds f B := by
  have hv := variance_pos hf
  unfold majorant at h
  rw [abs_of_pos hv, abs_of_pos (inv_pos.mpr hv)] at h
  have hl : 0 ≤ logSize f := by unfold logSize; positivity
  have hi := inv_pos.mpr hv
  have hc := abs_nonneg (center f)
  refine ⟨hf, by linarith, (inv_le_comm₀ hb hv).mpr (by linarith), by linarith, ?_⟩
  intro y
  exact (log_bound hf y).trans (mul_le_mul_of_nonneg_right (by linarith) (by positivity))

theorem Bounds.lower (h : Bounds f B) (y : ℝ) :
    exp (-B) * exp (-B*y^2) ≤ ‖f y‖^2 := by
  rw [← exp_add, ← exp_log (h.gaussian.density_pos y), Real.exp_le_exp]
  linarith only [(abs_le.mp (h.logarithm y)).1]

theorem Bounds.at_zero (h : Bounds f B) : exp (-B) ≤ ‖f 0‖^2 := by
  simpa using h.lower 0

/-- The parameter set may be empty. No lower bound on the Gaussian
weights is needed as an additional hypothesis. -/
theorem compact_bounds (hk : IsCompact K) (hg : ∀ g ∈ K, IsGaussian g) :
    ∃ B : ℝ, 0 < B ∧ ∀ g ∈ K, Bounds g B := by
  obtain ⟨C, hC⟩ := hk.exists_bound_of_continuousOn (majorant_continuousOn hg)
  refine ⟨|C|+1, by positivity, fun g h => bounds_of_le (hg g h) (by positivity) ?_⟩
  have hu := hC g h
  rw [Real.norm_of_nonneg (majorant_nonneg g)] at hu
  linarith only [hu, le_abs_self C]






end JointEntropy.Path.Gaussian
