import Conjectures.JointEntropy.MixedProjectionLimit

/-!
# Entropy and measured moments of the photon projections

The trace-norm limit gives L¹ convergence of both densities. The common
energy cap controls both entropy tails. We identify these limits on the
operators and on their exact finite Schwartz realizations.
-/

open MeasureTheory InnerProductSpace Filter Topology
open scoped InnerProductSpace SchwartzMap
noncomputable section
namespace JointEntropy.Quantum
open Fock (Factor X)
open Mixed

variable {ρ : Operator} {E : ℝ} {U : H ≃ₗᵢ[ℂ] H} {A : H → H}

namespace IsDensity

theorem projected_bounds (h : IsDensity ρ) (he : HasEnergy ρ E) (n : ℕ) :
    EnergyBounds (born (projected ρ n) positionRep) E ∧
    EnergyBounds (born (projected ρ n) momentumRep) E := by
  obtain ⟨hx, hp⟩ := (h.projected_density n).energy_bounds (h.projected_hasEnergy n)
  exact ⟨hx.mono (h.projectedEnergy_le he n), hp.mono (h.projectedEnergy_le he n)⟩

/-- Continuity of the actual differential entropies for the normalized
projected operators with the prescribed vacuum weight. -/
theorem projected_entropies (h : IsDensity ρ) (he : HasEnergy ρ E) :
    Tendsto (fun n => entropy (born (projected ρ n) positionRep)) atTop
      (𝓝 (entropy (born ρ positionRep))) ∧
    Tendsto (fun n => entropy (born (projected ρ n) momentumRep)) atTop
      (𝓝 (entropy (born ρ momentumRep))) :=
  ⟨entropy_of_energy_limit (fun n => (h.projected_bounds he n).1)
      (h.born_integrable _) (h.projected_born_tendsto (fun _ => positionRep)),
    entropy_of_energy_limit (fun n => (h.projected_bounds he n).2)
      (h.born_integrable _) (h.projected_born_tendsto (fun _ => momentumRep))⟩

theorem projected_raw (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hA : Factor A) (hU : Diagonalizes U A) :
    Tendsto (fun n => raw (born (projected ρ n) U) 1) atTop (𝓝 (raw (born ρ U) 1)) ∧
    Tendsto (fun n => raw (born (projected ρ n) U) 2) atTop (𝓝 (raw (born ρ U) 2)) := by
  have hh (n) : HasRaw (born (projected ρ n) U) 1 (mean (projected ρ n) A) ∧
      HasRaw (born (projected ρ n) U) 2 (moment (projected ρ n) A A).re :=
    (h.projected_density n).columns_expansion.measured_moments (h.projected_hasEnergy n) hA hU
  have h₀ : HasRaw (born ρ U) 1 (mean ρ A) ∧ HasRaw (born ρ U) 2 (moment ρ A A).re :=
    h.columns_expansion.measured_moments he hA hU
  simp_rw [(hh _).1.2, (hh _).2.2, h₀.1.2, h₀.2.2]
  exact ⟨h.projected_mean_tendsto he hA,
    (Complex.continuous_re.tendsto _).comp (h.projected_moment_tendsto he hA hA)⟩

theorem photonEnsemble_laws (h : IsDensity ρ) (n : ℕ) :
    (photonEnsemble ρ n).bornX =ᵐ[volume] born (projected ρ n) positionRep ∧
    (photonEnsemble ρ n).bornP =ᵐ[volume] born (projected ρ n) momentumRep := by
  rw [← h.photonEnsemble_op n]
  exact ⟨((photonEnsemble ρ n).born_position (h.photonEnsemble_density n)).symm,
    ((photonEnsemble ρ n).born_momentum (h.photonEnsemble_density n)
      (photonEnsemble_domain ρ n)).symm⟩

private theorem raw_congr {f g : ℝ → ℝ} (h : f =ᵐ[volume] g) (k : ℕ) :
    raw f k = raw g k :=
  integral_congr_ae (h.mul EventuallyEq.rfl)

