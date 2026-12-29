import Conjectures.JointEntropy.MetaLimit
import Conjectures.JointEntropy.EnergyLimit

/-! Algebraic necessity from the revised inequality, and sharpness of the
energy envelope on measured, centered, strictly positive rank-three examples.
The construction uses no hypothesis on the general marginal inequality. -/

open Real MeasureTheory Set
noncomputable section
namespace JointEntropy
open Quantum

namespace Cov

variable {X Y C : ℝ}

theorem optimum_uncorrelated (hd : 1/4 ≤ X*Y) : optimum X Y 0 = 0 := by
  have hp : 0 < X*Y := by linarith
  have hv : 1/2 ≤ √(X*Y) := by
    nlinarith only [hd, Real.sq_sqrt hp.le, Real.sqrt_nonneg (X*Y)]
  rw [optimum, information, small, abs_zero, sub_zero, G, ite_eq_right (not_lt.mpr hv)]
  simp [hp.ne']

theorem optimum_saturated (hd : X*Y-C^2 = 1/4) : optimum X Y C = 0 := by
  have hp : 0 < X*Y := by linarith [sq_nonneg C]
  have hm := small_pos (show 0 < X*Y-C^2 by linarith)
  set m := small X Y C
  have hv := Real.sq_sqrt hp.le
  have he : m * (√(X*Y)+|C|) = 1/4 := by
    unfold m small
    linear_combination hv - sq_abs C + hd
  have hm' : m ≤ 1/2 := by
    have hb : m ≤ √(X*Y)+|C| := by unfold m small; linarith [abs_nonneg C]
    nlinarith only [he, mul_le_mul_of_nonneg_left hb hm.le, hm]
  have hf : factor m (1/2) = 2*√(X*Y) := by
    rw [factor, max_eq_left (sub_nonneg.mpr hm')]
    field_simp
    have h : m * (2*√(X*Y)-m) = 1/4 := by
      rw [show 2*√(X*Y)-m = √(X*Y)+|C| by unfold m small; ring, he]
    nlinarith only [h]
  have hi : information X Y C = log (√(X*Y) / √(X*Y-C^2)) := by
    rw [information, ← Real.sqrt_div hp.le, Real.log_sqrt (by rw [hd]; positivity)]
  have hsq : √(X*Y-C^2) = 1/2 := by
    rw [hd, show (1:ℝ)/4 = (1/2)^2 by norm_num,
      Real.sqrt_sq (by norm_num : (0:ℝ) ≤ 1/2)]
  rw [optimum, G_eq hm, hf, hi, hsq, show √(X*Y)/(1/2) = 2*√(X*Y) by ring, sub_self]

theorem optimum_positive_iff (hd : 1/4 ≤ X*Y-C^2) :
    0 < optimum X Y C ↔ C ≠ 0 ∧ 1/4 < X*Y-C^2 := by
  refine ⟨fun hp => ⟨?_, hd.lt_of_ne ?_⟩, fun h => optimum_pos h.1 h.2⟩
  · rintro rfl
    rw [optimum_uncorrelated (by linarith)] at hp
    exact lt_irrefl _ hp
  · intro h
    rw [optimum_saturated h.symm] at hp
    exact lt_irrefl _ hp

end Cov

namespace Energy

variable {X Y C E r : ℝ}

theorem best_positive (hE : 0 < E) : 0 < best E := by
  obtain ⟨⟨hr,hu⟩,hz⟩ := root_spec hE
  obtain ⟨hd,hc,he⟩ := at_root (by linarith) hr hu hz
  rw [best, ← he]
  exact Cov.optimum_pos hc.ne' hd

/-- The cap is on the full second moments, including arbitrary first moments. -/
theorem cap_bound {μ ν : ℝ} (hE : 0 < E)
    (hcap : (X + μ^2 + Y + ν^2 - 1)/2 ≤ E)
    (hx : 0 < X) (hd : 0 < X*Y-C^2) :
    Cov.optimum X Y C ≤ best E := by
  obtain ⟨⟨hr,hu⟩,hz⟩ := root_spec hE
  exact fixed_energy_max (by linarith) hr hu hz hd
    (by linarith [sq_nonneg μ,sq_nonneg ν]) hx

theorem marginal_witness (hE : 0 < E) (hr : r < best E) :
    ∃ (u : Ensemble 3) (w : ℝ × ℝ → ℝ)
      (h : Cov.Measured u w (1/2+E) (1/2+E) (1/2+E-root E)),
      Cov.Strict u w (1/2+E) (1/2+E) (1/2+E-root E) ∧
      EntropyIntegrable u.bornX ∧ EntropyIntegrable u.bornP ∧
      (raw u.bornX 2 + raw u.bornP 2 - 1)/2 = E ∧
      HasMoment (fun z => w z * ((z.1^2+z.2^2-1)/2)) E ∧
      max 0 r < vacEntropy + u.measuredCorrection h.domain - entropy u.bornX - entropy u.bornP ∧
      max 0 r < marginalDeficit w := by
  obtain ⟨⟨hl,hu⟩,hz⟩ := root_spec hE
  obtain ⟨hd,hc,he⟩ := at_root (by linarith) hl hu hz
  obtain ⟨u,w,h,hs,hi,hj,hh⟩ :=
    Cov.fixed_covariance_measured (by positivity) hc.ne' hd (show r < _ by rw [he]; exact hr)
  refine ⟨u,w,h,hs,hi,hj,?_,?_,hh,?_⟩
  · rw [h.secondX.2,h.secondP.2]
    ring
  · have hm := hs.moments.energy
    rw [show ((1/2+E)+(1/2+E)-1)/2 = E by ring] at hm
    exact hm
  · rw [h.deficit_eq hs.moments] at hh
    exact hh

end Energy
end JointEntropy
