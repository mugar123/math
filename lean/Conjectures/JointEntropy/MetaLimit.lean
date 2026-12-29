import Conjectures.JointEntropy.MetaMeasured
import Conjectures.JointEntropy.MetaIntertwine
import Conjectures.JointEntropy.CovLimit

open Real MeasureTheory Filter Topology
open Complex (I)
open scoped ComplexConjugate InnerProductSpace ENNReal
noncomputable section
namespace JointEntropy.Cov
open Quantum

/-! Section 2's lower construction with the quadrature Born laws and
L² inner products in the statement of the inequality. -/

variable {X Y C r : ℝ}

/-- Every target below the limiting value is exceeded by an ensemble in
the form domain, of rank three with everywhere positive Wigner density. -/
theorem fixed_covariance_measured (hx : 0 < X) (hc : C ≠ 0)
    (hd : 1/4 < X*Y-C^2) (hr : r < optimum X Y C) :
    ∃ (u : Ensemble 3) (w : ℝ × ℝ → ℝ) (h : Measured u w X Y C),
      Strict u w X Y C ∧ EntropyIntegrable u.bornX ∧ EntropyIntegrable u.bornP ∧
      max 0 r < vacEntropy + u.measuredCorrection h.domain - entropy u.bornX - entropy u.bornP := by
  have hm := (marginal_lower_limit (show 0 < X*Y-C^2 by linarith)).eventually_const_lt hr
  have ht := Ioc_mem_nhdsGT (show 0 < T by norm_num [T])
  obtain ⟨t, ⟨a,b,x,y,_,s,hs,_,hb⟩, ht', htm⟩ :=
    ((eventual_fixed_covariance hx hc hd).and (Filter.eventually_mem_set.mpr ht |>.and hm)).exists
  obtain ⟨u,hu⟩ := family_measured ht'.1 ht'.2 s
  refine ⟨u, family a b t x y, hu, ⟨hu.toRealizes, hs.positive, hs.moments, hs.jointInt,
    hs.posInt, hs.momInt, hs.joint, hs.marginal⟩, ?_, ?_, ?_⟩
  · rw [hu.position]
    exact hs.posInt
  · rw [hu.momentum]
    exact hs.momInt
  · rw [hu.deficit_eq hs.moments]
    exact max_lt hs.marginal (htm.trans_le hb)

/-- Exact positive mean photon number, evaluated using the actual Born moments. -/
theorem exact_energy_measured {E : ℝ} (hE : 0 < E) :
    ∃ (u : Ensemble 3) (w : ℝ × ℝ → ℝ) (h : Measured u w (1/2+E) (1/2+E) E),
      Strict u w (1/2+E) (1/2+E) E ∧
      (raw u.bornX 2 + raw u.bornP 2 - 1)/2 = E ∧
      0 < vacEntropy + u.measuredCorrection h.domain - entropy u.bornX - entropy u.bornP := by
  have hd : 1/4 < (1/2+E)*(1/2+E)-E^2 := by linarith
  obtain ⟨u,w,h,hs,_,_,hm⟩ := fixed_covariance_measured (by positivity)
    hE.ne' hd (optimum_pos hE.ne' hd)
  refine ⟨u,w,h,hs,?_,by simpa using hm⟩
  rw [h.secondX.2, h.secondP.2]
  ring

end JointEntropy.Cov
