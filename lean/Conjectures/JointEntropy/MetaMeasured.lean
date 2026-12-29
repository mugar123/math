import Conjectures.JointEntropy.MetaDomain
import Conjectures.JointEntropy.CovQuantum
import Conjectures.JointEntropy.QuantumObservables

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace ENNReal
noncomputable section
namespace JointEntropy.Cov
open Quantum

/-! The prescribed covariance and correction in terms of actual quadrature
laws and the Hilbert space symmetrized form. -/

variable {a t X Y C m b x y : ℝ}

theorem state_domain (ha : 0 < a) (b t : ℝ) (d e : ℝ × ℝ) (i : Fin 3) :
    (state ha b t d e i).InDomain :=
  lift_domain ha b (witness_domain _ _ _ _ _ _ i)

/-- A finite ensemble with a genuine L² position and momentum vector for each
pure component, and the same quadrature moments as the Wigner density. -/
structure Measured (u : Ensemble 3) (w : ℝ × ℝ → ℝ) (X Y C : ℝ) : Prop
    extends Realizes u w C where
  domain : ∀ i, (u i).InDomain
  massX : HasRaw u.bornX 0 1
  massP : HasRaw u.bornP 0 1
  meanX : HasRaw u.bornX 1 0
  meanP : HasRaw u.bornP 1 0
  secondX : HasRaw u.bornX 2 X
  secondP : HasRaw u.bornP 2 Y
  cov : u.cxp domain = C

theorem Realizes.measured {u : Ensemble 3} {w : ℝ × ℝ → ℝ} (h : Realizes u w C)
    (hd : ∀ i, (u i).InDomain) (hm : Moments w 0 0 X Y C) : Measured u w X Y C := by
  have hx : HasRaw u.bornX 1 0 := by
    rw [h.position]
    exact raw_position (by simpa only [pow_one] using hm.pos)
  have hp : HasRaw u.bornP 1 0 := by
    rw [h.momentum]
    exact raw_momentum (by simpa only [pow_one] using hm.mom)
  refine ⟨h, hd, ?_, ?_, hx, hp, ?_, ?_, ?_⟩
  · rw [h.position]
    exact raw_position (by simpa only [pow_zero,mul_one] using hm.mass)
  · rw [h.momentum]
    exact raw_momentum (by simpa only [pow_zero,mul_one] using hm.mass)
  · rw [h.position]
    exact raw_position hm.xx
  · rw [h.momentum]
    exact raw_momentum hm.pp
  · rw [Ensemble.cxp, hx.2, hp.2, zero_mul, sub_zero, Ensemble.symMoment_eq, h.cross.2]

theorem Measured.correction_eq {u : Ensemble 3} {w : ℝ × ℝ → ℝ} (h : Measured u w X Y C) :
    u.measuredCorrection h.domain = information X Y C := by
  simp only [Ensemble.measuredCorrection, Ensemble.vx, Ensemble.vp, h.cov, h.secondX.2,
    h.secondP.2, h.meanX.2, h.meanP.2, zero_pow (by decide : (2:ℕ) ≠ 0), sub_zero,
    information]

theorem Measured.deficit_eq {u : Ensemble 3} {w : ℝ × ℝ → ℝ} (h : Measured u w X Y C)
    (hm : Moments w 0 0 X Y C) :
    vacEntropy + u.measuredCorrection h.domain - entropy u.bornX - entropy u.bornP =
      marginalDeficit w := by
  rw [h.correction_eq, h.position, h.momentum, marginalDeficit, hm.corrected]

/-- Every admissible matrix decomposition yields the prescribed covariance
on the state, including the L² inner product for the symmetrized entry. -/
theorem family_measured (ht : 0 < t) (h : t ≤ T) (s : Split X Y C m (internal t) a b x y) :
    ∃ u : Ensemble 3, Measured u (family a b t x y) X Y C := by
  let d := along (leftShift (t^2)) x y
  let e := along (rightShift (t^2)) x y
  have hne : d.1 ≠ e.1 := shift_ne (sq_pos_of_pos ht) (weight_lt ht h) s.displaced
  have hw := state_wigner s.scale ht h b d e
  have hd := state_domain s.scale b t d e
  have hm := family_moments ht h s
  have hf : ∀ i, Differentiable ℝ (state s.scale b t d e i).ψ := fun i => (hd i).1
  refine ⟨state s.scale b t d e, Realizes.measured ?_ hd hm⟩
  exact ⟨state_density s.scale ht h b d e, state_rank s.scale ht h b d e hne,
    hw, state_x s.scale ht h b d e, state_p s.scale ht h b d e, hf,
    Ensemble.symXP_moment _ hf hw hm.mass.1 hm.mom.1 hm.xp⟩

end JointEntropy.Cov
