import Conjectures.JointEntropy.PathBalanceMoments

/-! A finite Schwartz ensemble can be centered and brought to equal
variances and nonnegative covariance with unchanged total entropy.
Every Gaussian column remains Gaussian, in particular the residual
vacuum of the finite-energy approximants. -/

open Real MeasureTheory
noncomputable section
namespace JointEntropy.Path
open Quantum Quantum.Mixed Balance

variable {n : ℕ}

/-- Center, rescale reciprocally, and rotate by a quarter turn exactly
when the covariance is negative. The output is normalized even if some
of the input columns vanish. -/
theorem balance {f : Fin n → S} (hd : IsDensity (waves f).op) :
    ∃ g : Fin n → S,
      Moments g (√((waves f).vx * (waves f).vp)) |(waves f).cxp (domain f)| ∧
      sumEntropy g = sumEntropy f ∧
      ∀ i, IsGaussian (f i) → IsGaussian (g i) := by
  obtain ⟨a, ha, hx, hp⟩ := hd.balanced_scale ((waves f).hasEnergy hd (domain f))
  obtain ⟨ex, ep, _⟩ := (waves f).entries_eq hd (domain f)
  rw [← ex, ← ep] at hx hp
  let g := tri (inv_pos.mpr ha) 0 ∘ Balance.centered f
  have hm : Moments g (√((waves f).vx * (waves f).vp)) ((waves f).cxp (domain f)) :=
    squeeze_moments hd (inv_pos.mpr ha) (by rwa [inv_inv]) hp
  have hs : sumEntropy g = sumEntropy f :=
    (sumEntropy_tri (inv_pos.mpr ha) (density_displace _ _ hd)).trans (sumEntropy_displace _ _ f)
  have hg (i) (hi : IsGaussian (f i)) : IsGaussian (g i) :=
    (hi.displace _ _).tri _ _
  rcases le_total 0 ((waves f).cxp (domain f)) with h | h
  · rw [abs_of_nonneg h]
    exact ⟨g, hm, hs, hg⟩
  · rw [abs_of_nonpos h]
    exact ⟨physical ∘ g, hm.swap, (sumEntropy_physical _).trans hs, fun i hi => (hg i hi).physical⟩

/-- Input stated in the paper's wavefunction convention. -/
theorem balance_ensemble {u : Ensemble n} {f : Fin n → S}
    (hd : IsDensity u.op) (hu : ∀ i, (u i).InDomain) (hf : ∀ i, (u i).ψ = ⇑(f i)) :
    ∃ g : Fin n → S, Moments g (√(u.vx * u.vp)) |u.cxp hu| ∧
      sumEntropy g = entropy u.bornX + entropy u.bornP ∧
      ∀ i, IsGaussian (f i) → IsGaussian (g i) := by
  have hw := waves_eq hf
  subst u
  exact balance hd

/-- The normalized finite approximants have a distinguished Gaussian at
index zero even after balancing. -/
theorem balance_approx {ρ : H →L[ℂ] H} {u : ℕ → H} (h : IsExpansion ρ u) (k : ℕ) :
    ∃ g : Fin (k+2) → S,
      Moments g (√((approx u k).vx * (approx u k).vp)) |(approx u k).cxp (approx_domain u k)| ∧
      sumEntropy g = entropy (approx u k).bornX + entropy (approx u k).bornP ∧
      IsGaussian (g 0) := by
  choose f hf using approx_schwartz u k
  obtain ⟨g, hm, hs, hg⟩ := balance_ensemble (h.approx_density k) (approx_domain u k) hf
  exact ⟨g, hm, hs, hg 0 (gaussian_approx_zero h (hf 0))⟩





end JointEntropy.Path
