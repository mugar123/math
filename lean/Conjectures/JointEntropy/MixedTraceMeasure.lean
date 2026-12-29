import Conjectures.JointEntropy.MixedTraceLimit

/-!
# Contraction of the trace norm by quadrature measurements

For an event s test against the bounded operator that acts by +1 on s
and −1 on its complement in the chosen unitary representation. An event
where the difference of the densities is nonnegative attains its L¹
norm. Both norms here are unhalved.
-/

open MeasureTheory InnerProductSpace Filter Topology
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.Quantum

namespace Mixed

variable {s : Set ℝ}

private theorem mask_add (hs : MeasurableSet s) (f g : H) :
    mask hs (f + g) = mask hs f + mask hs g := by
  apply Lp.ext
  filter_upwards [mask_ae hs (f+g), Lp.coeFn_add f g, Lp.coeFn_add (mask hs f) (mask hs g),
    mask_ae hs f,mask_ae hs g] with t ha hab hc hf hg
  rw [ha,hc,Pi.add_apply,hf,hg]
  by_cases ht : t ∈ s
  · rw [Set.indicator_of_mem ht,hab,Pi.add_apply,Set.indicator_of_mem ht,Set.indicator_of_mem ht]
  · simp [ht]

private theorem mask_smul (hs : MeasurableSet s) (a : ℂ) (f : H) :
    mask hs (a • f) = a • mask hs f := by
  apply Lp.ext
  filter_upwards [mask_ae hs (a • f), Lp.coeFn_smul a f, Lp.coeFn_smul a (mask hs f),
    mask_ae hs f] with t ha hb hc hf
  by_cases ht : t ∈ s <;> simp [ha,hb,hc,hf,ht]

private theorem mask_idem (hs : MeasurableSet s) (f : H) :
    mask hs (mask hs f) = mask hs f := by
  apply Lp.ext
  filter_upwards [mask_ae hs (mask hs f),mask_ae hs f] with t h₁ h₂
  by_cases ht : t ∈ s <;> simp [h₁,h₂,ht]

private theorem mask_diagonal (hs : MeasurableSet s) (f : H) :
    (⟪f,mask hs f⟫_ℂ).re = ∫ t in s, ‖f t‖^2 := by
  rw [← mask_norm_sq hs f, ← inner_self_eq_norm_sq (𝕜 := ℂ),
    mask_inner hs f (mask hs f), mask_idem, RCLike.re_to_complex]

private theorem sign_isometry (hs : MeasurableSet s) (f : H) :
    ‖mask hs f - mask hs.compl f‖ = ‖f‖ := by
  apply (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).mp
  rw [← square_integral, ← square_integral f]
  apply integral_congr_ae
  filter_upwards [Lp.coeFn_sub (mask hs f) (mask hs.compl f),
    mask_ae hs f, mask_ae hs.compl f] with t ha hb hc
  rw [ha,Pi.sub_apply,hb,hc]
  by_cases ht : t ∈ s <;> simp [ht]

private def eventLinear (U : H ≃ₗᵢ[ℂ] H) (hs : MeasurableSet s) : H →ₗ[ℂ] H where
  toFun f := U.symm (mask hs (U f) - mask hs.compl (U f))
  map_add' f g := by
    rw [map_add,mask_add,mask_add,add_sub_add_comm,map_add]
  map_smul' a f := by
    rw [map_smul,mask_smul,mask_smul,← smul_sub,map_smul]
    rfl

private theorem eventLinear_bound (U : H ≃ₗᵢ[ℂ] H) (hs : MeasurableSet s) (f : H) :
    ‖eventLinear U hs f‖ ≤ 1 * ‖f‖ := by
  change ‖U.symm (mask hs (U f) - mask hs.compl (U f))‖ ≤ _
  rw [U.symm.norm_map,sign_isometry,U.norm_map,one_mul]

/-- Pull back the measurable sign multiplier by a unitary. -/
def eventTest (U : H ≃ₗᵢ[ℂ] H) (hs : MeasurableSet s) : Operator :=
  (eventLinear U hs).mkContinuous 1 (eventLinear_bound U hs)

theorem eventTest_norm_le (U : H ≃ₗᵢ[ℂ] H) (hs : MeasurableSet s) :
    ‖eventTest U hs‖ ≤ 1 :=
  ContinuousLinearMap.opNorm_le_bound _ zero_le_one (eventLinear_bound U hs)

