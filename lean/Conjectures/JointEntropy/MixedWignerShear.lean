import Conjectures.JointEntropy.MixedWignerPosition

/-!
# A shear on the finite-energy domain

Multiplication by exp(ix²/2) leaves X unchanged and sends P to X+P.
We extend the smooth identities in MetaDomain by graph closure, and
use the existing finite Wigner transformation on a single vector.
-/

open MeasureTheory InnerProductSpace Filter Topology Real
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.Quantum

variable {ι : Type} {ρ : H →L[ℂ] H} {u : ι → H} {E : ℝ}

namespace Mixed

def chirp : H ≃ₗᵢ[ℂ] H := Cov.triangularUnitary zero_lt_one 1

theorem chirp_graph {f : H} (hf : Fock.FiniteEnergy f) :
    Fock.Quadratures (chirp f) (chirp (Fock.X f)) (chirp (Fock.X f + Fock.P f)) := by
  have ha (n : ℕ) : Fock.Quadratures (chirp (Fock.proj n f)) (chirp (Fock.projX n f))
      (chirp (Fock.projX n f + Fock.projP n f)) := by
    have hd := Fock.asWave_domain (Fock.projSchwartz n f)
    have hv := Fock.wave_forms (Cov.lift_domain zero_lt_one 1 hd)
    rw [Cov.liftWave_ket, Cov.lift_xKet zero_lt_one 1 hd,
      Cov.lift_pKet zero_lt_one 1 hd, Fock.asWave_ket,
      Fock.projSchwartz_ket] at hv
    simp only [inv_one, Complex.ofReal_one, one_smul] at hv
    exact hv
  obtain ⟨hx, hp⟩ := hf.graph.proj_tendsto
  exact Fock.Quadratures.closed ha
    ((chirp.continuous.tendsto _).comp (Fock.proj_tendsto f))
    ((chirp.continuous.tendsto _).comp hx)
    ((chirp.continuous.tendsto _).comp (hx.add hp))

private theorem singleton_wigner (w : Wave) (x p : ℝ) :
    (columnWigner w.ket (x,p) : ℂ) = Ensemble.wigner (fun _ : Fin 1 => w) x p := by
  rw [columnWigner_wave]
  simp only [Wave.pair, Ensemble.wigner, Ensemble.kernel, Fin.sum_univ_one]

theorem columnWigner_chirp {f : H} (hf : Fock.FiniteEnergy f) (z : ℝ × ℝ) :
    columnWigner (chirp f) z = columnWigner f (z.1,z.2-z.1) := by
  obtain ⟨x,p⟩ := z
  apply Complex.ofReal_injective
  have hv := Cov.lift_wigner zero_lt_one 1 (fun _ : Fin 1 => wave hf) x p
  unfold Cov.lift at hv
  simp only [one_mul, inv_one] at hv
  rw [← singleton_wigner, ← singleton_wigner, Cov.liftWave_ket, wave_ket] at hv
  exact hv

/-- The density expanded in the sheared columns. -/
def chirped (u : ι → H) := op (fun i => chirp (u i))

def shearSecond (ρ : H →L[ℂ] H) :=
  (moment ρ Fock.X Fock.X).re + 2 * (moment ρ Fock.X Fock.P).re +
    (moment ρ Fock.P Fock.P).re

end Mixed

open Mixed
namespace IsExpansion

theorem chirp_expansion (h : IsExpansion ρ u) :
    IsExpansion (chirped u) (fun i => chirp (u i)) :=
  expansion_op (h.unitary_mass chirp)

theorem chirp_wigner (h : IsExpansion ρ u) (he : HasEnergy ρ E) (z : ℝ × ℝ) :
    wigner (chirped u) z = wigner ρ (z.1,z.2-z.1) :=
  (h.chirp_expansion.wigner_sum z).unique
    ((h.wigner_sum _).congr_fun fun i => columnWigner_chirp ((h.hasEnergy_iff.mp he).1 i) z)

theorem chirp_xx (h : IsExpansion ρ u) (he : HasEnergy ρ E) :
    HasSum (fun i => ‖Fock.X (chirp (u i))‖ ^ 2) (moment ρ Fock.X Fock.X).re := by
  refine (h.square_moment he .position).congr_fun fun i => ?_
  rw [(chirp_graph ((h.hasEnergy_iff.mp he).1 i)).eval.1, LinearIsometryEquiv.norm_map]

theorem chirp_pp (h : IsExpansion ρ u) (he : HasEnergy ρ E) :
    HasSum (fun i => ‖Fock.P (chirp (u i))‖ ^ 2) (shearSecond ρ) := by
  have hx := h.square_moment he .position
  have hp := h.square_moment he .momentum
  have hc := (h.real_moment he .position .momentum).mul_left 2
  refine ((hx.add hc).add hp).congr_fun fun i => ?_
  rw [(chirp_graph ((h.hasEnergy_iff.mp he).1 i)).eval.2, LinearIsometryEquiv.norm_map,
    norm_add_sq (𝕜 := ℂ), RCLike.re_to_complex]

theorem chirp_energy (h : IsExpansion ρ u) (he : HasEnergy ρ E) :
    HasEnergy (chirped u) (((moment ρ Fock.X Fock.X).re + shearSecond ρ - 1) / 2) := by
  have hf (i : ι) := (chirp_graph ((h.hasEnergy_iff.mp he).1 i)).finiteEnergy
  refine h.chirp_expansion.hasEnergy_iff.mpr ⟨hf, ?_⟩
  have hs := (((h.chirp_xx he).add (h.chirp_pp he)).sub (h.unitary_mass chirp)).div_const 2
  refine hs.congr_fun fun i => ?_
  linarith only [(hf i).identity]

theorem chirp_moment (h : IsExpansion ρ u) (he : HasEnergy ρ E) :
    (moment (chirped u) Fock.P Fock.P).re = shearSecond ρ :=
  (h.chirp_expansion.square_moment (h.chirp_energy he) .momentum).unique (h.chirp_pp he)

end IsExpansion








end JointEntropy.Quantum
