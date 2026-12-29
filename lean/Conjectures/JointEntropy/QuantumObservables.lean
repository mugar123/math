import Conjectures.JointEntropy.QuantumDomain
import Conjectures.JointEntropy.QuantumRank
import Conjectures.JointEntropy.QuantumUnitary
import Conjectures.JointEntropy.Violation

/-! Section 1 in the Schrödinger representation, using both Born rules and
the Hilbert space quadratic form for the symmetrized covariance. -/

open Real MeasureTheory
open Complex (I)
noncomputable section
namespace JointEntropy.Quantum

/-- Raw moment of a measured law. -/
def raw (f : ℝ → ℝ) (n : ℕ) := ∫ x, f x * x^n
def HasRaw (f : ℝ → ℝ) (n : ℕ) (a : ℝ) :=
  Integrable (fun x => f x * x^n) ∧ raw f n = a

theorem raw_position {W : ℝ × ℝ → ℝ} {a : ℝ} {n : ℕ}
    (h : HasMoment (fun z => W z * z.1^n) a) : HasRaw (posLaw W) n a := by
  obtain ⟨hi, he⟩ := h
  rw [Measure.volume_eq_prod] at hi he
  rw [integral_prod _ hi] at he
  unfold HasRaw raw posLaw
  simpa only [integral_mul_const] using And.intro hi.integral_prod_left he

theorem raw_momentum {W : ℝ × ℝ → ℝ} {a : ℝ} {n : ℕ}
    (h : HasMoment (fun z => W z * z.2^n) a) : HasRaw (momLaw W) n a := by
  obtain ⟨hi, he⟩ := h
  rw [Measure.volume_eq_prod] at hi he
  rw [integral_prod_symm _ hi] at he
  unfold HasRaw raw momLaw
  simpa only [integral_mul_const] using And.intro hi.integral_prod_right he

namespace Ensemble

variable {n : ℕ} (u : Ensemble n)

def vx := raw u.bornX 2 - (raw u.bornX 1)^2
def vp := raw u.bornP 2 - (raw u.bornP 1)^2

def cxp (hd : ∀ i, (u i).InDomain) :=
  u.symMoment hd - raw u.bornX 1 * raw u.bornP 1

/-- Old covariance correction evaluated through the two quadrature measurements
and the real part of the L² inner product of Xψ and Pψ. -/
def measuredCorrection (hd : ∀ i, (u i).InDomain) :=
  log (u.vx * u.vp / (u.vx * u.vp - (u.cxp hd)^2)) / 2

end Ensemble

abbrev paperState := witness T P shift0 shift0 shift1 shift1

theorem paper_domain (i : Fin 3) : (paperState i).InDomain :=
  witness_domain _ _ _ _ _ _ i

theorem paper_X : paperState.bornX = posLaw mixW :=
  witness_position (show 0 < T by norm_num [T]) le_rfl (show 0 < P by norm_num [P])
    (by norm_num [P]) shift0 shift0 shift1 shift1

theorem paper_P : paperState.bornP = momLaw mixW :=
  witness_momentum (show 0 < T by norm_num [T]) le_rfl (show 0 < P by norm_num [P])
    (by norm_num [P]) shift0 shift0 shift1 shift1

theorem paper_wigner (x p : ℝ) : paperState.wigner x p = ↑(mixW (x,p)) :=
  witness_wigner (show 0 < T by norm_num [T]) le_rfl (show 0 < P by norm_num [P])
    (by norm_num [P]) shift0 shift0 shift1 shift1 x p

