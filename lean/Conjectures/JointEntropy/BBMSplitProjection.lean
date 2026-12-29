import Conjectures.JointEntropy.BBMSplitFinite
import Conjectures.JointEntropy.MixedBorn

/-! Identifying finite superpositions in the L² representation. The
physical Fourier isometry preserves every number cutoff and the energy
of every vector in that cutoff. -/

open Real MeasureTheory Set Finset
noncomputable section
namespace JointEntropy.BBM.Split

open Quantum

variable {N : ℕ} {u : H}

theorem projected_rep (h : Fock.proj N u = u) :
    Cut N (Fock.coeff u) ∧ vector N (Fock.coeff u) = u := by
  refine ⟨?_, (Fock.proj_apply N u).symm.trans h⟩
  intro j hj
  have he := Fock.coeff_proj N u j
  rw [h, ite_eq_right (not_le.mpr hj)] at he
  exact he

theorem momentum_vector (N : ℕ) (c : ℕ → ℂ) :
    Mixed.momentumRep (vector N c) = vector N (turn c) := by
  rw [← wave_ket]
  apply Lp.ext
  refine (Mixed.momentumRep_ae (wave_domain N c)).trans ?_
  rw [show (wave N c).momentum = _ from funext (wave_momentum N c)]
  exact (vector_ae N (turn c)).symm

theorem projected_momentum (h : Fock.proj N u = u) :
    Fock.proj N (Mixed.momentumRep u) = Mixed.momentumRep u ∧
    Fock.energy (Mixed.momentumRep u) = Fock.energy u := by
  obtain ⟨hc,he⟩ := projected_rep h
  have hp := momentum_vector N (Fock.coeff u)
  rw [he] at hp
  rw [hp]
  refine ⟨vector_proj hc.turn, ?_⟩
  have hk := cost_energy hc
  rw [he] at hk
  have ht := cost_energy hc.turn
  have hcost : cost N (turn (Fock.coeff u)) = cost N (Fock.coeff u) := by
    simp [cost,turn]
  rw [hcost, hk] at ht
  linarith only [ht]

theorem entropy_ae {f g : ℝ → ℂ} (h : f =ᵐ[volume] g) :
    entropy (fun x => ‖f x‖^2) = entropy (fun x => ‖g x‖^2) := by
  apply integral_congr_ae
  filter_upwards [h] with x hx
  rw [hx]

/-- Sharp uncertainty for the actual position and physical momentum
densities of any normalized vector fixed by a finite number projection. -/
theorem projected_uncertainty (h : Fock.proj N u = u) (hm : ‖u‖^2 = 1) :
    vacEntropy ≤ entropy (fun x => ‖u x‖^2) +
      entropy (fun p => ‖Mixed.momentumRep u p‖^2) := by
  obtain ⟨hc,he⟩ := projected_rep h
  have hs : mass N (Fock.coeff u) = 1 := by rw [← vector_norm, he, hm]
  have hu := finite_synth hc hs
  rw [← entropy_ae (vector_ae N (Fock.coeff u)), ← entropy_ae (vector_ae N (turn (Fock.coeff u))),
    ← momentum_vector, he] at hu
  exact hu






end JointEntropy.BBM.Split
