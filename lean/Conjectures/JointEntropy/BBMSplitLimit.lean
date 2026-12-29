import Conjectures.JointEntropy.BBMSplitProjection
import Conjectures.JointEntropy.MixedSobolev
import Conjectures.JointEntropy.Continuity

/-! Sharp BBM on the full finite-energy form domain. Normalize a tail
of the Hermite projections on which no vector vanishes. Energy convergence
supplies a common second moment and a common Sobolev bound for both
measurements. The L¹ entropy continuity theorem then passes the finite
inequality to the original vector. -/

open Real MeasureTheory Set Filter Topology
noncomputable section
namespace JointEntropy.BBM

open Quantum Quantum.Mixed

variable {u : H} {v : ℕ → H}

private lemma energy_scaled (a : ℝ) (u : H) :
    Fock.energy ((a:ℂ) • u) = a^2 * Fock.energy u := by
  rw [Fock.energy, Fock.energy, ← tsum_mul_left]
  apply tsum_congr
  intro k
  rw [Fock.coeff, Fock.coeff, inner_smul_right, norm_mul, mul_pow, Complex.norm_real,
    Real.norm_eq_abs, sq_abs, mul_left_comm]

/-- Every normalized finite-energy vector is the L² limit of normalized
finite-level vectors with a uniform energy bound. -/
theorem normalized_projections (hu : Fock.FiniteEnergy u) (hm : ‖u‖^2 = 1) :
    ∃ (v : ℕ → H) (K : ℝ), Tendsto v atTop (𝓝 u) ∧
      (∀ n, ‖v n‖^2 = 1) ∧ (∀ n, ∃ N, Fock.proj N (v n) = v n) ∧
      (∀ n, Fock.FiniteEnergy (v n)) ∧ (∀ n, bound (v n) ≤ K) := by
  let a := fun n => ‖Fock.proj n u‖⁻¹
  let g := fun n => (a n : ℂ) • Fock.proj n u
  have hn : ‖u‖ = 1 := (sq_eq_sq₀ (norm_nonneg _) zero_le_one).mp (by simpa using hm)
  have ht := Fock.proj_tendsto u
  have hr : Tendsto (fun n => ‖Fock.proj n u‖) atTop (𝓝 1) := hn ▸ ht.norm
  have ha : Tendsto a atTop (𝓝 1) := by simpa using hr.inv₀ one_ne_zero
  have hg : Tendsto g atTop (𝓝 u) := by
    simpa only [g, Function.comp_apply, Complex.ofReal_one, one_smul] using
      ((Complex.continuous_ofReal.tendsto 1).comp ha).smul ht
  have he : Tendsto (fun n => Fock.energy (g n)) atTop (𝓝 (Fock.energy u)) := by
    simp only [g, energy_scaled]
    simpa only [one_pow, one_mul] using (ha.pow 2).mul hu.proj_tendsto
  have hb : Tendsto (fun n => bound (g n)) atTop (𝓝 (bound u)) :=
    (he.const_mul 2).add (hg.norm.pow 2)
  obtain ⟨m, hm'⟩ := eventually_atTop.mp
    ((hr.eventually_const_lt zero_lt_one).and (hb.eventually_lt_const (lt_add_one (bound u))))
  refine ⟨fun n => g (n+m), bound u + 1, hg.comp (tendsto_add_atTop_nat m),
    ?_, ?_, ?_, fun n => (hm' (n+m) (by omega)).2.le⟩
  · intro n
    have hp := (hm' (n+m) (by omega)).1
    dsimp only [g,a]
    rw [norm_smul, Complex.norm_real, Real.norm_eq_abs,
      abs_of_pos (inv_pos.mpr hp), inv_mul_cancel₀ hp.ne', one_pow]
  · exact fun n => ⟨n+m, by simp only [g, map_smul, Fock.proj_idem]⟩
  · exact fun n => ((Fock.proj_finite (n+m) u).graph.smul _).finiteEnergy

private lemma square_tendsto (hv : Tendsto v atTop (𝓝 u)) :
    Tendsto (fun n => ∫ x, |‖v n x‖^2 - ‖u x‖^2|) atTop (𝓝 0) := by
  have h := ((continuous_square.tendsto _).comp hv).dist (tendsto_const_nhds (x := square u))
  rw [dist_self] at h
  refine h.congr' (Eventually.of_forall fun n => ?_)
  rw [Function.comp_apply, L1.dist_eq_integral_dist]
  apply integral_congr_ae
  filter_upwards [square_ae (v n), square_ae u] with x hx hy
  rw [hx, hy, Real.dist_eq]

private theorem quadrature_limit {K : ℝ} (hv : Tendsto v atTop (𝓝 u))
    (hf : ∀ n, Fock.FiniteEnergy (v n)) (hk : ∀ n, bound (v n) ≤ K)
    {A B : H → H} {U : H ≃ₗᵢ[ℂ] H} (ha : Fock.Factor A) (hb : Fock.Factor B)
    (hd : Diagonalizes U A)
    (hs : ∀ n, ∀ᵐ x, ‖U (v n) x‖^2 ≤ 2 * ‖v n‖ * ‖B (v n)‖) :
    EntropyIntegrable (fun x => ‖U u x‖^2) ∧
      Tendsto (fun n => entropy (fun x => ‖U (v n) x‖^2)) atTop
        (𝓝 (entropy (fun x => ‖U u x‖^2))) := by
  have hy (n) : ∀ᵐ x, ‖U (v n) x‖^2 ∈ Icc 0 (2*K) := by
    filter_upwards [hs n] with x hx
    have h₁ : ‖v n‖^2 ≤ K := (Fock.Factor.identity.norm_bound (hf n)).trans (hk n)
    have h₂ := (hb.norm_bound (hf n)).trans (hk n)
    exact ⟨sq_nonneg _, hx.trans (by linarith only [h₁, h₂, sq_nonneg (‖v n‖ - ‖B (v n)‖)])⟩
  have hi (n) : Integrable (fun x => ‖U (v n) x‖ ^ 2 * x^2) :=
    (square_integrable _).congr (hd.second (hf n)).symm
  have hm (n) : (∫ x, ‖U (v n) x‖^2 * x^2) ≤ K := by
    rw [integral_congr_ae (hd.second (hf n)), square_integral, LinearIsometryEquiv.norm_map]
    exact (ha.norm_bound (hf n)).trans (hk n)
  have ht : Tendsto (fun n => U (v n)) atTop (𝓝 (U u)) := (U.continuous.tendsto _).comp hv
  obtain ⟨_, he, _, hh⟩ := tendsto_entropy_of_tendsto_L1 hy
    (fun n => square_integrable _) hi hm (square_integrable _) (square_tendsto ht)
  exact ⟨he, hh⟩

/-- Sharp one-dimensional entropic uncertainty with both defining
integrands absolutely integrable, for the full number form domain. -/
theorem finiteEnergy_BBM (hu : Fock.FiniteEnergy u) (hm : ‖u‖^2 = 1) :
    EntropyIntegrable (fun x => ‖u x‖^2) ∧
    EntropyIntegrable (fun p => ‖momentumRep u p‖^2) ∧
    vacEntropy ≤ entropy (fun x => ‖u x‖^2) + entropy (fun p => ‖momentumRep u p‖^2) := by
  obtain ⟨v, _, ht, hv, hp, hf, hk⟩ := normalized_projections hu hm
  obtain ⟨ix, hx⟩ := quadrature_limit ht hf hk .position .momentum position_diagonal
    (fun n => (sobolev_amplitudes (hf n)).1)
  obtain ⟨ip, hy⟩ := quadrature_limit ht hf hk .momentum .position momentum_diagonal
    (fun n => (sobolev_amplitudes (hf n)).2)
  refine ⟨ix, ip, ge_of_tendsto' (hx.add hy) ?_⟩
  intro n
  obtain ⟨_, hn⟩ := hp n
  exact Split.projected_uncertainty hn (hv n)

/-- In particular, the physical wave convention of the paper requires
no sign or nonvanishing hypothesis on the wavefunction. -/
theorem wave_BBM {w : Wave} (hw : w.InDomain) (hm : (∫ x, ‖w.ψ x‖^2) = 1) :
    vacEntropy ≤ entropy (fun x => ‖w.ψ x‖^2) + entropy (fun p => ‖w.momentum p‖^2) := by
  rw [← Split.entropy_ae w.ae_ket, ← Split.entropy_ae (momentumRep_ae hw)]
  exact (finiteEnergy_BBM (Fock.wave_forms hw).finiteEnergy
    ((Cov.ket_norm_integral w.ae_ket).trans hm)).2.2

/-- This discharges the positive-amplitude uncertainty premise in the
Fisher estimate. -/
theorem positiveBBM : Barrier.PositiveBBM := fun _ h _ hm => wave_BBM h hm






end JointEntropy.BBM
