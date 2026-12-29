import Conjectures.JointEntropy.MixedApprox
import Conjectures.JointEntropy.MixedBorn

/-!
The normalized finite ensembles converge in operator norm and their
measured densities converge in L¹ for every fixed unitary representation.
These conclusions do not require a bound on photon number. When the
number distribution has a finite mean, the same approximants converge in
mean photon number.
-/

open MeasureTheory InnerProductSpace Filter Topology
open scoped ComplexConjugate InnerProductSpace SchwartzMap
noncomputable section
namespace JointEntropy.Quantum
open Mixed

variable {ρ : H →L[ℂ] H} {u : ℕ → H} {E : ℝ}

namespace IsExpansion

theorem approx_lawVec_tendsto (h : IsExpansion ρ u) (U : H ≃ₗᵢ[ℂ] H) :
    Tendsto (fun n => lawVec (fun i => U (approx u n i).ket)) atTop
      (𝓝 (lawVec (fun i => U (u i)))) := by
  simp only [lawVec, tsum_fintype]
  refine h.approx_tendsto (fun f => square (U f)) (by simp) ?_ ?_
  · intro c f
    rw [map_smul, square_smul]
  · refine lawVec_tendsto (u := fun i => U (u i)) (v := fun n i => U (cut n u i))
      h.mass.summable ?_ ?_
    · intro n i
      rw [LinearIsometryEquiv.norm_map]
      exact pow_le_pow_left₀ (norm_nonneg _) (norm_cut_le u n i) _
    · exact fun i => (U.continuous.tendsto _).comp (cut_tendsto u i)

/-- Convergence of the measurement law to the actual operator-level law. -/
theorem approx_born_tendsto (h : IsExpansion ρ u) (U : H ≃ₗᵢ[ℂ] H) :
    Tendsto (fun n => ∫ x, |born (approx u n).op U x - born ρ U x|) atTop (𝓝 0) := by
  have ht := (h.approx_lawVec_tendsto U).dist
    (tendsto_const_nhds (x := lawVec (fun i => U (u i))))
  rw [dist_self] at ht
  refine ht.congr' (Eventually.of_forall fun n => ?_)
  rw [lawVec_dist ((h.approx_expansion n).unitary_mass U).summable (h.unitary_mass U).summable]
  apply integral_congr_ae
  filter_upwards [h.born_eq U, (h.approx_expansion n).born_eq U] with x hx hn
  rw [hn, hx]
  rfl

theorem approx_position_tendsto (h : IsExpansion ρ u) :
    Tendsto (fun n => ∫ x, |(approx u n).bornX x - born ρ positionRep x|) atTop (𝓝 0) := by
  refine (h.approx_born_tendsto positionRep).congr' (Eventually.of_forall fun n => ?_)
  apply integral_congr_ae
  filter_upwards [(approx u n).born_position (h.approx_density n)] with x hx
  rw [hx]

theorem approx_momentum_tendsto (h : IsExpansion ρ u) :
    Tendsto (fun n => ∫ x, |(approx u n).bornP x - born ρ momentumRep x|) atTop (𝓝 0) := by
  refine (h.approx_born_tendsto momentumRep).congr' (Eventually.of_forall fun n => ?_)
  apply integral_congr_ae
  filter_upwards [(approx u n).born_momentum (h.approx_density n) (approx_domain u n)] with x hx
  rw [hx]

private theorem continuous_outer {V : Type} [NormedAddCommGroup V] [InnerProductSpace ℂ V] :
    Continuous (fun f : V => rankOne ℂ f f) :=
  (rankOne ℂ (E := V) (F := V)).flip.continuous.clm_apply continuous_id

private theorem scale_outer (c : ℝ) (f : H) :
    rankOne ℂ ((c : ℂ) • f) ((c : ℂ) • f) = c^2 • rankOne ℂ f f := by
  rw [map_smulₛₗ, Complex.conj_ofReal, map_smul, _root_.smul_apply,
    smul_smul, ← Complex.ofReal_mul, Complex.coe_smul, sq]
  rfl

theorem approx_op_tendsto (h : IsExpansion ρ u) :
    Tendsto (fun n => (approx u n).op) atTop (𝓝 ρ) := by
  refine h.approx_tendsto (fun f => rankOne ℂ f f) (by simp) scale_outer ?_
  rw [← h.op.tsum_eq]
  apply tendsto_tsum_of_dominated_convergence h.mass.summable
  · intro i
    exact (continuous_outer.tendsto _).comp (cut_tendsto u i)
  · refine Eventually.of_forall fun n i => ?_
    rw [norm_rankOne, ← sq]
    exact pow_le_pow_left₀ (norm_nonneg _) (norm_cut_le u n i) _

end IsExpansion

/-- A single sequence of genuine finite Schwartz ensembles approximates
an arbitrary finite-energy density. All weights, means and laws refer to
the very same normalized operators. -/
theorem IsDensity.finite_approximation (h : IsDensity ρ) (he : HasEnergy ρ E) :
    ∃ (w : ∀ n : ℕ, Ensemble (n+2)) (p e : ℕ → ℝ),
      (∀ n, IsDensity (w n).op ∧ HasEnergy (w n).op (e n) ∧
        0 < p n ∧ w n 0 = vacuum.scale (Real.sqrt (p n)) ∧
        ∀ i, (w n i).InDomain ∧ ∃ s : 𝓢(ℝ,ℂ), (w n i).ψ = ⇑s) ∧
      Tendsto p atTop (𝓝 0) ∧ Tendsto e atTop (𝓝 E) ∧
      Tendsto (fun n => (w n).op) atTop (𝓝 ρ) ∧
      Tendsto (fun n => ∫ x, |(w n).bornX x - born ρ positionRep x|) atTop (𝓝 0) ∧
      Tendsto (fun n => ∫ x, |(w n).bornP x - born ρ momentumRep x|) atTop (𝓝 0) := by
  let u := columns ρ
  have hu : IsExpansion ρ u := h.columns_expansion
  exact ⟨approx u, Mixed.residual u, fun n => ∑ i, Fock.energy (approx u n i).ket,
    fun n => ⟨hu.approx_density n, hu.approx_hasEnergy n, hu.residual_pos n,
      approx_zero u n, fun i => ⟨approx_domain u n i, approx_schwartz u n i⟩⟩,
    hu.residual_tendsto, hu.approx_energy_tendsto he, hu.approx_op_tendsto,
    hu.approx_position_tendsto, hu.approx_momentum_tendsto⟩





end JointEntropy.Quantum
