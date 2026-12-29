import Conjectures.JointEntropy.MixedLimit
import Mathlib.Analysis.Normed.Operator.NNNorm

/-!
# The trace pairing with bounded operators

Use the dual definition of trace norm. For every density and every
difference of densities we verify summability of the diagonal of Aρ
for each bounded A, independence of Hilbert basis, and boundedness
of the functional on all bounded operators. In particular the supremum
in the norm definition is always finite on the stated domain.
-/

open MeasureTheory InnerProductSpace Filter Topology
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.Quantum

namespace Mixed

abbrev Operator := H →L[ℂ] H
abbrev Functional := Operator →L[ℂ] ℂ

/-- Dual formula for the trace norm, used on trace-class operators. -/
def traceNorm (T : Operator) : ℝ :=
  sSup ((fun A : Operator => ‖∑' j, ⟪Fock.basis j, A (T (Fock.basis j))⟫_ℂ‖)
    '' Metric.closedBall 0 1)

/-- The functional on bounded operators of a single unnormalized vector. -/
def vectorFunctional (f : H) : Functional :=
  (innerSL ℂ f).comp (ContinuousLinearMap.apply ℂ H f)

theorem vectorFunctional_apply (f : H) (A : Operator) :
    vectorFunctional f A = ⟪f,A f⟫_ℂ := rfl

theorem vectorFunctional_norm_le (f : H) : ‖vectorFunctional f‖ ≤ ‖f‖^2 := by
  refine ContinuousLinearMap.opNorm_le_bound _ (sq_nonneg _) fun A => ?_
  rw [vectorFunctional_apply]
  calc
    _ ≤ ‖f‖ * ‖A f‖ := norm_inner_le_norm _ _
    _ ≤ ‖f‖ * (‖A‖ * ‖f‖) := mul_le_mul_of_nonneg_left (A.le_opNorm _) (norm_nonneg _)
    _ = _ := by ring

theorem vectorFunctional_continuous : Continuous vectorFunctional :=
  (innerSL ℂ (E := H)).continuous.clm_comp (ContinuousLinearMap.apply ℂ H (E' := H)).continuous

@[simp] theorem vectorFunctional_zero : vectorFunctional 0 = 0 := by
  apply ContinuousLinearMap.ext
  intro A
  simp [vectorFunctional_apply]

theorem vectorFunctional_scale (c : ℝ) (f : H) :
    vectorFunctional ((c:ℂ) • f) = c^2 • vectorFunctional f := by
  apply ContinuousLinearMap.ext
  intro A
  rw [vectorFunctional_apply,_root_.smul_apply,vectorFunctional_apply,
    map_smul,inner_smul_left,inner_smul_right,Complex.conj_ofReal,Complex.real_smul]
  push_cast
  ring

/-- The state as a continuous functional on the bounded operators. -/
def traceFunctional (ρ : Operator) : Functional := ∑' i, vectorFunctional (columns ρ i)

variable {ι κ : Type}

private theorem coeff_sq_sum {u : ι → H} (hu : Summable (fun i => ‖u i‖ ^ 2))
    (b : HilbertBasis κ ℂ H) :
    Summable (fun p : ι × κ => ‖⟪b p.2, u p.1⟫_ℂ‖^2) := by
  refine (summable_prod_of_nonneg (fun _ => sq_nonneg _)).mpr ⟨?_,?_⟩
  · exact fun i => (parseval b (u i)).summable
  · exact hu.congr fun i => (parseval b (u i)).tsum_eq.symm

private theorem product_sum {u : ι → H} (hu : Summable (fun i => ‖u i‖ ^ 2))
    (b : HilbertBasis κ ℂ H) (A : Operator) :
    Summable (fun p : ι × κ => ⟪u p.1, b p.2⟫_ℂ * ⟪b p.2,A (u p.1)⟫_ℂ) := by
  have ha : Summable (fun i => ‖A (u i)‖^2) := by
    refine (hu.mul_left (‖A‖^2)).of_nonneg_of_le (fun _ => sq_nonneg _) fun i => ?_
    rw [← mul_pow]
    exact pow_le_pow_left₀ (norm_nonneg _) (A.le_opNorm _) _
  apply ((coeff_sq_sum hu b).add (coeff_sq_sum (u := fun i => A (u i)) ha b)).of_norm_bounded
  intro p
  simp only [norm_mul, norm_inner_symm (u p.1)]
  nlinarith only [sq_nonneg (‖⟪b p.2, u p.1⟫_ℂ‖ - ‖⟪b p.2, A (u p.1)⟫_ℂ‖),
    sq_nonneg ‖⟪b p.2, u p.1⟫_ℂ‖, sq_nonneg ‖⟪b p.2, A (u p.1)⟫_ℂ‖]

end Mixed

open Mixed

variable {ι κ : Type} {ρ σ : Operator} {u : ι → H}

namespace IsExpansion

private theorem dual_summable {E : Type} [NormedAddCommGroup E] [NormedSpace ℂ E]
    {a : ι → ℝ} (ha : Summable a) (v : ι → E →L[ℂ] ℂ) (hv : ∀ i, ‖v i‖ ≤ a i) :
    Summable v := ha.of_norm_bounded hv

theorem vectorFunctional_summable (h : IsExpansion ρ u) :
    Summable fun i => vectorFunctional (u i) :=
  dual_summable h.mass.summable (fun i => vectorFunctional (u i)) (fun i => vectorFunctional_norm_le (u i))

/-- The series giving the mixed-state expectation equals the sum of
the diagonal of Aρ in every Hilbert basis. -/
theorem trace_diagonal_sum (h : IsExpansion ρ u) (b : HilbertBasis κ ℂ H) (A : Operator) :
    HasSum (fun j => ⟪b j, A (ρ (b j))⟫_ℂ) ((∑' i, vectorFunctional (u i)) A) := by
  let f (i : ι) (j : κ) := ⟪u i,b j⟫_ℂ * ⟪b j,A (u i)⟫_ℂ
  have hc (j) : HasSum (fun i => f i j) ⟪b j,A (ρ (b j))⟫_ℂ := by
    refine (((h.apply (b j)).mapL A).mapL (innerSL ℂ (b j))).congr_fun ?_
    intro i
    rw [innerSL_apply_apply,map_smul,inner_smul_right]
  have hr (i) : HasSum (f i) (vectorFunctional (u i) A) :=
    b.hasSum_inner_mul_inner (u i) (A (u i))
  have hs : Summable (Function.uncurry f) := product_sum h.mass.summable b A
  have hl : HasSum (fun i => vectorFunctional (u i) A) ((∑' i, vectorFunctional (u i)) A) :=
    h.vectorFunctional_summable.hasSum.mapL (ContinuousLinearMap.apply ℂ ℂ A)
  refine (hs.prod_symm.prod.hasSum_iff.mpr ?_).congr_fun (fun j => (hc j).tsum_eq.symm)
  rw [← hl.tsum_eq]
  exact hs.tsum_comm.trans (tsum_congr fun i => (hr i).tsum_eq)

/-- Every expansion represents exactly the same element of the dual. -/
theorem traceFunctional_sum (h : IsExpansion ρ u) :
    HasSum (fun i => vectorFunctional (u i)) (traceFunctional ρ) := by
  apply h.vectorFunctional_summable.hasSum_iff.mpr
  apply ContinuousLinearMap.ext
  intro A
  exact (h.trace_diagonal_sum Fock.basis A).unique
    (h.isDensity.columns_expansion.trace_diagonal_sum Fock.basis A)

theorem traceFunctional_apply (h : IsExpansion ρ u) (A : Operator) :
    HasSum (fun i => ⟪u i, A (u i)⟫_ℂ) (traceFunctional ρ A) :=
  h.traceFunctional_sum.mapL (ContinuousLinearMap.apply ℂ ℂ A)

end IsExpansion

namespace IsDensity

theorem trace_diagonal (h : IsDensity ρ) (b : HilbertBasis κ ℂ H) (A : Operator) :
    HasSum (fun j => ⟪b j, A (ρ (b j))⟫_ℂ) (traceFunctional ρ A) :=
  h.columns_expansion.trace_diagonal_sum b A

theorem trace_diagonal_sub (h : IsDensity ρ) (h' : IsDensity σ)
    (b : HilbertBasis κ ℂ H) (A : Operator) :
    HasSum (fun j => ⟪b j, A ((ρ-σ) (b j))⟫_ℂ)
      ((traceFunctional ρ - traceFunctional σ) A) := by
  simpa only [_root_.sub_apply,map_sub,inner_sub_right] using
    (h.trace_diagonal b A).sub (h'.trace_diagonal b A)

theorem traceNorm_eq (h : IsDensity ρ) : traceNorm ρ = ‖traceFunctional ρ‖ := by
  unfold traceNorm
  simp_rw [fun A => (h.trace_diagonal Fock.basis A).tsum_eq]
  exact ContinuousLinearMap.sSup_unitClosedBall_eq_norm _

theorem traceNorm_sub_eq (h : IsDensity ρ) (h' : IsDensity σ) :
    traceNorm (ρ-σ) = ‖traceFunctional ρ - traceFunctional σ‖ := by
  unfold traceNorm
  simp_rw [fun A => (h.trace_diagonal_sub h' Fock.basis A).tsum_eq]
  exact ContinuousLinearMap.sSup_unitClosedBall_eq_norm _

/-- Changing the Hilbert basis in the dual formula does not change the norm. -/
theorem traceNorm_sub_basis (h : IsDensity ρ) (h' : IsDensity σ) (b : HilbertBasis κ ℂ H) :
    traceNorm (ρ-σ) = sSup ((fun A : Operator => ‖∑' j, ⟪b j, A ((ρ-σ) (b j))⟫_ℂ‖)
        '' Metric.closedBall 0 1) := by
  rw [h.traceNorm_sub_eq h']
  simp_rw [fun A => (h.trace_diagonal_sub h' b A).tsum_eq]
  exact (ContinuousLinearMap.sSup_unitClosedBall_eq_norm _).symm

end IsDensity






end JointEntropy.Quantum
