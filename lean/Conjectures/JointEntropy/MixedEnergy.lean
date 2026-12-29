import Conjectures.JointEntropy.MixedEnsemble
import Conjectures.JointEntropy.FockProjection
import Mathlib.Analysis.Normed.Group.Tannery

/-!
The mean photon number is the first moment of the number measurement,
defined directly on the operator. We identify it with the sum of number
forms of an arbitrary expansion and prove convergence under simultaneous
cutoffs of the ensemble and the number basis.
-/

open MeasureTheory InnerProductSpace Filter Topology
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.Quantum
open High

variable {ι κ : Type} {ρ : H →L[ℂ] H} {E : ℝ}

namespace Mixed

/-- Probability of observing a specified number of photons. -/
def occupation (ρ : H →L[ℂ] H) (k : ℕ) : ℝ :=
  (⟪(level k).ket, ρ (level k).ket⟫_ℂ).re

/-- Spectral definition of the mean, requiring actual convergence. -/
def HasEnergy (ρ : H →L[ℂ] H) (E : ℝ) : Prop :=
  HasSum (fun k : ℕ => (k : ℝ) * occupation ρ k) E

theorem occupation_nonneg (h : IsDensity ρ) (k : ℕ) : 0 ≤ occupation ρ k :=
  h.1.re_inner_nonneg_right (level k).ket

theorem occupation_mass (h : IsDensity ρ) : HasSum (occupation ρ) 1 := by
  unfold occupation
  simpa only [Fock.basis_apply, Complex.one_re] using Complex.hasSum_re (h.2 Fock.basis)