theorem photonEnsemble_raw (h : IsDensity ρ) (he : HasEnergy ρ E) :
    Tendsto (fun n => raw (photonEnsemble ρ n).bornX 1) atTop (𝓝 (raw (born ρ positionRep) 1)) ∧
    Tendsto (fun n => raw (photonEnsemble ρ n).bornX 2) atTop (𝓝 (raw (born ρ positionRep) 2)) ∧
    Tendsto (fun n => raw (photonEnsemble ρ n).bornP 1) atTop (𝓝 (raw (born ρ momentumRep) 1)) ∧
    Tendsto (fun n => raw (photonEnsemble ρ n).bornP 2) atTop (𝓝 (raw (born ρ momentumRep) 2)) := by
  simp_rw [fun n => raw_congr (h.photonEnsemble_laws n).1,
    fun n => raw_congr (h.photonEnsemble_laws n).2]
  have hx := h.projected_raw he .position position_diagonal
  exact ⟨hx.1, hx.2, h.projected_raw he .momentum momentum_diagonal⟩

theorem photonEnsemble_cross (h : IsDensity ρ) (he : HasEnergy ρ E) :
    Tendsto (fun n => (photonEnsemble ρ n).symMoment (photonEnsemble_domain ρ n)) atTop
      (𝓝 (moment ρ X Fock.P).re) := by
  have hc : Tendsto (fun n => (moment (projected ρ n) X Fock.P).re) atTop
      (𝓝 (moment ρ X Fock.P).re) :=
    (Complex.continuous_re.tendsto _).comp (h.projected_moment_tendsto he .position .momentum)
  refine hc.congr' (Eventually.of_forall fun n => ?_)
  rw [← h.photonEnsemble_op n]
  have hd := h.photonEnsemble_density n
  have hw := photonEnsemble_domain ρ n
  exact ((photonEnsemble ρ n).moment_eq_forms hd ((photonEnsemble ρ n).hasEnergy hd hw) hw).2.2

theorem photonEnsemble_entries (h : IsDensity ρ) (he : HasEnergy ρ E) :
    Tendsto (fun n => (photonEnsemble ρ n).vx) atTop (𝓝 (covEntry ρ X X)) ∧
    Tendsto (fun n => (photonEnsemble ρ n).vp) atTop (𝓝 (covEntry ρ Fock.P Fock.P)) ∧
    Tendsto (fun n => (photonEnsemble ρ n).cxp (photonEnsemble_domain ρ n)) atTop
      (𝓝 (covEntry ρ X Fock.P)) := by
  have hh (n) := (photonEnsemble ρ n).entries_eq (h.photonEnsemble_density n)
    (photonEnsemble_domain ρ n)
  simp_rw [(hh _).1, (hh _).2.1, (hh _).2.2, h.photonEnsemble_op]
  exact ⟨h.projected_covEntry_tendsto he .position .position,
    h.projected_covEntry_tendsto he .momentum .momentum,
    h.projected_covEntry_tendsto he .position .momentum⟩

private theorem entropy_congr {f g : ℝ → ℝ} (h : f =ᵐ[volume] g) :
    entropy f = entropy g := by
  apply integral_congr_ae
  filter_upwards [h] with x hx
  rw [hx]

theorem photonEnsemble_entropies (h : IsDensity ρ) (he : HasEnergy ρ E) :
    Tendsto (fun n => entropy (photonEnsemble ρ n).bornX) atTop
      (𝓝 (entropy (born ρ positionRep))) ∧
    Tendsto (fun n => entropy (photonEnsemble ρ n).bornP) atTop
      (𝓝 (entropy (born ρ momentumRep))) := by
  simp_rw [fun n => entropy_congr (h.photonEnsemble_laws n).1,
    fun n => entropy_congr (h.photonEnsemble_laws n).2]
  exact h.projected_entropies he

theorem photonEnsemble_traceNorm (h : IsDensity ρ) :
    Tendsto (fun n => traceNorm ((photonEnsemble ρ n).op - ρ)) atTop (𝓝 0) := by
  simp_rw [h.photonEnsemble_op]
  exact h.projected_traceNorm_tendsto

