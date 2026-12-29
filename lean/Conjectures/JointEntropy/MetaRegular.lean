import Conjectures.JointEntropy.MetaNecessity
import Conjectures.JointEntropy.MetaLimit

open Real MeasureTheory
noncomputable section
namespace JointEntropy.Cov
open Quantum

/-! The finite-ensemble determinant condition in terms of actual
quadrature variances and the Schrödinger representation of X and P. -/

variable {n : ℕ} (u : Ensemble n) (h : ∀ i, (u i).InDomain)
variable {w : ℝ × ℝ → ℝ} {μ ν X Y C : ℝ}

theorem measured_entries (hw : ∀ x p : ℝ, u.wigner x p = ↑(w (x,p)))
    (hm : Moments w μ ν X Y C) :
    u.vx = X-μ^2 ∧ u.vp = Y-ν^2 ∧ u.cxp h = C-μ*ν := by
  have h₁ : HasRaw (posLaw w) 1 μ := raw_position (by simpa only [pow_one] using hm.pos)
  have h₂ : HasRaw (momLaw w) 1 ν := raw_momentum (by simpa only [pow_one] using hm.mom)
  have hx : raw u.bornX 1 = μ := by
    refine Eq.trans ?_ h₁.2
    exact integral_congr_ae ((position_ae u hw hm.mass.1).mul (Filter.EventuallyEq.rfl))
  have hp := momentum_eq u h hw
  obtain ⟨xx,_,xp⟩ := form_moments u h hw hm
  rw [formXX_eq_raw] at xx
  simp only [Ensemble.vx,Ensemble.vp,Ensemble.cxp,hx,hp,xx,xp,h₂.2,(raw_momentum hm.pp).2,
    and_self]

include h in
theorem centered_positive (hd : IsDensity u.op)
    (hw : ∀ x p : ℝ, u.wigner x p = ↑(w (x,p))) (hm : Moments w μ ν X Y C) :
    0 < X-μ^2 := by
  have hs : ∀ i,(u.shift (-μ) (-ν) i).InDomain := fun i => (h i).shift (-μ) (-ν)
  rw [← (form_moments _ hs (centered_wigner u hw μ ν) hm.center).1]
  exact formXX_pos _ _ ((u.trace_shift (-μ) (-ν)).trans (density_trace u hd))

theorem determinant_necessary_measured (hd : IsDensity u.op)
    (hw : ∀ x p : ℝ, u.wigner x p = ↑(w (x,p))) (hm : Moments w μ ν X Y C)
    (hv : 0 < wignerDeficit w) :
    0 < u.vx ∧ 1/4 < u.vx * u.vp - (u.cxp h)^2 := by
  obtain ⟨xx,pp,xp⟩ := measured_entries u h hw hm
  rw [xx,pp,xp]
  exact ⟨centered_positive u h hd hw hm, determinant_necessary u h hd hw hm hv⟩

/-- For nonzero cross covariance, arbitrary finite regular ensembles with
absolutely integrable Wigner moments realize exactly the same prescribed
covariances for a simultaneous strict violation as the rank-three family. -/
theorem prescribed_regular_iff (hc : C ≠ 0) :
    (∃ (N : ℕ) (v : Ensemble N) (W : ℝ × ℝ → ℝ) (g : ∀ i, (v i).InDomain),
      IsDensity v.op ∧ (∀ x p : ℝ, v.wigner x p = ↑(W (x,p))) ∧ (∀ z, 0 < W z) ∧
      (∃ m k A B D : ℝ, Moments W m k A B D) ∧ v.vx = X ∧ v.vp = Y ∧ v.cxp g = C ∧
      EntropyIntegrable W ∧ EntropyIntegrable v.bornX ∧ EntropyIntegrable v.bornP ∧
      0 < wignerDeficit W ∧
      0 < vacEntropy + v.measuredCorrection g - entropy v.bornX - entropy v.bornP) ↔
    0 < X ∧ 1/4 < X*Y-C^2 := by
  constructor
  · rintro ⟨N,v,W,g,hd,hw,_,⟨m,k,A,B,D,hm⟩,hx,hy,hc',_,_,_,hv,_⟩
    rw [← hx, ← hy, ← hc']
    exact determinant_necessary_measured v g hd hw hm hv
  · rintro ⟨hx,hd⟩
    obtain ⟨v,W,g,hs,hi,hj,hv⟩ := fixed_covariance_measured hx hc hd (optimum_pos hc hd)
    refine ⟨3,v,W,g.domain,g.density,g.wigner,hs.positive,⟨0,0,X,Y,C,hs.moments⟩,?_,?_,
      g.cov,hs.jointInt,hi,hj,hs.joint,by simpa using hv⟩
    · simp [Ensemble.vx,g.secondX.2,g.meanX.2]
    · simp [Ensemble.vp,g.secondP.2,g.meanP.2]

end JointEntropy.Cov