/-- Exchanging two countable sums of nonnegative numbers also records
summability of every column. -/
theorem hasSum_columns {f : ι → κ → ℝ} {g : ι → ℝ}
    (hn : ∀ i j, 0 ≤ f i j) (hr : ∀ i, HasSum (f i) (g i)) :
    HasSum g E ↔ (∀ j, Summable (fun i => f i j)) ∧
      HasSum (fun j => ∑' i, f i j) E := by
  constructor
  · intro h
    have total : HasSum (fun i => ∑' j, f i j) E :=
      h.congr_fun fun i => (hr i).tsum_eq
    have hs : Summable (Function.uncurry f) :=
      (summable_prod_of_nonneg (fun p => hn p.1 p.2)).mpr
        ⟨fun i => (hr i).summable, total.summable⟩
    exact ⟨hs.prod_symm.prod_factor, hs.prod_symm.prod.hasSum_iff.mpr
      (hs.tsum_comm.trans total.tsum_eq)⟩
  · rintro ⟨hc, h⟩
    have hs : Summable (Function.uncurry (fun j i => f i j)) :=
      (summable_prod_of_nonneg (fun p => hn p.2 p.1)).mpr ⟨hc, h.summable⟩
    have total : HasSum (fun i => ∑' j, f i j) E :=
      hs.prod_symm.prod.hasSum_iff.mpr (hs.tsum_comm.trans h.tsum_eq)
    exact total.congr_fun fun i => (hr i).tsum_eq.symm

end Mixed

open Mixed

/-- No finite-energy condition on individual vectors is assumed in the
forward direction. It follows for every vector of every expansion. -/
theorem IsExpansion.hasEnergy_iff {u : ι → H} (h : IsExpansion ρ u) :
    HasEnergy ρ E ↔ (∀ i, Fock.FiniteEnergy (u i)) ∧
      HasSum (fun i => Fock.energy (u i)) E := by
  let f (k : ℕ) (i : ι) := (k : ℝ) * ‖Fock.coeff (u i) k‖ ^ 2
  have hr (k) : HasSum (f k) ((k : ℝ) * occupation ρ k) :=
    (h.diagonal_re (level k).ket).mul_left _
  exact hasSum_columns (fun k i => mul_nonneg (Nat.cast_nonneg k) (sq_nonneg _)) hr

/-- The canonical expansion uses the columns of the square root in the
actual oscillator basis. -/
def Mixed.columns (ρ : H →L[ℂ] H) (i : ℕ) : H := root ρ (level i).ket

theorem IsDensity.columns_expansion (h : IsDensity ρ) :
    IsExpansion ρ (columns ρ) := by
  unfold columns
  simpa only [Fock.basis_apply] using h.sqrt_expansion Fock.basis

theorem IsDensity.columns_energy (h : IsDensity ρ) (he : HasEnergy ρ E) :
    (∀ i, Fock.FiniteEnergy (columns ρ i)) ∧ HasSum (fun i => Fock.energy (columns ρ i)) E :=
  h.columns_expansion.hasEnergy_iff.mp he

namespace Mixed

/-- Project onto the first n+1 oscillator levels and retain the first
n+1 columns. The omitted columns are zero for convenient bookkeeping. -/
def cut (n : ℕ) (u : ℕ → H) (i : ℕ) : H := if i ≤ n then Fock.proj n (u i) else 0

variable (u : ℕ → H)

theorem cut_tendsto (i : ℕ) :
    Tendsto (fun n => cut n u i) atTop (𝓝 (u i)) := by
  refine (Fock.proj_tendsto _).congr' ?_
  filter_upwards [eventually_ge_atTop i] with n hn
  simp [cut, hn]

theorem norm_cut_le (n i : ℕ) : ‖cut n u i‖ ≤ ‖u i‖ := by
  rw [cut]
  split
  · exact Fock.proj_norm_le _ _
  · simp

theorem cut_energy_tendsto (i : ℕ) (hi : Fock.FiniteEnergy (u i)) :
    Tendsto (fun n => Fock.energy (cut n u i)) atTop (𝓝 (Fock.energy (u i))) := by
  refine hi.proj_tendsto.congr' ?_
  filter_upwards [eventually_ge_atTop i] with n hn
  simp [cut, hn]

theorem cut_finite (n i : ℕ) : Fock.FiniteEnergy (cut n u i) := by
  rw [cut]
  split
  · exact Fock.proj_finite _ _
  · simp [Fock.FiniteEnergy, Fock.coeff]

theorem cut_energy_le (n i : ℕ) (hi : Fock.FiniteEnergy (u i)) :
    Fock.energy (cut n u i) ≤ Fock.energy (u i) := by
  rw [cut]
  split
  · exact hi.proj_le _
  · simpa [Fock.energy, Fock.coeff] using Fock.energy_nonneg (u i)

end Mixed

namespace IsExpansion

variable {u : ℕ → H}

theorem cut_mass_tendsto (h : IsExpansion ρ u) :
    Tendsto (fun n => ∑' i, ‖cut n u i‖ ^ 2) atTop (𝓝 1) := by
  rw [← h.mass.tsum_eq]
  refine tendsto_tsum_of_dominated_convergence h.mass.summable
    (fun i => (cut_tendsto u i).norm.pow 2) (Eventually.of_forall fun n i => ?_)
  rw [Real.norm_of_nonneg (sq_nonneg _)]
  exact pow_le_pow_left₀ (norm_nonneg _) (norm_cut_le u n i) _

theorem cut_energy_tendsto (h : IsExpansion ρ u) (he : HasEnergy ρ E) :
    Tendsto (fun n => ∑' i, Fock.energy (cut n u i)) atTop (𝓝 E) := by
  obtain ⟨hf, hs⟩ := h.hasEnergy_iff.mp he
  rw [← hs.tsum_eq]
  refine tendsto_tsum_of_dominated_convergence hs.summable
    (fun i => Mixed.cut_energy_tendsto u i (hf i)) (Eventually.of_forall fun n i => ?_)
  rw [Real.norm_of_nonneg (Fock.energy_nonneg _)]
  exact cut_energy_le u n i (hf i)

end IsExpansion







end JointEntropy.Quantum
