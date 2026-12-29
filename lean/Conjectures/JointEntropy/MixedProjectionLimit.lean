import Conjectures.JointEntropy.MixedProjectionEnergy

/-!
# Trace norm and moment limits for photon projections

All estimates use the complete sequence of columns, including for the
square root of the density. A common summable majorant handles arbitrary
pairs of the identity, position and momentum in the form domain.
-/

open MeasureTheory InnerProductSpace Filter Topology
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.Quantum
open Fock (Factor)
open Mixed

variable {ρ : Operator} {u : ℕ → H} {E : ℝ} {A B : H → H}

namespace Mixed

theorem bound_proj_le (n : ℕ) {f : H} (hf : Fock.FiniteEnergy f) :
    bound (Fock.proj n f) ≤ bound f :=
  add_le_add (mul_le_mul_of_nonneg_left (hf.proj_le n) (by norm_num))
    (pow_le_pow_left₀ (norm_nonneg _) (Fock.proj_norm_le n f) _)

theorem proj_distance_le (hA : Factor A) {f : H} (hf : Fock.FiniteEnergy f) (n : ℕ) :
    ‖A (Fock.proj n f) - A f‖^2 ≤ 4 * bound f := by
  have hc := (hA.norm_bound (Fock.proj_finite n f)).trans (bound_proj_le n hf)
  have hb : ‖A f‖^2 ≤ bound f := hA.norm_bound hf
  refine (pow_le_pow_left₀ (norm_nonneg _) (norm_sub_le _ _) 2).trans ?_
  nlinarith only [hc, hb, sq_nonneg (‖A (Fock.proj n f)‖ - ‖A f‖)]

end Mixed

namespace IsExpansion

/-- Summability of the squared Hilbert–Schmidt distances at each cutoff. -/
theorem proj_distance_summable (h : IsExpansion ρ u) (he : HasEnergy ρ E)
    (hA : Factor A) (n : ℕ) :
    Summable fun i => ‖A (Fock.proj n (u i)) - A (u i)‖^2 :=
  ((h.bound_sum he).summable.mul_left 4).of_nonneg_of_le (fun _ => sq_nonneg _)
    fun i => proj_distance_le hA ((h.hasEnergy_iff.mp he).1 i) n