/-- Single sequence with the manuscript's exact compression, positive
vacuum component and all the convergence needed for passage to the limit. -/
theorem photon_approximation (h : IsDensity ρ) (he : HasEnergy ρ E) :
    ∃ (w : ∀ n : ℕ, Ensemble (n+2)) (hw : ∀ n i, (w n i).InDomain),
      (∀ n, IsDensity (w n).op ∧ HasEnergy (w n).op (projectedEnergy ρ n) ∧
        projectedEnergy ρ n ≤ E ∧
        (∃ a : ℝ, 0 < a ∧ w n 0 = vacuum.scale a) ∧
        ∀ i, Fock.proj n (w n i).ket = (w n i).ket ∧ ∃ s : 𝓢(ℝ,ℂ), (w n i).ψ = ⇑s) ∧
      (∀ᶠ n in atTop, 0 < photonMass ρ n ∧
        (w n).op = (1 - 1 / ((n : ℝ) + 1)) • ((photonMass ρ n)⁻¹ • compression ρ n) +
          (1 / ((n : ℝ) + 1)) • rankOne ℂ vacuum.ket vacuum.ket ∧
        w n 0 = vacuum.scale (Real.sqrt (1 / ((n : ℝ) + 1)))) ∧
      Tendsto (fun n => traceNorm ((w n).op - ρ)) atTop (𝓝 0) ∧
      Tendsto (projectedEnergy ρ) atTop (𝓝 E) ∧
      Tendsto (fun n => raw (w n).bornX 1) atTop (𝓝 (raw (born ρ positionRep) 1)) ∧
      Tendsto (fun n => raw (w n).bornP 1) atTop (𝓝 (raw (born ρ momentumRep) 1)) ∧
      Tendsto (fun n => raw (w n).bornX 2) atTop (𝓝 (raw (born ρ positionRep) 2)) ∧
      Tendsto (fun n => raw (w n).bornP 2) atTop (𝓝 (raw (born ρ momentumRep) 2)) ∧
      Tendsto (fun n => (w n).symMoment (hw n)) atTop (𝓝 (moment ρ X Fock.P).re) ∧
      Tendsto (fun n => (w n).vx) atTop (𝓝 (covEntry ρ X X)) ∧
      Tendsto (fun n => (w n).vp) atTop (𝓝 (covEntry ρ Fock.P Fock.P)) ∧
      Tendsto (fun n => (w n).cxp (hw n)) atTop (𝓝 (covEntry ρ X Fock.P)) ∧
      Tendsto (fun n => entropy (w n).bornX) atTop (𝓝 (entropy (born ρ positionRep))) ∧
      Tendsto (fun n => entropy (w n).bornP) atTop (𝓝 (entropy (born ρ momentumRep))) := by
  obtain ⟨hx, hx₂, hp, hp₂⟩ := h.photonEnsemble_raw he
  obtain ⟨hxx, hpp, hxp⟩ := h.photonEnsemble_entries he
  refine ⟨photonEnsemble ρ, photonEnsemble_domain ρ, ?_, ?_, h.photonEnsemble_traceNorm,
    h.projectedEnergy_tendsto he, hx, hp, hx₂, hp₂, h.photonEnsemble_cross he,
    hxx, hpp, hxp, h.photonEnsemble_entropies he⟩
  · intro n
    exact ⟨h.photonEnsemble_density n, by rw [h.photonEnsemble_op]; exact h.projected_hasEnergy n,
      h.projectedEnergy_le he n,
      ⟨_, Real.sqrt_pos_of_pos (photonVacuum_pos ρ n), photonEnsemble_zero ρ n⟩,
      fun i => ⟨photonEnsemble_support ρ n i, photonEnsemble_schwartz ρ n i⟩⟩
  · filter_upwards [h.projected_eventually, h.photonEnsemble_eventually] with n hn hv
    exact ⟨hn.1, (h.photonEnsemble_op n).trans hn.2.2, hv⟩

end IsDensity









end JointEntropy.Quantum
