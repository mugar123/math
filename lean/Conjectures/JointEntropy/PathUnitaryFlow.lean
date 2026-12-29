import Conjectures.JointEntropy.PathUnitarySmooth

/-!
Differentiation of the evolution in the original coordinates and in the
physical momentum representation. The chain rules below apply to the
Schwartz topology without choosing a norm.
-/

open Real MeasureTheory Filter Topology
open scoped SchwartzMap
noncomputable section
namespace JointEntropy.Path
open Quantum

section Rules
variable {E : Type*} [AddCommGroup E] [TopologicalSpace E] [Module ℝ E]
    [ContinuousSMul ℝ E] [ContinuousAdd E]

omit [ContinuousAdd E] in
theorem map_hasDerivAt {F : ℝ → S} {v : S} {r : ℝ} (L : S →L[ℝ] E)
    (h : HasDerivAt F v r) : HasDerivAt (fun t => L (F t)) (L v) r := by
  rw [hasDerivAt_iff_hasFDerivAt, hasFDerivAt_iff_isLittleOTVS]
  have hl := L.isBigOTVS_comp.trans_isLittleOTVS h.hasFDerivAt.isLittleOTVS
  simpa only [Function.comp_def, map_sub, ContinuousLinearMap.toSpanSingleton_apply,
    map_smul] using! hl

theorem reparam_hasDerivAt {F : ℝ → E} {v : E} {u : ℝ} {a : ℝ → ℝ} {b : ℝ}
    (h : HasDerivAt F v (a u)) (ha : HasDerivAt a b u) :
    HasDerivAt (fun t => F (a t)) (b • v) u := by
  rw [hasDerivAt_iff_hasFDerivAt, hasFDerivAt_iff_isLittleOTVS]
  have h₁ := (h.hasFDerivAt.isLittleOTVS.comp_tendsto ha.continuousAt).trans_isBigOTVS
    ha.hasFDerivAt.isBigOTVS_sub
  have h₂ := (ContinuousLinearMap.toSpanSingleton ℝ v).isBigOTVS_comp.trans_isLittleOTVS
    ha.hasFDerivAt.isLittleOTVS
  refine (h₁.add h₂).congr_left (fun x => ?_)
  simp only [Function.comp_apply, ContinuousLinearMap.toSpanSingleton_apply,
    Pi.add_apply, sub_smul, smul_eq_mul, smul_smul, sub_add_sub_cancel]

end Rules

theorem generator_evol (r : ℝ) (f : S) :
    generator (evol r f) = evol r (generator f) := by
  apply turn.injective
  rw [← generator_turn, turn_evol, dilationGenerator_dilation, generator_turn, turn_evol]

/-- The actual Schrödinger equation in Schwartz space at every real time. -/
theorem evol_hasDerivAt (f : S) (r : ℝ) :
    HasDerivAt (fun t => evol t f) (generator (evol r f)) r := by
  have h := map_hasDerivAt (turn.symm.toContinuousLinearMap.restrictScalars ℝ)
    (dilation_hasDerivAt (turn f) r)
  rw [← turn_evol, generator_turn] at h
  change HasDerivAt _ (turn.symm (turn _)) _ at h
  rwa [ContinuousLinearEquiv.symm_apply_apply] at h

theorem continuous_evol (f : S) : Continuous (fun t => evol t f) :=
  continuous_iff_continuousAt.mpr fun t => (evol_hasDerivAt f t).hasFDerivAt.continuousAt

theorem physical_evol_hasDerivAt (f : S) (r : ℝ) :
    HasDerivAt (fun t => physical (evol t f)) (-generator (physical (evol r f))) r := by
  rw [← physical_generator]
  exact map_hasDerivAt (physical.toContinuousLinearMap.restrictScalars ℝ) (evol_hasDerivAt f r)

/-- The strong Hilbert-space equation on the invariant Schwartz core. -/
theorem evolH_hasDerivAt (f : S) (r : ℝ) :
    HasDerivAt (fun t => evolH t (f.toLp 2)) ((generator (evol r f)).toLp 2) r := by
  have h := map_hasDerivAt (SchwartzMap.toLpCLM ℝ ℂ 2 volume) (evol_hasDerivAt f r)
  simpa only [SchwartzMap.toLpCLM_apply, evol_toLp] using! h








end JointEntropy.Path
