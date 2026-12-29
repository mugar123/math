import Conjectures.JointEntropy.PathGaussianShift
import Conjectures.JointEntropy.HeParameters
import Conjectures.JointEntropy.Resolution

/-! The concrete example has Schwartz amplitudes before and after
both phase-space shifts, for arbitrary values of the parameters. -/
open Real
noncomputable section
namespace JointEntropy
open Quantum High

def IsSchwartzWave (w : Wave) := ∃ f : Path.S, w.ψ = ⇑f

namespace IsSchwartzWave

variable {w v : Wave}

theorem scale (h : IsSchwartzWave w) (a : ℝ) : IsSchwartzWave (w.scale a) := by
  obtain ⟨f,hf⟩ := h
  refine ⟨(a:ℂ) • f, ?_⟩
  funext x
  dsimp only [Wave.scale]
  rw [ hf]
  rfl

theorem plus (h : IsSchwartzWave w) (h' : IsSchwartzWave v) :
    IsSchwartzWave (w.plus v) := by
  obtain ⟨f,hf⟩ := h
  obtain ⟨g,hg⟩ := h'
  refine ⟨f + g,?_⟩
  funext x
  dsimp only [Wave.plus]
  rw [ hf, hg]
  rfl

theorem shift (h : IsSchwartzWave w) (q p : ℝ) : IsSchwartzWave (w.shift q p) := by
  obtain ⟨f,hf⟩ := h
  refine ⟨Path.displace q p f, ?_⟩
  funext x
  dsimp only [Wave.shift]
  rw [ hf, Path.displace_apply]

theorem photon (n : ℕ) : IsSchwartzWave (level n) :=
  ⟨_,funext fun x => (Fock.levelSchwartz_apply n x).symm⟩

end IsSchwartzWave

theorem witness_schwartz (t ε q₀ k₀ q₁ k₁ : ℝ) (i : Fin 3) :
    IsSchwartzWave (witness t ε q₀ k₀ q₁ k₁ i) := by
  have hv := IsSchwartzWave.photon 0
  have ht := IsSchwartzWave.photon 3
  rw [level_zero] at hv
  rw [He.level_three] at ht
  fin_cases i
  · exact ((hv.scale _).shift _ _).scale _
  · exact (((hv.scale _).plus (ht.scale _)).shift _ _).scale _
  · exact (hv.shift _ _).scale _

theorem example_schwartz (i : Fin 3) : ∃ f : Path.S, (exampleState i).ψ = ⇑f :=
  witness_schwartz _ _ _ _ _ _ i

end JointEntropy
