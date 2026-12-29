import Conjectures.JointEntropy.PathSchrodinger
import Conjectures.JointEntropy.PathBalance
import Conjectures.JointEntropy.MixedReduction

/-! The revised marginal inequality on the whole oscillator form domain.
This proof does not assume Wigner nonnegativity. -/
open Real MeasureTheory
open scoped SchwartzMap
noncomputable section
namespace JointEntropy
open Quantum Quantum.Mixed High

theorem Path.smooth_revised : SmoothRevised := by
  intro n w hw hd hs hv
  choose f hf using hs
  obtain ⟨a, ha, hw0⟩ := hv
  have hg : Path.IsGaussian (f 0) := by
    have h : f 0 = (a:ℂ) • Fock.levelSchwartz 0 := by
      ext x
      rw [← hf, hw0, smul_apply, smul_eq_mul, Fock.levelSchwartz_apply, level_zero]
      rfl
    rw [h]
    exact Path.gaussian_vacuum.smul (Complex.ofReal_ne_zero.mpr ha.ne')
  obtain ⟨g,hm,hH,hg'⟩ := Path.balance_ensemble hd hw hf
  let A := w.vx * w.vp - w.cxp hw ^ 2 - 1/4
  have hA : 0 ≤ A := by
    have hb := hd.determinant_bound (w.hasEnergy hd hw)
    obtain ⟨hx,hp,hc⟩ := w.entries_eq hd hw
    rw [← hx, ← hp, ← hc] at hb
    exact sub_nonneg.mpr hb
  have hV : Barrier.V A |w.cxp hw| = √(w.vx * w.vp) := by
    rw [Barrier.V, sq_abs]
    unfold A
    congr 1
    ring
  rw [← hV] at hm
  have h := Path.balanced_revised hA hm ⟨0, hg' 0 hg⟩
  rwa [Barrier.m, hV, hH] at h

/-- Arbitrary positive trace-one density operators with finite photon number. -/
theorem Quantum.IsDensity.revised {ρ : H →L[ℂ] H} {E : ℝ}
    (hd : IsDensity ρ) (he : HasEnergy ρ E) : Revised ρ :=
  hd.revised_of_smooth he Path.smooth_revised

end JointEntropy