theorem eventTest_diagonal (U : H ≃ₗᵢ[ℂ] H) (hs : MeasurableSet s) (f : H) :
    (⟪f,eventTest U hs f⟫_ℂ).re =
      (∫ t in s, ‖U f t‖^2) - ∫ t in sᶜ, ‖U f t‖^2 := by
  change (⟪f, U.symm (mask hs (U f) - mask hs.compl (U f))⟫_ℂ).re = _
  rw [← U.inner_map_eq_flip, inner_sub_right, Complex.sub_re, mask_diagonal,mask_diagonal]

private theorem abs_split {f : ℝ → ℝ} (hf : Integrable f) :
    ∃ s : Set ℝ, MeasurableSet s ∧
      (∫ x, |f x|) = (∫ x in s, f x) - ∫ x in sᶜ, f x := by
  let h := hf.aestronglyMeasurable
  let s := {x | 0 ≤ h.mk f x}
  have hs : MeasurableSet s := measurableSet_le measurable_const h.stronglyMeasurable_mk.measurable
  refine ⟨s,hs,?_⟩
  have hp : (∫ x in s, |f x|) = ∫ x in s, f x := by
    apply setIntegral_congr_ae hs
    filter_upwards [h.ae_eq_mk] with x hx hxs
    exact abs_of_nonneg (hx.symm ▸ hxs)
  have hn : (∫ x in sᶜ, |f x|) = ∫ x in sᶜ, -f x := by
    apply setIntegral_congr_ae hs.compl
    filter_upwards [h.ae_eq_mk] with x hx hxs
    have hh : ¬ 0 ≤ h.mk f x := hxs
    exact abs_of_nonpos (hx.symm ▸ (not_le.mp hh).le)
  rw [← integral_add_compl hs hf.abs,hp,hn,integral_neg,sub_eq_add_neg]

end Mixed

open Mixed

variable {ρ σ : Operator} {s : Set ℝ}

namespace IsDensity

theorem eventTest_expectation (h : IsDensity ρ) (U : H ≃ₗᵢ[ℂ] H) (hs : MeasurableSet s) :
    (traceFunctional ρ (eventTest U hs)).re =
      (∫ t in s, born ρ U t) - ∫ t in sᶜ, born ρ U t := by
  have hu := (h.columns_expansion.unitary_mass U).summable
  have hl := Complex.hasSum_re (h.columns_expansion.traceFunctional_apply (eventTest U hs))
  apply hl.unique
  refine ((law_setIntegral hu s).sub (law_setIntegral hu sᶜ)).congr_fun ?_
  intro i
  exact eventTest_diagonal U hs _

/-- All unitary quadrature measurements contract the trace norm into L¹. -/
theorem born_le_traceNorm (h : IsDensity ρ) (h' : IsDensity σ) (U : H ≃ₗᵢ[ℂ] H) :
    (∫ t, |born ρ U t - born σ U t|) ≤ traceNorm (ρ-σ) := by
  have hr := h.born_integrable U
  have hs := h'.born_integrable U
  obtain ⟨s,hm,he⟩ := abs_split (hr.sub hs)
  refine le_trans ?_ (h.trace_test_le h' (eventTest_norm_le U hm))
  refine le_trans ?_ (Complex.re_le_norm _)
  rw [Complex.sub_re,h.eventTest_expectation,h'.eventTest_expectation]
  simp only [Pi.sub_apply] at he
  rw [he,integral_sub hr.restrict hs.restrict,integral_sub hr.restrict hs.restrict]
  exact le_of_eq (by ring)

/-- Trace-norm convergence controls even a varying choice of unitary
measurement, with the same unitary on the two states at each index. -/
theorem born_tendsto_of_traceNorm (h : IsDensity ρ) {v : ℕ → Operator}
    (hv : ∀ n, IsDensity (v n)) (ht : Tendsto (fun n => traceNorm (v n - ρ)) atTop (𝓝 0))
    (U : ℕ → H ≃ₗᵢ[ℂ] H) :
    Tendsto (fun n => ∫ t, |born (v n) (U n) t - born ρ (U n) t|) atTop (𝓝 0) :=
  squeeze_zero (fun _ => integral_nonneg fun _ => abs_nonneg _)
    (fun n => (hv n).born_le_traceNorm h (U n)) ht

end IsDensity

theorem IsExpansion.approx_born_uniform {u : ℕ → H} (h : IsExpansion ρ u)
    (U : ℕ → H ≃ₗᵢ[ℂ] H) :
    Tendsto (fun n => ∫ t, |born (approx u n).op (U n) t - born ρ (U n) t|) atTop (𝓝 0) :=
  h.isDensity.born_tendsto_of_traceNorm h.approx_density h.approx_traceNorm_tendsto U







end JointEntropy.Quantum
