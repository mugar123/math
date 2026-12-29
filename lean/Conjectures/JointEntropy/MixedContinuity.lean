import Conjectures.JointEntropy.MixedTraceMeasure
import Conjectures.JointEntropy.MixedEntropy

/-! Entropy continuity under a uniform energy bound. -/
open Real MeasureTheory Filter Topology
noncomputable section
namespace JointEntropy.Quantum
open Mixed

variable {ρ : H →L[ℂ] H} {σ : ℕ → H →L[ℂ] H} {e : ℕ → ℝ} {M : ℝ}

theorem IsDensity.entropy_continuity (h : IsDensity ρ) (hs : ∀ n, IsDensity (σ n))
    (he : ∀ n, HasEnergy (σ n) (e n)) (hb : ∀ n, e n ≤ M)
    (ht : Tendsto (fun n => traceNorm (σ n - ρ)) atTop (𝓝 0)) :
    EntropyIntegrable (born ρ positionRep) ∧ EntropyIntegrable (born ρ momentumRep) ∧
    Tendsto (fun n => entropy (born (σ n) positionRep)) atTop (𝓝 (entropy (born ρ positionRep))) ∧
    Tendsto (fun n => entropy (born (σ n) momentumRep)) atTop (𝓝 (entropy (born ρ momentumRep))) := by
  have hx := h.born_tendsto_of_traceNorm hs ht (fun _ => positionRep)
  have hp := h.born_tendsto_of_traceNorm hs ht (fun _ => momentumRep)
  have hX (n) := ((hs n).energy_bounds (he n)).1.mono (hb n)
  have hP (n) := ((hs n).energy_bounds (he n)).2.mono (hb n)
  exact ⟨(EnergyBounds.of_tendsto hX (h.born_integrable _) hx).entropy,
    (EnergyBounds.of_tendsto hP (h.born_integrable _) hp).entropy,
    entropy_of_energy_limit hX (h.born_integrable _) hx,
    entropy_of_energy_limit hP (h.born_integrable _) hp⟩

end JointEntropy.Quantum
