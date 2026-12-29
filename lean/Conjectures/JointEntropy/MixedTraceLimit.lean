import Conjectures.JointEntropy.MixedTraceDual

/-!
# Trace norm bounds and convergence

The trace pairing detects each matrix entry by testing against a rank-one
operator. Its norm is one on densities, dominates the operator norm of
differences, and tends to zero on the approximation errors. No energy
bound is needed for trace-norm convergence.
-/

open MeasureTheory InnerProductSpace Filter Topology
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.Quantum
open Mixed

variable {ρ σ τ : Operator}

namespace IsDensity

theorem traceFunctional_id (h : IsDensity ρ) :
    traceFunctional ρ (ContinuousLinearMap.id ℂ H) = 1 :=
  (h.trace_diagonal Fock.basis _).unique (h.2 Fock.basis)

theorem traceFunctional_rankOne (h : IsDensity ρ) (f g : H) :
    traceFunctional ρ (rankOne ℂ f g) = ⟪g,ρ f⟫_ℂ := by
  have hc := h.columns_expansion
  apply (hc.traceFunctional_apply (rankOne ℂ f g)).unique
  refine ((hc.apply f).mapL (innerSL ℂ g)).congr_fun ?_
  intro i
  rw [rankOne_apply,innerSL_apply_apply,inner_smul_right,inner_smul_right,mul_comm]

theorem traceNorm_one (h : IsDensity ρ) : traceNorm ρ = 1 := by
  rw [h.traceNorm_eq]
  refine le_antisymm ?_ ?_
  · refine (traceFunctional ρ).opNorm_le_bound zero_le_one fun A => ?_
    have hc := h.columns_expansion
    refine (hc.traceFunctional_apply A).norm_le_of_bounded (hc.mass.mul_right ‖A‖) ?_
    intro i
    exact (vectorFunctional (columns ρ i)).le_of_opNorm_le (vectorFunctional_norm_le _) _
  · have hh := (traceFunctional ρ).unit_le_opNorm (ContinuousLinearMap.id ℂ H)
      ContinuousLinearMap.norm_id_le
    rwa [h.traceFunctional_id,norm_one] at hh

