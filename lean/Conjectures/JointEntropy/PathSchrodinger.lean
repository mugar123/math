import Conjectures.JointEntropy.PathSpatial
import Conjectures.JointEntropy.PathEval
import Conjectures.JointEntropy.PathEvolMoments
import Conjectures.JointEntropy.BBMSplitMixture

/-! The actual balanced trajectory, with the two entropy derivatives and
the initial uncertainty relation proved for the same quantum state. -/

open Real MeasureTheory Filter Topology
noncomputable section
namespace JointEntropy.Path
open Balance Barrier

variable {n : ℕ} {A c σ : ℝ}

theorem evolution (hA : 0 ≤ A) (f : ℝ → Fin n → S)
    (hd : ∀ u i, HasDerivAt (fun t => f t i) (speed A σ u (f u i)) u)
    (hm : ∀ u, Measurement A u σ (amp (f u)) (amp (D ∘ f u))) :
    Transport.Evolution A σ (fun u => amp (f u)) (fun u => amp (D ∘ f u))
      (fun u => amp (D ∘ D ∘ f u)) (fun u => amp (speed A σ u ∘ f u)) := by
  have hf (i) : Continuous (fun t => f t i) :=
    continuous_iff_continuousAt.mpr fun u => (hd u i).hasFDerivAt.continuousAt
  refine ⟨hm, fun u => amp_norm_integrable _, fun u => amp_hasDerivAt _,
    fun u x => eval_deriv (f := f) (g := speed A σ u ∘ f u) (hd u) x,
    fun u => amp_continuous _, ?_, ?_⟩
  · intro u x
    ext i
    exact speed_apply A σ u (f u i) x
  · exact path_dominated (f := f) (g := fun u => speed A σ u ∘ f u)
      hf (fun i => speed_continuous hA σ (hf i)) (fun _ _ _ => rfl) (fun _ _ _ => rfl)

theorem entropy_sum (f : ℝ → Fin n → S) (u : ℝ) :
    H (fun t => amp (f t)) u + H (fun t => amp (physical ∘ f t)) u =
    sumEntropy (f u) := by
  have hx : law (fun t => amp (f t)) u = (waves (f u)).bornX := funext (amp_bornX _)
  have hp : law (fun t => amp (physical ∘ f t)) u = (waves (f u)).bornP := funext (amp_bornP _)
  rw [H, H, hx, hp, sumEntropy]

theorem balanced_revised (hA : 0 ≤ A) {f : Fin n → S}
    (hm : Balance.Moments f (V A c) c) (hg : ∃ i, IsGaussian (f i)) :
    vacEntropy + Cov.G (m A c) ≤ sumEntropy f := by
  obtain ⟨i, hi⟩ := hg
  have hx := evolution (σ := 1) hA (propagated A c f) (propagated_deriv hA c f) (by
    intro u
    have h := hm.evol_time hA u
    exact amp_measurement h.mass h.xx h.pp ((one_mul _).trans h.xp)
      ⟨i, hi.evol _⟩)
  have hp := evolution (σ := -1) hA (fun t => physical ∘ propagated A c f t)
    (rotated_deriv hA c f) (by
      intro u
      have h := hm.physical_evol_time hA u
      exact amp_measurement h.mass h.xx h.pp (by unfold propagated; rw [h.xp]; ring)
        ⟨i, (hi.evol _).physical⟩)
  have hu (u : ℝ) : vacEntropy ≤ sumEntropy (propagated A c f u) := by
    apply BBM.ensemble_BBM (domain _)
    have h := (hm.evol_time hA u).mass
    rw [form_self] at h
    simp only [waves, Fock.asWave_ket]
    exact h
  have ha := Transport.sharp hA c hx hp (by rw [entropy_sum]; exact hu _)
  rw [entropy_sum] at ha
  have hend : propagated A c f c = f :=
    funext fun i => by simp only [propagated, Function.comp_apply, time_end, evol_zero]
  rwa [hend] at ha

end JointEntropy.Path
