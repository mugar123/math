import Conjectures.JointEntropy.MixedEntropy
import Conjectures.JointEntropy.MixedUncertainty
import Conjectures.JointEntropy.BarrierLimit
import Conjectures.JointEntropy.EnergyWitness

/-! Exact reduction of the all-state inequality to smooth, finite ensembles
with an explicit positive vacuum component. Neither direction assumes that
the Wigner distribution of the input is nonnegative. The finite inequality is
proved as Path.smooth_revised in PathRevised. -/
open Real MeasureTheory Filter Topology
open scoped SchwartzMap
noncomputable section
namespace JointEntropy
open Quantum Quantum.Mixed

namespace Quantum

def Revised (ρ : H →L[ℂ] H) : Prop :=
  vacEntropy + Cov.G (Cov.small (covEntry ρ Fock.X Fock.X)
    (covEntry ρ Fock.P Fock.P) (covEntry ρ Fock.X Fock.P)) ≤
  entropy (born ρ positionRep) + entropy (born ρ momentumRep)

def measuredDeficit (ρ : H →L[ℂ] H) : ℝ :=
  vacEntropy + Cov.information (covEntry ρ Fock.X Fock.X) (covEntry ρ Fock.P Fock.P)
    (covEntry ρ Fock.X Fock.P) - entropy (born ρ positionRep) - entropy (born ρ momentumRep)

def SmoothRevised : Prop :=
  ∀ (n : ℕ) (w : Ensemble (n+2)) (hw : ∀ i, (w i).InDomain),
    IsDensity w.op →
    (∀ i, ∃ s : 𝓢(ℝ,ℂ), (w i).ψ = ⇑s) →
    (∃ a : ℝ, 0 < a ∧ w 0 = vacuum.scale a) →
    vacEntropy + Cov.G (Cov.small w.vx w.vp (w.cxp hw)) ≤ entropy w.bornX + entropy w.bornP

theorem entropy_of_ae_eq {f g : ℝ → ℝ} (h : f =ᵐ[volume] g) : entropy f = entropy g := by
  apply integral_congr_ae
  filter_upwards [h] with x hx
  rw [hx]

theorem Ensemble.revised_iff {n : ℕ} (w : Ensemble n) (hd : IsDensity w.op)
    (hw : ∀ i, (w i).InDomain) :
    Revised w.op ↔ vacEntropy + Cov.G (Cov.small w.vx w.vp (w.cxp hw)) ≤
      entropy w.bornX + entropy w.bornP := by
  obtain ⟨hx,hp,hc⟩ := w.entries_eq hd hw
  rw [Revised, hx, hp, hc, entropy_of_ae_eq (w.born_position hd),
    entropy_of_ae_eq (w.born_momentum hd hw)]

variable {ρ : H →L[ℂ] H} {E : ℝ}

theorem IsDensity.revised_of_smooth (h : IsDensity ρ) (he : HasEnergy ρ E)
    (proof : SmoothRevised) : Revised ρ := by
  let u := columns ρ
  have hu : IsExpansion ρ u := h.columns_expansion
  obtain ⟨hx,hp,hc⟩ := hu.approx_entries he
  obtain ⟨hX,hP⟩ := hu.approx_entropies he
  have hm := (hx.mul hp).sqrt.sub hc.abs
  have hG := (Barrier.G_continuousAt (h.small_pos he)).tendsto.comp hm
  apply le_of_tendsto_of_tendsto' (hG.const_add vacEntropy) (hX.add hP)
  intro n
  exact proof n (approx u n) (approx_domain u n) (hu.approx_density n)
    (approx_schwartz u n) ⟨_,sqrt_pos_of_pos (hu.residual_pos n),approx_zero u n⟩

theorem all_states_iff_smooth :
    (∀ (σ : H →L[ℂ] H) (e : ℝ), IsDensity σ → HasEnergy σ e → Revised σ) ↔
    SmoothRevised := by
  constructor
  · intro h n w hw hd _ _
    exact (w.revised_iff hd hw).mp (h w.op _ hd (w.hasEnergy hd hw))
  · intro h σ e hd he
    exact hd.revised_of_smooth he h

theorem Revised.upper (h : Revised ρ) :
    measuredDeficit ρ ≤ Cov.optimum (covEntry ρ Fock.X Fock.X) (covEntry ρ Fock.P Fock.P)
      (covEntry ρ Fock.X Fock.P) := by
  unfold Revised at h
  unfold measuredDeficit Cov.optimum
  linarith only [h]

theorem Revised.necessary (h : Revised ρ) (hd : IsDensity ρ) (he : HasEnergy ρ E)
    (hp : 0 < measuredDeficit ρ) :
    covEntry ρ Fock.X Fock.P ≠ 0 ∧
    1/4 < covEntry ρ Fock.X Fock.X * covEntry ρ Fock.P Fock.P -
      (covEntry ρ Fock.X Fock.P)^2 :=
  (Cov.optimum_positive_iff (hd.determinant_bound he)).mp (hp.trans_le h.upper)

theorem Revised.energy_bound (h : Revised ρ) (hd : IsDensity ρ) (he : HasEnergy ρ E)
    {M : ℝ} (hm : 0 < M) (hcap : E ≤ M) : measuredDeficit ρ ≤ Energy.best M := by
  refine h.upper.trans (Energy.cap_bound (μ := mean ρ Fock.X) (ν := mean ρ Fock.P)
    hm ?_ (hd.variance_pos he).1 ?_)
  · linarith only [hd.covariance_trace he,hcap]
  · linarith only [hd.determinant_bound he]

end Quantum
end JointEntropy
