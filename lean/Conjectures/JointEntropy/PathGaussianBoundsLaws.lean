import Conjectures.JointEntropy.PathGaussianBoundsMoments
import Conjectures.JointEntropy.PathBalanceLaw

/-! Compact families of finite Schwartz ensembles have uniformly rapidly
decaying measured densities. One nonzero Gaussian column gives a common
lower profile and controls both signs of the logarithm. -/

open Real MeasureTheory Set
open scoped SchwartzMap
noncomputable section
namespace JointEntropy.Path.Gaussian
open Balance

variable {n : ℕ} {K : Set (Fin n → S)} {f : Fin n → S} {i : Fin n} {B : ℝ}

/-- Sum of squared seminorms detecting the spatial weight of order k. -/
def ceiling (k : ℕ) (f : Fin n → S) : ℝ :=
  ∑ j, (SchwartzMap.seminorm ℝ k 0 (f j))^2

theorem ceiling_continuous (k : ℕ) : Continuous (ceiling (n := n) k) := by
  apply continuous_finsetSum
  intro j _
  exact (((schwartz_withSeminorms ℝ ℝ ℂ).continuous_seminorm (k,0)).comp
    (continuous_apply j)).pow 2

theorem weighted_law_le (k : ℕ) (f : Fin n → S) (y : ℝ) :
    (|y|^k)^2 * law f y ≤ ceiling k f := by
  rw [law, ceiling, Finset.mul_sum]
  apply Finset.sum_le_sum
  intro j _
  rw [← mul_pow, ← Real.norm_eq_abs]
  exact pow_le_pow_left₀ (by positivity) (SchwartzMap.norm_pow_mul_le_seminorm ℝ (f j) k y) 2

theorem law_le (f : Fin n → S) (y : ℝ) : law f y ≤ ceiling 0 f := by
  simpa only [pow_zero, one_pow, one_mul] using weighted_law_le 0 f y

/-- Uniform rapid decay over a compact set of ensembles, at every
prescribed order. No Gaussian component is required for the upper bound. -/
theorem compact_decay (hk : IsCompact K) (k : ℕ) :
    ∃ B : ℝ, 0 < B ∧ ∀ g ∈ K, ∀ y : ℝ, (1+(|y|^k)^2) * law g y ≤ B := by
  have hc := (ceiling_continuous (n := n) 0).add (ceiling_continuous k)
  obtain ⟨C, hC⟩ := hk.exists_bound_of_continuousOn hc.continuousOn
  refine ⟨|C|+1, by positivity, ?_⟩
  intro g h y
  have hb := hC g h
  rw [Real.norm_eq_abs, Pi.add_apply] at hb
  rw [add_mul, one_mul]
  exact (add_le_add (law_le g y) (weighted_law_le k g y)).trans
    ((le_abs_self _).trans (hb.trans ((le_abs_self C).trans (le_add_of_nonneg_right zero_le_one))))

theorem Bounds.mono {g : S} {C : ℝ} (h : Bounds g B) (hb : 0 < B) (hc : B ≤ C) :
    Bounds g C :=
  ⟨h.gaussian, h.center_le.trans hc, ((inv_le_inv₀ (hb.trans_le hc) hb).mpr hc).trans h.variance_ge,
    h.variance_le.trans hc, fun y => (h.logarithm y).trans
      (mul_le_mul_of_nonneg_right hc (by positivity))⟩

/-- B controls the full measured law and the selected column simultaneously. -/
structure MarginalBounds (f : Fin n → S) (i : Fin n) (B : ℝ) : Prop where
  pos : 0 < B
  column : Bounds (f i) B
  upper : ∀ y, law f y ≤ B

theorem column_le (f : Fin n → S) (i : Fin n) (y : ℝ) : ‖f i y‖^2 ≤ law f y :=
  Finset.single_le_sum (f := fun j => ‖f j y‖^2) (fun _ _ => sq_nonneg _) (Finset.mem_univ _)

theorem MarginalBounds.lower (h : MarginalBounds f i B) (y : ℝ) :
    exp (-B) * exp (-B*y^2) ≤ law f y :=
  (h.column.lower y).trans (column_le f i y)

theorem MarginalBounds.positive (h : MarginalBounds f i B) (y : ℝ) : 0 < law f y :=
  (h.column.gaussian.density_pos y).trans_le (column_le f i y)

theorem MarginalBounds.logarithm (h : MarginalBounds f i B) (y : ℝ) :
    |log (law f y)| ≤ B*(1+y^2) := by
  apply abs_le.mpr
  constructor
  · exact (abs_le.mp (h.column.logarithm y)).1.trans
      (log_le_log (h.column.gaussian.density_pos y) (column_le f i y))
  · linarith only [log_le_sub_one_of_pos (h.positive y), h.upper y,
      mul_nonneg h.pos.le (sq_nonneg y)]

/-- The selected column can have any positive weight varying continuously
on the compact family. -/
theorem compact_marginals (hk : IsCompact K) (hg : ∀ g ∈ K, IsGaussian (g i)) :
    ∃ B : ℝ, 0 < B ∧ ∀ g ∈ K, MarginalBounds g i B := by
  have hp : Continuous (fun g : Fin n → S => g i) := continuous_apply i
  obtain ⟨A, ha, hA⟩ := compact_bounds (hk.image hp) (by
    rintro _ ⟨g, h, rfl⟩
    exact hg g h)
  obtain ⟨C, hC⟩ := hk.exists_bound_of_continuousOn (ceiling_continuous 0).continuousOn
  have hb : 0 < A + |C| := by positivity
  refine ⟨_, hb, ?_⟩
  intro g h
  have hc := hC g h
  rw [Real.norm_eq_abs] at hc
  refine ⟨hb, (hA _ (mem_image_of_mem _ h)).mono ha (le_add_of_nonneg_right (abs_nonneg _)), ?_⟩
  intro y
  exact (law_le g y).trans ((le_abs_self _).trans (hc.trans
    ((le_abs_self C).trans (le_add_of_nonneg_left ha.le))))


end JointEntropy.Path.Gaussian