theorem paper_moments :
    HasRaw paperState.bornX 0 1 ∧ HasRaw paperState.bornP 0 1 ∧
    HasRaw paperState.bornX 1 0 ∧ HasRaw paperState.bornP 1 0 ∧
    HasRaw paperState.bornX 2 (b+1) ∧ HasRaw paperState.bornP 2 (b+1) ∧
    paperState.symMoment paper_domain = 1 := by
  rw [paper_X, paper_P, Ensemble.symMoment_eq]
  refine ⟨raw_position ?_, raw_momentum ?_, raw_position ?_, raw_momentum ?_,
    raw_position mixW_xx, raw_momentum mixW_pp, ?_⟩
  · simpa only [pow_zero, mul_one] using mixW_mass
  · simpa only [pow_zero, mul_one] using mixW_mass
  · simpa only [pow_one] using mixW_x
  · simpa only [pow_one] using mixW_p
  · exact (paperState.symXP_moment (fun i => (paper_domain i).1) paper_wigner
      mixW_mass.1 mixW_p.1 mixW_xp).2

theorem paper_covariance :
    paperState.vx = b+1 ∧ paperState.vp = b+1 ∧ paperState.cxp paper_domain = 1 := by
  obtain ⟨_, _, hx, hp, hxx, hpp, hxp⟩ := paper_moments
  simp only [Ensemble.vx, Ensemble.vp, Ensemble.cxp, hx.2, hp.2, hxx.2, hpp.2, hxp,
    zero_pow (by decide : (2:ℕ) ≠ 0), zero_mul, sub_zero, and_self]

theorem paper_correction :
    paperState.measuredCorrection paper_domain = correction mixW := by
  rw [Ensemble.measuredCorrection, paper_covariance.1, paper_covariance.2.1,
    paper_covariance.2.2, correction, mix_covariance.1, mix_covariance.2.1, mix_covariance.2.2]

/-- The measured laws and covariance give both strict violations for the
same positive rank-three operator on the single-mode Schrödinger space. -/
theorem simultaneous_measured :
    ∃ (ρ : Ensemble 3) (hd : ∀ i, (ρ i).InDomain) (W : ℝ × ℝ → ℝ),
      IsDensity ρ.op ∧ Module.finrank ℂ (LinearMap.range ρ.op.toLinearMap) = 3 ∧
      (∀ x p, ρ.wigner x p = ↑(W (x,p))) ∧ (∀ z, 0 < W z) ∧ HasMoment W 1 ∧
      ρ.bornX = posLaw W ∧ ρ.bornP = momLaw W ∧
      HasRaw ρ.bornX 0 1 ∧ HasRaw ρ.bornP 0 1 ∧
      HasRaw ρ.bornX 1 0 ∧ HasRaw ρ.bornP 1 0 ∧
      HasRaw ρ.bornX 2 (b+1) ∧ HasRaw ρ.bornP 2 (b+1) ∧ ρ.cxp hd = 1 ∧
      EntropyIntegrable W ∧ EntropyIntegrable ρ.bornX ∧ EntropyIntegrable ρ.bornP ∧
      9996593 / 10000000000000 < log (π * exp 1) - entropy W ∧
      2938857323 / 10000000000 < log (π * exp 1) + ρ.measuredCorrection hd - entropy ρ.bornX - entropy ρ.bornP := by
  have ht : 0 < T := by norm_num [T]
  have he : 0 < P := by norm_num [P]
  have he' : P < 1 := by norm_num [P]
  have hq : shift0 ≠ shift1 := by
    have hs : 0 < sep := by unfold sep; positivity
    unfold shift0 shift1
    intro h
    linarith
  obtain ⟨mx, mp, hx, hp, hxx, hpp, _⟩ := paper_moments
  refine ⟨paperState, paper_domain, mixW, witness_isDensity ht le_rfl he he' _ _ _ _,
    witness_rank ht le_rfl he he' _ _ hq, paper_wigner, mixW_pos, mixW_mass,
    paper_X, paper_P, mx, mp, hx, hp, hxx, hpp, paper_covariance.2.2, ?_⟩
  rw [paper_X, paper_P, paper_correction, Real.log_mul pi_pos.ne' (exp_pos _).ne', log_exp]
  exact phase_space_violation

end JointEntropy.Quantum
