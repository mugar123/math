import Conjectures.JointEntropy.PathGaussianShift
import Conjectures.JointEntropy.MixedApprox

/-! Strict positivity for concrete ensemble marginals, in both
representations. The residual vacuum in every finite approximation supplies
a Gaussian column before and after canonical changes of variables. -/

open Real MeasureTheory
open scoped SchwartzMap
noncomputable section
namespace JointEntropy.Path
open Quantum High Quantum.Mixed

/-- Equality at every point follows from continuity of the two representatives. -/
theorem physical_asWave (f : S) (x : ℝ) : physical f x = (Fock.asWave f).momentum x := by
  have hd := Fock.asWave_domain f
  have he := momentumRep_ae hd
  rw [Fock.asWave_ket, ← physical_toLp] at he
  have hp := (physical f).coeFn_toLp 2 volume
  exact congrFun (Measure.eq_of_ae_eq (hp.symm.trans he)
    (physical f).continuous (Cov.momentum_cont hd)) x

/-- One Gaussian column suffices for both sums of squares to be positive.
Its weight is already included in the amplitude. -/
theorem IsGaussian.born_pos {f : S} (hf : IsGaussian f) {n : ℕ} {u : Ensemble n}
    {i : Fin n} (hi : (u i).ψ = ⇑f) (x : ℝ) :
    0 < u.bornX x ∧ 0 < u.bornP x := by
  have hw : u i = Fock.asWave f := by
    have e : ∀ a b : Wave, a.ψ = b.ψ → a = b := by
      rintro ⟨_,_,_⟩ ⟨_,_,_⟩ rfl
      rfl
    exact e _ _ hi
  constructor
  · have h : ‖(u i).ψ x‖^2 ≤ u.bornX x :=
      Finset.single_le_sum (f := fun j => ‖(u j).ψ x‖^2)
        (fun _ _ => sq_nonneg _) (Finset.mem_univ _)
    rw [hi] at h
    exact (hf.density_pos x).trans_le h
  · have h : ‖(u i).momentum x‖^2 ≤ u.bornP x :=
      Finset.single_le_sum (f := fun j => ‖(u j).momentum x‖^2)
        (fun _ _ => sq_nonneg _) (Finset.mem_univ _)
    rw [hw, ← physical_asWave] at h
    exact (hf.physical.density_pos x).trans_le h

/-- Any Schwartz representative of the residual column of the mixed-state
approximation is Gaussian. -/
theorem gaussian_approx_zero {ρ : H →L[ℂ] H} {u : ℕ → H} (hu : IsExpansion ρ u)
    {n : ℕ} {f : S} (hf : (approx u n 0).ψ = ⇑f) : IsGaussian f := by
  have h : f = (↑(√(Mixed.residual u n)) : ℂ) • Fock.levelSchwartz 0 := by
    ext x
    rw [← hf, approx_zero, smul_apply, smul_eq_mul, Fock.levelSchwartz_apply, level_zero]
    rfl
  rw [h]
  exact gaussian_vacuum.smul (Complex.ofReal_ne_zero.mpr (sqrt_pos_of_pos (hu.residual_pos n)).ne')

/-- All the same changes act on every component. The first component of
the approximants remains positive throughout the whole evolution. -/
theorem approx_evolved_pos {ρ : H →L[ℂ] H} {u : ℕ → H} (hu : IsExpansion ρ u)
    {n : ℕ} {v : Fin (n+2) → S} (hv : ∀ i, (approx u n i).ψ = ⇑(v i))
    {U : S → S} (hU : ∀ f, IsGaussian f → IsGaussian (U f)) (r x : ℝ) :
    let w : Ensemble (n+2) := fun i => Fock.asWave (evol r (U (v i)))
    0 < w.bornX x ∧ 0 < w.bornP x :=
  ((hU _ (gaussian_approx_zero hu (hv 0))).evol r).born_pos (i := 0)
    (u := fun i => Fock.asWave (evol r (U (v i)))) rfl x






end JointEntropy.Path