/-- Applied to the square-root expansion this is Hilbert–Schmidt convergence
of A Πₙ ρ^(1/2) to A ρ^(1/2), including all oscillator columns. -/
theorem proj_distance_tendsto (h : IsExpansion ρ u) (he : HasEnergy ρ E)
    (hA : Factor A) :
    Tendsto (fun n => ∑' i, ‖A (Fock.proj n (u i)) - A (u i)‖^2) atTop (𝓝 0) := by
  have hf := (h.hasEnergy_iff.mp he).1
  have ht (i : ℕ) : Tendsto (fun n => ‖A (Fock.proj n (u i)) - A (u i)‖^2)
      atTop (𝓝 0) := by
    simpa only [sub_self, norm_zero, zero_pow (by decide : 2 ≠ 0)] using
      (((hA.proj_tendsto (hf i)).sub_const (A (u i))).norm.pow 2)
  have hs := tendsto_tsum_of_dominated_convergence
    (f := fun n i => ‖A (Fock.proj n (u i)) - A (u i)‖^2)
    (g := fun _ => (0:ℝ)) ((h.bound_sum he).summable.mul_left 4) ht
    (Eventually.of_forall fun n i => (Real.norm_of_nonneg (sq_nonneg _)).trans_le
      (proj_distance_le hA (hf i) n))
  simpa only [tsum_zero] using hs

/-- A homogeneous quadratic observable on the projected columns converges
after normalization and mixing, provided the unnormalized columns are
dominated by a summable sequence. -/
theorem photon_observable_tendsto {V : Type} [NormedAddCommGroup V] [NormedSpace ℝ V]
    [CompleteSpace V] (h : IsExpansion ρ u) (F : H → V)
    (hs : ∀ (c : ℝ) (f : H), F ((c : ℂ) • f) = c^2 • F f)
    {b : ℕ → ℝ} (hb : Summable b)
    (hbound : ∀ n i, ‖F (Fock.proj n (u i))‖ ≤ b i)
    (hlim : ∀ i, Tendsto (fun n => F (Fock.proj n (u i))) atTop (𝓝 (F (u i))))
    {L : V} (hL : HasSum (fun i => F (u i)) L)
    {g : ℕ → V} (hg : ∀ n, HasSum (fun i => F (photonColumns ρ u n i)) (g n)) :
    Tendsto g atTop (𝓝 L) := by
  have hp : Tendsto (fun n => ∑' i, F (Fock.proj n (u i))) atTop (𝓝 L) := by
    rw [← hL.tsum_eq]
    exact tendsto_tsum_of_dominated_convergence hb hlim (Eventually.of_forall hbound)
  have ht := (h.isDensity.photonScale_tendsto.smul hp).add
    (h.isDensity.photonVacuum_tendsto.smul (tendsto_const_nhds (x := F vacuum.ket)))
  rw [one_smul, zero_smul, add_zero] at ht
  refine ht.congr' (Eventually.of_forall fun n => ?_)
  exact (h.photon_sum n F hs (hb.of_norm_bounded (hbound n)).hasSum).unique (hg n)

end IsExpansion

namespace IsDensity

/-- Squared Hilbert–Schmidt norm of the number-form weighted square
root, expressed by its squared column norms in the oscillator basis. -/
theorem weighted_root_sum (h : IsDensity ρ) (he : HasEnergy ρ E) :
    HasSum (fun i => ‖columns ρ i‖^2 + Fock.energy (columns ρ i)) (1 + E) :=
  h.columns_expansion.mass.add (h.columns_energy he).2

theorem root_proj_distance (h : IsDensity ρ) (he : HasEnergy ρ E) (hA : Factor A) :
    (∀ n, Summable fun i => ‖A (Fock.proj n (columns ρ i)) - A (columns ρ i)‖^2) ∧
    Tendsto (fun n => ∑' i, ‖A (Fock.proj n (columns ρ i)) - A (columns ρ i)‖^2)
      atTop (𝓝 0) :=
  ⟨h.columns_expansion.proj_distance_summable he hA,
    h.columns_expansion.proj_distance_tendsto he hA⟩

private theorem photon_dual_tendsto {V : Type} [NormedAddCommGroup V] [NormedSpace ℂ V]
    (h : IsExpansion ρ u) (F : H → V →L[ℂ] ℂ)
    (hs : ∀ (c : ℝ) (f : H), F ((c : ℂ) • f) = c^2 • F f)
    (hf : Continuous F) (hb : ∀ f, ‖F f‖ ≤ ‖f‖^2)
    {L : V →L[ℂ] ℂ} (hL : HasSum (fun i => F (u i)) L)
    {g : ℕ → V →L[ℂ] ℂ} (hg : ∀ n, HasSum (fun i => F (photonColumns ρ u n i)) (g n)) :
    Tendsto g atTop (𝓝 L) :=
  h.photon_observable_tendsto F hs h.mass.summable
    (fun n i => (hb _).trans (pow_le_pow_left₀ (norm_nonneg _) (Fock.proj_norm_le n (u i)) _))
    (fun i => (hf.tendsto _).comp (Fock.proj_tendsto (u i))) hL hg

private theorem photon_dual_norm {V : Type} [NormedAddCommGroup V] [NormedSpace ℂ V]
    {a : V →L[ℂ] ℂ} {g : ℕ → V →L[ℂ] ℂ} (ht : Tendsto g atTop (𝓝 a)) :
    Tendsto (fun n => ‖g n - a‖) atTop (𝓝 0) := by
  simpa only [sub_self, norm_zero] using (ht.sub_const a).norm

theorem projected_traceFunctional_tendsto (h : IsDensity ρ) :
    Tendsto (fun n => traceFunctional (projected ρ n)) atTop (𝓝 (traceFunctional ρ)) :=
  photon_dual_tendsto h.columns_expansion vectorFunctional vectorFunctional_scale
    vectorFunctional_continuous vectorFunctional_norm_le h.columns_expansion.traceFunctional_sum
    (fun n => (h.columns_expansion.projected_expansion n).traceFunctional_sum)

/-- Convergence in the unhalved trace norm without any energy condition. -/
theorem projected_traceNorm_tendsto (h : IsDensity ρ) :
    Tendsto (fun n => traceNorm (projected ρ n - ρ)) atTop (𝓝 0) := by
  simp_rw [fun n => (h.projected_density n).traceNorm_sub_eq h]
  exact photon_dual_norm h.projected_traceFunctional_tendsto

theorem projected_born_tendsto (h : IsDensity ρ) (U : ℕ → H ≃ₗᵢ[ℂ] H) :
    Tendsto (fun n => ∫ t, |born (projected ρ n) (U n) t - born ρ (U n) t|) atTop (𝓝 0) :=
  h.born_tendsto_of_traceNorm h.projected_density h.projected_traceNorm_tendsto U

/-- Position and momentum first, second and complex cross moments. -/
theorem projected_moment_tendsto (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hA : Factor A) (hB : Factor B) :
    Tendsto (fun n => moment (projected ρ n) A B) atTop (𝓝 (moment ρ A B)) := by
  have hc := h.columns_expansion
  have hf := (hc.hasEnergy_iff.mp he).1
  refine hc.photon_observable_tendsto (fun f => ⟪A f, B f⟫_ℂ) ?_ (hc.bound_sum he).summable
    (fun n i => ?_) (fun i => ?_) (hc.moment_sums he hA hB).2
    (fun n => ((hc.projected_expansion n).moment_sums (h.projected_hasEnergy n) hA hB).2)
  · intro c f
    rw [hA.smul, hB.smul, inner_smul_left, inner_smul_right, Complex.conj_ofReal,
      ← mul_assoc, ← Complex.ofReal_mul, sq, Complex.real_smul]
  · exact (form_le hA hB (Fock.proj_finite n _)).trans (bound_proj_le n (hf i))
  · exact (hA.proj_tendsto (hf i)).inner (𝕜 := ℂ) (hB.proj_tendsto (hf i))

theorem projected_mean_tendsto (h : IsDensity ρ) (he : HasEnergy ρ E) (hA : Factor A) :
    Tendsto (fun n => mean (projected ρ n) A) atTop (𝓝 (mean ρ A)) :=
  (Complex.continuous_re.tendsto _).comp (h.projected_moment_tendsto he .identity hA)

theorem projected_covEntry_tendsto (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hA : Factor A) (hB : Factor B) :
    Tendsto (fun n => covEntry (projected ρ n) A B) atTop (𝓝 (covEntry ρ A B)) :=
  ((Complex.continuous_re.tendsto _).comp (h.projected_moment_tendsto he hA hB)).sub
    ((h.projected_mean_tendsto he hA).mul (h.projected_mean_tendsto he hB))

end IsDensity











end JointEntropy.Quantum
