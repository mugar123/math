import Conjectures.JointEntropy.MixedProjection

/-!
# A finite Schwartz ensemble for the exact compressed mixed state

After compressing the density operator, take the square root anew.
Its range lies in the same finite subspace, so precisely the first
n+1 columns suffice for its rank-one expansion. Append the vacuum
as a separate, strictly positive column.
-/

open MeasureTheory InnerProductSpace Filter Topology Real
open scoped ComplexConjugate InnerProductSpace SchwartzMap
noncomputable section
namespace JointEntropy.Quantum
open High (level level_zero)
open Mixed

variable {ρ : Operator}

namespace Mixed

theorem projected_range (ρ : Operator) (n : ℕ) :
    LinearMap.range (projected ρ n).toLinearMap ≤ Fock.subspace n := by
  rintro _ ⟨x,rfl⟩
  change projected ρ n x ∈ Fock.subspace n
  nth_rw 1 [← projected_support ρ n]
  exact Submodule.coe_mem _

theorem projected_rank_le (ρ : Operator) (n : ℕ) :
    Module.finrank ℂ (LinearMap.range (projected ρ n).toLinearMap) ≤ n+1 := by
  rw [← Fock.subspace_finrank n]
  exact Submodule.finrank_mono (projected_range ρ n)

theorem projected_above (ρ : Operator) {n k : ℕ} (hk : n < k) :
    projected ρ n (level k).ket = 0 := by
  rw [← projected_support ρ n, compression_apply, Fock.proj_level]
  simp [not_le.mpr hk]

/-- At most n+1 columns for the compression and one for the vacuum. -/
def photonEnsemble (ρ : Operator) (n : ℕ) : Ensemble (n+2) :=
  Fin.cons (α := fun _ => Wave) (vacuum.scale (√(photonVacuum ρ n)))
    (fun i : Fin (n+1) =>
      (Fock.asWave (Fock.projSchwartz n (columns (compression ρ n) i.val))).scale
        (√(photonScale ρ n)))

theorem photonEnsemble_zero (ρ : Operator) (n : ℕ) :
    photonEnsemble ρ n 0 = vacuum.scale (√(photonVacuum ρ n)) :=
  Fin.cons_zero _ _

theorem photonEnsemble_succ (ρ : Operator) (n : ℕ) (i : Fin (n+1)) :
    photonEnsemble ρ n i.succ =
      (Fock.asWave (Fock.projSchwartz n (columns (compression ρ n) i.val))).scale
        (√(photonScale ρ n)) :=
  Fin.cons_succ _ _ _

theorem photonEnsemble_domain (ρ : Operator) (n : ℕ) (i : Fin (n+2)) :
    (photonEnsemble ρ n i).InDomain := by
  cases i using Fin.cases with
  | zero =>
    rw [photonEnsemble_zero]
    exact Wave.vacuum_domain.scale _
  | succ i =>
    rw [photonEnsemble_succ]
    exact (Fock.asWave_domain _).scale _

theorem photonEnsemble_schwartz (ρ : Operator) (n : ℕ) (i : Fin (n+2)) :
    ∃ s : 𝓢(ℝ,ℂ), (photonEnsemble ρ n i).ψ = ⇑s := by
  cases i using Fin.cases with
  | zero =>
    refine ⟨(↑(√(photonVacuum ρ n)) : ℂ) • Fock.levelSchwartz 0, ?_⟩
    funext x
    rw [photonEnsemble_zero, smul_apply, Fock.levelSchwartz_apply, level_zero]
    rfl
  | succ i =>
    refine ⟨(↑(√(photonScale ρ n)) : ℂ) •
      Fock.projSchwartz n (columns (compression ρ n) i.val), ?_⟩
    funext x
    rw [photonEnsemble_succ, smul_apply]
    rfl

