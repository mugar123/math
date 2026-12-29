import Conjectures.JointEntropy.MixedReduction
import Conjectures.JointEntropy.LowWitness

/-! Spectral energy, means, covariance and measured deficits of the
original witnesses, evaluated by the all-state definitions. -/
open Real MeasureTheory Filter Topology
noncomputable section
namespace JointEntropy.Cov
open Quantum Quantum.Mixed

variable {u : Ensemble 3} {w : ℝ × ℝ → ℝ} {X Y C : ℝ}

lemma Measured.rawX (g : Measured u w X Y C) (k : ℕ) :
    raw (born u.op positionRep) k = raw u.bornX k :=
  integral_congr_ae ((u.born_position g.density).mul EventuallyEq.rfl)

lemma Measured.rawP (g : Measured u w X Y C) (k : ℕ) :
    raw (born u.op momentumRep) k = raw u.bornP k :=
  integral_congr_ae ((u.born_momentum g.density g.domain).mul EventuallyEq.rfl)

theorem Measured.energy (g : Measured u w X Y C) : HasEnergy u.op ((X+Y-1)/2) := by
  have he := u.hasEnergy g.density g.domain
  have ht := g.density.energy_eq_raw he
  rw [g.rawX, g.rawP, g.secondX.2, g.secondP.2] at ht
  rwa [show (X+Y-1)/2 = ∑ i, Fock.energy (u i).ket by linarith only [ht]]

theorem Measured.centered (g : Measured u w X Y C) :
    mean u.op Fock.X = 0 ∧ mean u.op Fock.P = 0 := by
  rw [← (g.density.position_moments g.energy).1.2,
      ← (g.density.momentum_moments g.energy).1.2,
      g.rawX, g.rawP, g.meanX.2, g.meanP.2]
  exact ⟨rfl,rfl⟩

theorem Measured.entries (g : Measured u w X Y C) :
    covEntry u.op Fock.X Fock.X = X ∧ covEntry u.op Fock.P Fock.P = Y ∧
    covEntry u.op Fock.X Fock.P = C := by
  obtain ⟨hx,hp,hc⟩ := u.entries_eq g.density g.domain
  rw [← hx, ← hp, ← hc, g.cov, Ensemble.vx, Ensemble.vp, g.secondX.2, g.meanX.2,
    g.secondP.2,g.meanP.2]
  norm_num

theorem Measured.mixed_deficit (g : Measured u w X Y C) (hm : Moments w 0 0 X Y C) :
    measuredDeficit u.op = marginalDeficit w := by
  obtain ⟨hx,hp,hc⟩ := g.entries
  rw [measuredDeficit, hx,hp,hc, entropy_of_ae_eq (u.born_position g.density),
    entropy_of_ae_eq (u.born_momentum g.density g.domain), ← g.correction_eq, g.deficit_eq hm]

/-- A measured witness above any strictly suboptimal marginal target. -/
theorem spectral_witness (hx : 0 < X) (hc : C ≠ 0) (hd : 1/4 < X*Y-C^2)
    {r : ℝ} (hr : r < optimum X Y C) :
    ∃ (v : Ensemble 3) (f : ℝ × ℝ → ℝ),
      Measured v f X Y C ∧ Strict v f X Y C ∧ HasEnergy v.op ((X+Y-1)/2) ∧
      mean v.op Fock.X = 0 ∧ mean v.op Fock.P = 0 ∧
      covEntry v.op Fock.X Fock.X = X ∧ covEntry v.op Fock.P Fock.P = Y ∧
      covEntry v.op Fock.X Fock.P = C ∧
      max 0 r < measuredDeficit v.op := by
  obtain ⟨v,f,g,hs,_,_,hh⟩ := fixed_covariance_measured hx hc hd hr
  obtain ⟨h1,h2,h3⟩ := g.entries
  rw [g.deficit_eq hs.moments, ← g.mixed_deficit hs.moments] at hh
  exact ⟨v,f,g,hs,g.energy,g.centered.1,g.centered.2,h1,h2,h3,hh⟩

end JointEntropy.Cov