theorem traceNorm_sub_nonneg (h : IsDensity ρ) (h' : IsDensity σ) :
    0 ≤ traceNorm (ρ-σ) := by
  rw [h.traceNorm_sub_eq h']
  exact ContinuousLinearMap.opNorm_nonneg _

theorem traceNorm_sub_le_two (h : IsDensity ρ) (h' : IsDensity σ) :
    traceNorm (ρ-σ) ≤ 2 := by
  rw [h.traceNorm_sub_eq h']
  refine (norm_sub_le (traceFunctional ρ) (traceFunctional σ)).trans ?_
  rw [← h.traceNorm_eq,← h'.traceNorm_eq,h.traceNorm_one,h'.traceNorm_one]
  norm_num

theorem traceNorm_sub_comm (h : IsDensity ρ) (h' : IsDensity σ) :
    traceNorm (ρ-σ) = traceNorm (σ-ρ) := by
  rw [h.traceNorm_sub_eq h',h'.traceNorm_sub_eq h]
  exact norm_sub_rev (traceFunctional ρ) (traceFunctional σ)

theorem traceNorm_triangle (h : IsDensity ρ) (h' : IsDensity σ) (h'' : IsDensity τ) :
    traceNorm (ρ-τ) ≤ traceNorm (ρ-σ) + traceNorm (σ-τ) := by
  rw [h.traceNorm_sub_eq h'',h.traceNorm_sub_eq h',h'.traceNorm_sub_eq h'']
  exact norm_sub_le_norm_sub_add_norm_sub (traceFunctional ρ) (traceFunctional σ) (traceFunctional τ)

theorem trace_test_le (h : IsDensity ρ) (h' : IsDensity σ) {A : Operator} (ha : ‖A‖ ≤ 1) :
    ‖traceFunctional ρ A - traceFunctional σ A‖ ≤ traceNorm (ρ-σ) := by
  rw [h.traceNorm_sub_eq h']
  exact (traceFunctional ρ - traceFunctional σ).unit_le_opNorm _ ha

theorem opNorm_le_traceNorm_sub (h : IsDensity ρ) (h' : IsDensity σ) :
    ‖ρ-σ‖ ≤ traceNorm (ρ-σ) := by
  refine ContinuousLinearMap.opNorm_le_bound _ (h.traceNorm_sub_nonneg h') fun f => ?_
  rw [h.traceNorm_sub_eq h']
  by_cases hv : (ρ-σ) f = 0
  · rw [hv,norm_zero]
    exact mul_nonneg (ContinuousLinearMap.opNorm_nonneg _) (norm_nonneg _)
  have he := (traceFunctional ρ - traceFunctional σ).le_opNorm
    (rankOne ℂ f ((ρ-σ) f))
  rw [_root_.sub_apply,h.traceFunctional_rankOne,h'.traceFunctional_rankOne,
    ← inner_sub_right, ← _root_.sub_apply,inner_self_eq_norm_sq_to_K,
    norm_pow,RCLike.norm_ofReal,abs_norm,norm_rankOne,← mul_assoc,sq] at he
  exact le_of_mul_le_mul_right he (norm_pos_iff.mpr hv)

theorem traceNorm_sub_zero_iff (h : IsDensity ρ) (h' : IsDensity σ) :
    traceNorm (ρ-σ) = 0 ↔ ρ = σ := by
  constructor
  · intro he
    exact sub_eq_zero.mp (norm_eq_zero.mp
      (le_antisymm ((h.opNorm_le_traceNorm_sub h').trans_eq he)
        (ContinuousLinearMap.opNorm_nonneg _)))
  · intro he
    rw [h.traceNorm_sub_eq h',he]
    rw [sub_self (traceFunctional σ),ContinuousLinearMap.opNorm_zero]

end IsDensity

namespace IsExpansion

variable {u : ℕ → H}

private theorem dual_limit {V : Type} [NormedAddCommGroup V] [NormedSpace ℂ V]
    (h : IsExpansion ρ u) (F : H → V →L[ℂ] ℂ)
    (h0 : F 0 = 0) (hscale : ∀ (c : ℝ) (f : H), F ((c : ℂ) • f) = c^2 • F f)
    (hc : Continuous F) (hb : ∀ f, ‖F f‖ ≤ ‖f‖^2) :
    Tendsto (fun n => ∑ i, F (approx u n i).ket) atTop (𝓝 (∑' i, F (u i))) := by
  refine h.approx_tendsto F h0 hscale ?_
  refine tendsto_tsum_of_dominated_convergence h.mass.summable
    (fun i => (hc.tendsto _).comp (cut_tendsto u i)) ?_
  exact Eventually.of_forall fun n i => (hb _).trans
    (pow_le_pow_left₀ (norm_nonneg _) (norm_cut_le u n i) 2)

private theorem dual_norm_sub {V : Type} [NormedAddCommGroup V] [NormedSpace ℂ V]
    {v : ℕ → V →L[ℂ] ℂ} {w : V →L[ℂ] ℂ} (ht : Tendsto v atTop (𝓝 w)) :
    Tendsto (fun n => ‖v n - w‖) atTop (𝓝 0) := by
  simpa only [sub_self, norm_zero] using (ht.sub_const w).norm

/-- Convergence in the norm of the dual of the bounded operators,
uniform over their entire closed unit ball. -/
theorem approx_traceFunctional_tendsto (h : IsExpansion ρ u) :
    Tendsto (fun n => traceFunctional (approx u n).op) atTop (𝓝 (traceFunctional ρ)) := by
  rw [← h.traceFunctional_sum.tsum_eq]
  refine (dual_limit h vectorFunctional vectorFunctional_zero vectorFunctional_scale
    vectorFunctional_continuous vectorFunctional_norm_le).congr' (Eventually.of_forall fun n => ?_)
  dsimp only
  rw [← (h.approx_expansion n).traceFunctional_sum.tsum_eq, tsum_fintype]

/-- Exactly the vacuum-supplemented, normalized Schwartz approximants
from the energy and marginal convergence proofs. -/
theorem approx_traceNorm_tendsto (h : IsExpansion ρ u) :
    Tendsto (fun n => traceNorm ((approx u n).op - ρ)) atTop (𝓝 0) := by
  simp_rw [fun n => (h.approx_density n).traceNorm_sub_eq h.isDensity]
  exact dual_norm_sub h.approx_traceFunctional_tendsto

end IsExpansion

theorem IsDensity.approx_traceNorm_tendsto (h : IsDensity ρ) :
    Tendsto (fun n => traceNorm ((approx (columns ρ) n).op - ρ)) atTop (𝓝 0) :=
  h.columns_expansion.approx_traceNorm_tendsto







end JointEntropy.Quantum
