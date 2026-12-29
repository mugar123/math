import Conjectures.JointEntropy.PathGaussianBoundsLaws
import Conjectures.JointEntropy.PathUnitaryFlow
import Conjectures.JointEntropy.PathTime

/-! Compact-time estimates for the actual evolution. Taking the union
of the two compact images gives the same constants on both measured axes. -/

open Real MeasureTheory Set
noncomputable section
namespace JointEntropy.Path
open Gaussian Balance

variable {n : ℕ} {f : Fin n → S} {i : Fin n} {K : Set ℝ} {A : ℝ}

private def bothAxes (K : Set ℝ) (f : Fin n → S) : Set (Fin n → S) :=
  ((fun r => evol r ∘ f) '' K) ∪ ((fun r => physical ∘ (evol r ∘ f)) '' K)

private theorem bothAxes_compact (hk : IsCompact K) (f : Fin n → S) :
    IsCompact (bothAxes K f) :=
  (hk.image (continuous_pi fun j => continuous_evol (f j))).union
    (hk.image (continuous_pi fun j => physical.continuous.comp (continuous_evol (f j))))

/-- Gaussian column bounds include a common positive lower bound at zero,
bounded center, and variance bounded above and away from zero. -/
theorem evol_gaussian_bounds (hk : IsCompact K) (hg : IsGaussian (f i)) :
    ∃ B : ℝ, 0 < B ∧ ∀ r ∈ K,
      MarginalBounds (evol r ∘ f) i B ∧ MarginalBounds (physical ∘ (evol r ∘ f)) i B := by
  have hc : ∀ g ∈ bothAxes K f, IsGaussian (g i) := by
    rintro _ (⟨r, _, rfl⟩ | ⟨r, _, rfl⟩)
    · exact hg.evol r
    · exact (hg.evol r).physical
  obtain ⟨B, hb, h⟩ := compact_marginals (bothAxes_compact hk f) hc
  exact ⟨B, hb, fun r hr => ⟨h _ (Or.inl ⟨r, hr, rfl⟩), h _ (Or.inr ⟨r, hr, rfl⟩)⟩⟩

/-- Uniform Gaussian lower bounds, upper bounds and quadratic bounds on
the logarithms for the concrete position and momentum densities. -/
theorem evol_marginal_bounds (hk : IsCompact K) (hg : IsGaussian (f i)) :
    ∃ a b M : ℝ, 0 < a ∧ 0 < b ∧ 0 < M ∧ ∀ r ∈ K, ∀ y : ℝ,
      let w := waves (evol r ∘ f)
      w.bornX y ∈ Icc (a * exp (-b*y^2)) M ∧
      w.bornP y ∈ Icc (a * exp (-b*y^2)) M ∧
      |log (w.bornX y)| ≤ M*(1+y^2) ∧ |log (w.bornP y)| ≤ M*(1+y^2) := by
  obtain ⟨B, hb, h⟩ := evol_gaussian_bounds hk hg
  refine ⟨exp (-B), B, B, exp_pos _, hb, hb, ?_⟩
  intro r hr y
  obtain ⟨hx, hp⟩ := h r hr
  dsimp only
  rw [bornX_eq, bornP_eq]
  exact ⟨⟨hx.lower y, hx.upper y⟩, ⟨hp.lower y, hp.upper y⟩, hx.logarithm y, hp.logarithm y⟩

/-- The covariance time change in Section 3 on the entire comparison
interval, including the two endpoints. -/
theorem gaussian_path_bounds (hA : 0 ≤ A) (c : ℝ) (hg : IsGaussian (f i)) :
    ∃ a b M : ℝ, 0 < a ∧ 0 < b ∧ 0 < M ∧ ∀ u ∈ Icc A c, ∀ y : ℝ,
      let w := waves (evol (time A c u) ∘ f)
      w.bornX y ∈ Icc (a * exp (-b*y^2)) M ∧
      w.bornP y ∈ Icc (a * exp (-b*y^2)) M ∧
      |log (w.bornX y)| ≤ M*(1+y^2) ∧ |log (w.bornP y)| ≤ M*(1+y^2) := by
  have ht : Continuous (time A c) :=
    continuous_iff_continuousAt.mpr fun u => (time_deriv hA c u).continuousAt
  obtain ⟨a, b, M, ha, hb, hM, h⟩ :=
    evol_marginal_bounds ((isCompact_Icc (a := A) (b := c)).image ht) hg
  exact ⟨a, b, M, ha, hb, hM, fun u hu => h _ (mem_image_of_mem _ hu)⟩

/-- Both densities decay faster than any fixed power, uniformly on
compact time intervals, for arbitrary finite Schwartz ensembles. -/
theorem evol_marginal_decay (hk : IsCompact K) (f : Fin n → S) (k : ℕ) :
    ∃ B : ℝ, 0 < B ∧ ∀ r ∈ K, ∀ y : ℝ,
      let w := waves (evol r ∘ f)
      (1+(|y|^k)^2) * w.bornX y ≤ B ∧ (1+(|y|^k)^2) * w.bornP y ≤ B := by
  obtain ⟨B, hb, h⟩ := compact_decay (bothAxes_compact hk f) k
  refine ⟨B, hb, ?_⟩
  intro r hr y
  dsimp only
  rw [bornX_eq, bornP_eq]
  exact ⟨h _ (Or.inl ⟨r, hr, rfl⟩) y, h _ (Or.inr ⟨r, hr, rfl⟩) y⟩






end JointEntropy.Path
