import Conjectures.JointEntropy.CovPath

/-! The enclosing class of all finite ensembles. No restriction is imposed
on the means, rank or number of ensemble vectors. -/

open Real MeasureTheory
noncomputable section
namespace JointEntropy.Cov
open Quantum

/-- All the displayed conditions are properties of the ensemble, Wigner
density or entropy integrals. Means need not vanish. -/
structure FiniteAt {n : ℕ} (u : Ensemble n) (w : ℝ × ℝ → ℝ) (X Y C : ℝ) : Prop where
  density : IsDensity u.op
  wigner : ∀ x p : ℝ, u.wigner x p = ↑(w (x,p))
  position : u.bornX = posLaw w
  momentum : u.bornP = momLaw w
  positive : ∀ z, 0 < w z
  moments : ∃ q k : ℝ, Moments w q k (X+q^2) (Y+k^2) (C+q*k)
  jointInt : EntropyIntegrable w
  posInt : EntropyIntegrable (posLaw w)
  momInt : EntropyIntegrable (momLaw w)
  joint : 0 < wignerDeficit w
  marginal : 0 < marginalDeficit w

theorem Strict.finiteAt {u : Ensemble 3} {w : ℝ × ℝ → ℝ} {X Y C : ℝ}
    (h : Strict u w X Y C) : FiniteAt u w X Y C := by
  refine ⟨h.quantum.density,h.quantum.wigner,h.quantum.position,h.quantum.momentum,h.positive,
    ⟨0,0,?_⟩,h.jointInt,h.posInt,h.momInt,h.joint,h.marginal⟩
  simpa using h.moments

theorem FiniteAt.entries {n : ℕ} {u : Ensemble n} {w : ℝ × ℝ → ℝ} {X Y C : ℝ}
    (h : FiniteAt u w X Y C) : varianceX w = X ∧ varianceP w = Y ∧ covariance w = C := by
  obtain ⟨q,k,m⟩ := h.moments
  simp [varianceX,varianceP,covariance,m.xx.2,m.pp.2,m.xp.2,m.pos.2,m.mom.2]

theorem FiniteAt.corrected {n : ℕ} {u : Ensemble n} {w : ℝ × ℝ → ℝ} {X Y C : ℝ}
    (h : FiniteAt u w X Y C) : correction w = information X Y C := by
  rw [correction,h.entries.1,h.entries.2.1,h.entries.2.2]
  rfl

theorem FiniteAt.ceiling {n : ℕ} {u : Ensemble n} {w : ℝ × ℝ → ℝ} {X Y C : ℝ}
    (h : FiniteAt u w X Y C) : marginalDeficit w ≤ 1 + information X Y C := by
  obtain ⟨q,k,m⟩ := h.moments
  have h₁ := entropy_floor h.positive m.mass h.jointInt h.wigner h.position
  have h₂ := subadditivity h.positive m.mass h.jointInt h.posInt h.momInt
  rw [marginalDeficit, h.corrected, vacEntropy]
  linarith only [h₁,h₂]

def finiteValues (X Y C : ℝ) : Set ℝ :=
  {r | ∃ (n : ℕ) (u : Ensemble n) (w : ℝ × ℝ → ℝ), FiniteAt u w X Y C ∧ marginalDeficit w = r}

theorem finiteValues_bounded (X Y C : ℝ) : BddAbove (finiteValues X Y C) := by
  refine ⟨1 + information X Y C,?_⟩
  rintro r ⟨n,u,w,hs,rfl⟩
  exact hs.ceiling

end JointEntropy.Cov