theorem photonEnsemble_support (ρ : Operator) (n : ℕ) (i : Fin (n+2)) :
    Fock.proj n (photonEnsemble ρ n i).ket = (photonEnsemble ρ n i).ket := by
  cases i using Fin.cases with
  | zero => rw [photonEnsemble_zero, Wave.scale_ket, map_smul, vacuum_project]
  | succ i =>
    rw [photonEnsemble_succ, Wave.scale_ket, Fock.asWave_ket, Fock.projSchwartz_ket,
      map_smul, Fock.proj_idem]

end Mixed

namespace IsDensity

theorem compression_root_proj (h : IsDensity ρ) (n : ℕ) (x : H) :
    root (compression ρ n) (Fock.proj n x) = root (compression ρ n) x := by
  apply sub_eq_zero.mp
  rw [← map_sub, ← inner_self_eq_zero (𝕜 := ℂ),
    (root_positive _).inner_left_eq_inner_right, root_apply_root (h.compression_positive n),
    compression_apply, map_sub, Fock.proj_idem, sub_self, map_zero, map_zero, inner_zero_right]

theorem proj_compression_root (h : IsDensity ρ) (n : ℕ) (x : H) :
    Fock.proj n (root (compression ρ n) x) = root (compression ρ n) x := by
  apply Fock.ext
  intro k
  rw [Fock.coeff, Fock.coeff, ← Fock.proj_inner,
    ← (root_positive _).inner_left_eq_inner_right, h.compression_root_proj,
    (root_positive _).inner_left_eq_inner_right]

/-- Exact factorization of the compression in the finite span. -/
theorem compression_columns (h : IsDensity ρ) (n : ℕ) :
    ∑ i : Fin (n+1), rankOne ℂ (columns (compression ρ n) i.val)
      (columns (compression ρ n) i.val) = compression ρ n := by
  apply ContinuousLinearMap.ext
  intro x
  have he : root (compression ρ n) (Fock.proj n (root (compression ρ n) x)) =
      compression ρ n x := by
    rw [h.proj_compression_root n, root_apply_root (h.compression_positive n)]
  rw [Fock.proj_apply, map_sum, ← Fin.sum_univ_eq_sum_range] at he
  rw [_root_.sum_apply]
  refine Eq.trans (Finset.sum_congr rfl fun i _ => ?_) he
  rw [rankOne_apply, map_smul, columns, Fock.coeff, (root_positive _).inner_left_eq_inner_right]

/-- The finite ensemble equals the exact normalized compression with vacuum. -/
theorem photonEnsemble_op (h : IsDensity ρ) (n : ℕ) :
    (photonEnsemble ρ n).op = projected ρ n := by
  rw [Ensemble.op, Fin.sum_univ_succ, photonEnsemble_zero, Wave.scale_ket,
    projection_outer_scale, sq_sqrt (photonVacuum_pos ρ n).le, projected, add_comm]
  congr 1
  conv_rhs => rw [← h.compression_columns n, Finset.smul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [photonEnsemble_succ, Wave.scale_ket, Fock.asWave_ket, Fock.projSchwartz_ket,
    projection_outer_scale, sq_sqrt (h.photonScale_nonneg n), columns, h.proj_compression_root]

theorem photonEnsemble_density (h : IsDensity ρ) (n : ℕ) :
    IsDensity (photonEnsemble ρ n).op := by
  rw [h.photonEnsemble_op]
  exact h.projected_density n

theorem photonEnsemble_trace (h : IsDensity ρ) (n : ℕ) :
    (photonEnsemble ρ n).tr = 1 :=
  ((photonEnsemble ρ n).trace_eq Fock.basis).unique ((h.photonEnsemble_density n).2 Fock.basis)

theorem photonEnsemble_eventually (h : IsDensity ρ) :
    ∀ᶠ n in atTop, photonEnsemble ρ n 0 = vacuum.scale (√(1 / ((n : ℝ) + 1))) := by
  filter_upwards [h.photonMass_eventually] with n hn
  rw [photonEnsemble_zero, photonVacuum_eq hn.ne', one_div, vacuumWeight]

end IsDensity











end JointEntropy.Quantum
