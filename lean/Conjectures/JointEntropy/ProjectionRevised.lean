import Conjectures.JointEntropy.PathRevised
import Conjectures.JointEntropy.MixedProjectionEntropy

/-! Direct passage through normalized energy cutoffs. The compressions
retain every column of the input and put weight 1/(n+1) on the vacuum
as soon as their traces are positive. -/

open Real MeasureTheory Filter Topology
noncomputable section
namespace JointEntropy.Quantum.IsDensity
open Mixed

theorem revised_by_projection {ρ : H →L[ℂ] H} {E : ℝ}
    (hd : IsDensity ρ) (he : HasEnergy ρ E) : Revised ρ := by
  obtain ⟨w,hw,hs,_,_,_,_,_,_,_,_,hx,hp,hc,hX,hP⟩ := hd.photon_approximation he
  have hm := (hx.mul hp).sqrt.sub hc.abs
  have hG := (Barrier.G_continuousAt (hd.small_pos he)).tendsto.comp hm
  apply le_of_tendsto_of_tendsto' (hG.const_add vacEntropy) (hX.add hP)
  intro n
  obtain ⟨hρ,_,_,hv,hf⟩ := hs n
  exact Path.smooth_revised n (w n) (hw n) hρ (fun i => (hf i).2) hv

end JointEntropy.Quantum.IsDensity
