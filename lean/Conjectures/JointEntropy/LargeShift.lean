import Conjectures.JointEntropy.CovLimit
import Conjectures.JointEntropy.QuantumObservables

/-!
The unrestricted example in the introduction. Keep the three-photon seed at the
origin and translate the vacuum by (d,d). In particular the mixture itself is not
centered. The term from the product of the measured means is retained throughout.
-/

open Real MeasureTheory
noncomputable section
namespace JointEntropy.LargeShift
open Cov Quantum

def displaced (t d : ℝ) : Ensemble 3 := witness t (t^2) 0 0 d d

def density (t d : ℝ) (z : ℝ × ℝ) :=
  (1-t^2)*seedW t z + t^2*gauss (z-(d,d))

def between (t d : ℝ) := t^2*(1-t^2)*d^2
def diagonal (t d : ℝ) := internal t + between t d

theorem domain (t d : ℝ) (i : Fin 3) : (displaced t d i).InDomain :=
  witness_domain _ _ _ _ _ _ i

theorem as_mixture (t d : ℝ) : density t d = Cov.mixture 1 0 t (0,0) (d,d) := by
  funext z
  simp only [density, Cov.mixture, component, body, seed_zero, Prod.fst_sub, Prod.snd_sub,
    inv_one, one_mul, zero_mul, sub_zero]
  rfl

theorem seed_moments (t : ℝ) : Moments (seedW t) 0 0 (1/2+3*t) (1/2+3*t) 0 :=
  ⟨seedW_mass t, seedW_x t, seedW_p t, seedW_xx t, seedW_pp t, seedW_xp t⟩

/-- The nonzero mean of the displaced mixture and all raw second moments. -/
theorem moments (t d : ℝ) :
    Moments (density t d) (t^2*d) (t^2*d)
      (internal t + t^2*d^2) (internal t + t^2*d^2) (t^2*d^2) := by
  have hg : Moments gauss 0 0 (1/2) (1/2) 0 := by
    simpa [seed_zero] using seed_moments 0
  have hm := (seed_moments t).mix (hg.translate (d,d)) (t^2)
  unfold density internal
  convert hm using 1 <;> ring

theorem energy (t d : ℝ) :
    HasMoment (fun z => density t d z * ((z.1^2 + z.2^2 - 1)/2))
      (3*(1-t^2)*t + t^2*d^2) := by
  convert (moments t d).energy using 1
  unfold internal
  ring

theorem entries (t d : ℝ) :
    varianceX (density t d) = diagonal t d ∧ varianceP (density t d) = diagonal t d ∧
    covariance (density t d) = between t d := by
  have hm := moments t d
  simp only [varianceX, varianceP, covariance, hm.pos.2, hm.mom.2, hm.xx.2, hm.pp.2, hm.xp.2,
    diagonal, between]
  exact ⟨by ring, by ring, by ring⟩

theorem correction_eq (t d : ℝ) :
    correction (density t d) = information (diagonal t d) (diagonal t d) (between t d) := by
  obtain ⟨hx,hp,hc⟩ := entries t d
  rw [correction, hx, hp, hc]
  rfl

variable {t : ℝ} (ht : 0 < t) (h : t ≤ T) (d : ℝ)

include ht h

theorem positive (z : ℝ × ℝ) : 0 < density t d z :=
  add_pos (mul_pos (sub_pos.mpr (weight_lt ht h)) (seedW_pos ht h _))
    (mul_pos (sq_pos_of_pos ht) (gauss_pos _))

theorem wigner (x p : ℝ) : (displaced t d).wigner x p = ↑(density t d (x,p)) := by
  simpa only [displaced, density, sub_zero, Prod.fst_sub, Prod.snd_sub] using!
    witness_wigner ht h (sq_pos_of_pos ht) (weight_lt ht h) 0 0 d d x p

theorem position : (displaced t d).bornX = posLaw (density t d) := by
  simpa only [displaced, density, sub_zero] using!
    witness_position ht h (sq_pos_of_pos ht) (weight_lt ht h) 0 0 d d

theorem momentum : (displaced t d).bornP = momLaw (density t d) := by
  simpa only [displaced, density, sub_zero] using!
    witness_momentum ht h (sq_pos_of_pos ht) (weight_lt ht h) 0 0 d d

theorem symmetrized :
    Integrable (displaced t d).symXP ∧ (∫ x, (displaced t d).symXP x) = t^2*d^2 := by
  have hm := moments t d
  exact Ensemble.symXP_moment _ (fun i => (domain t d i).1) (wigner ht h d)
    hm.mass.1 hm.mom.1 hm.xp

/-- The last argument of Realizes is the raw symmetrized moment. -/
theorem realized (hd : d ≠ 0) : Realizes (displaced t d) (density t d) (t^2*d^2) :=
  ⟨witness_isDensity ht h (sq_pos_of_pos ht) (weight_lt ht h) 0 0 d d,
   witness_rank ht h (sq_pos_of_pos ht) (weight_lt ht h) 0 d hd.symm,
   wigner ht h d, position ht h d, momentum ht h d, fun i => (domain t d i).1,
   symmetrized ht h d⟩

theorem measured_moments :
    let u := displaced t d
    HasRaw u.bornX 0 1 ∧ HasRaw u.bornP 0 1 ∧
    HasRaw u.bornX 1 (t^2*d) ∧ HasRaw u.bornP 1 (t^2*d) ∧
    HasRaw u.bornX 2 (internal t + t^2*d^2) ∧ HasRaw u.bornP 2 (internal t + t^2*d^2) ∧
    u.symMoment (domain t d) = t^2*d^2 := by
  have hm := moments t d
  dsimp only
  rw [position ht h, momentum ht h, Ensemble.symMoment_eq]
  refine ⟨raw_position ?_, raw_momentum ?_, raw_position ?_, raw_momentum ?_,
    raw_position hm.xx, raw_momentum hm.pp, (symmetrized ht h d).2⟩
  · simpa only [pow_zero,mul_one] using hm.mass
  · simpa only [pow_zero,mul_one] using hm.mass
  · simpa only [pow_one] using hm.pos
  · simpa only [pow_one] using hm.mom

/-- The centered measured covariance adds the same quadratic term to all entries. -/
theorem measured_entries :
    (displaced t d).vx = diagonal t d ∧ (displaced t d).vp = diagonal t d ∧
    (displaced t d).cxp (domain t d) = between t d := by
  obtain ⟨_,_,hx,hp,hxx,hpp,hxp⟩ := measured_moments ht h d
  simp only [Ensemble.vx, Ensemble.vp, Ensemble.cxp, hx.2, hp.2, hxx.2, hpp.2, hxp,
    diagonal, between]
  exact ⟨by ring, by ring, by ring⟩

theorem measured_correction :
    (displaced t d).measuredCorrection (domain t d) = correction (density t d) := by
  obtain ⟨hx,hp,hc⟩ := measured_entries ht h d
  rw [Ensemble.measuredCorrection, hx, hp, hc, correction_eq]
  rfl

end JointEntropy.LargeShift
