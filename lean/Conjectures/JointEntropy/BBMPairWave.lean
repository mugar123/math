import Conjectures.JointEntropy.BBMPair

/-! Relating joint-amplitude derivatives to the paired Fisher estimate,
and computing the energy in the normalization of the Schrödinger model. -/

open Real MeasureTheory Set
open Complex (I)
open scoped InnerProductSpace
noncomputable section
namespace JointEntropy.BBM
open Quantum Cov

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
variable {t : ℝ} {f : ℝ → ℝ} {F G : ℝ × ℝ → E}

/-- Differentiate the marginal as the squared L² norm of a row of the
joint amplitude. This avoids a pointwise interchange of differentiation
and integration. -/
theorem Marginal.of_rows {U V : ℝ → Lp E 2 (volume : Measure ℝ)}
    (hU : ∀ᵐ x, ⇑(U x) =ᵐ[volume] fun y => F (x,y))
    (hV : ∀ᵐ x, ⇑(V x) =ᵐ[volume] fun y => G (x,y))
    (hf : f = fun x => ‖U x‖ ^ 2)
    (hd : ∀ᵐ x, HasDerivAt U ((↑(√t) : ℂ) • V x - (x:ℂ) • U x) x) :
    Marginal t f F G := by
  subst f
  have pair {u v : Lp E 2 (volume : Measure ℝ)} {a b : ℝ → E}
      (ha : ⇑u =ᵐ[volume] a) (hb : ⇑v =ᵐ[volume] b) :
      (⟪u,v⟫_ℂ).re = ∫ y, (⟪a y,b y⟫_ℂ).re := by
    rw [L2.inner_def, ← RCLike.re_to_complex, ← integral_re (L2.integrable_inner (𝕜 := ℂ) u v)]
    apply integral_congr_ae
    filter_upwards [ha, hb] with y hy hy'
    rw [hy, hy', RCLike.re_to_complex]
  constructor
  · filter_upwards [hU] with x hu
    simpa only [← RCLike.re_to_complex, inner_self_eq_norm_sq] using pair hu hu
  · filter_upwards [hU, hV, hd] with x hu hv h
    refine (Current.density_deriv h).congr_deriv ?_
    have he : (⟪U x,U x⟫_ℂ).re = ‖U x‖ ^ 2 := inner_self_eq_norm_sq (𝕜 := ℂ) _
    rw [inner_sub_right, inner_smul_right, inner_smul_right,
      Complex.sub_re, Complex.re_ofReal_mul, Complex.re_ofReal_mul, pair hu hv, he]
    ring

variable {X P : ℝ → ℝ → ℝ} {ψ : Wave}

/-- The canonical commutator and Plancherel give precisely the energy
lost by the annihilation operator. Multiplication of the annihilation
amplitude by a constant phase does not affect this energy. -/
theorem wave_energy (h : ψ.InDomain) (hm : (∫ x, ‖ψ.ψ x‖^2) = 1) :
    ‖h.pKet - I • h.xKet‖ ^ 2 =
      raw (fun x => ‖ψ.ψ x‖^2) 2 + raw (fun p => ‖ψ.momentum p‖^2) 2 - 1 := by
  have hx : ‖h.xKet‖ ^ 2 = raw (fun x => ‖ψ.ψ x‖^2) 2 := by
    rw [Wave.InDomain.xKet, ket_norm_integral h.2.1.coeFn_toLp, raw]
    refine integral_congr_ae (ae_of_all _ fun x => ?_)
    dsimp only
    rw [Xop, norm_mul, Complex.norm_real, Real.norm_eq_abs, mul_pow, sq_abs, mul_comm]
  have hp : raw (fun p => ‖ψ.momentum p‖^2) 2 = ‖h.pKet‖^2 := (Barrier.momentum_second h).2
  rw [oscillator_identity, hx, hp, ket_norm_integral ψ.ae_ket, hm]

/-- The analytic data that remain to be realized in the pure case.
There is no positivity requirement on the wavefunction. -/
def WaveFlows (E : Type*) [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    {ψ : Wave} (h : ψ.InDomain) : Prop :=
  ∃ X P : ℝ → ℝ → ℝ, Flow (fun x => ‖ψ.ψ x‖^2) X ∧
    Flow (fun p => ‖ψ.momentum p‖^2) P ∧
    ∀ t ∈ Ioo (0:ℝ) 1, SplitAt E (‖h.pKet - I • h.xKet‖^2) t (X t) (P (1-t))

theorem WaveFlows.uncertainty {h : ψ.InDomain} (q : WaveFlows E h) :
    vacEntropy ≤ entropy (fun x => ‖ψ.ψ x‖^2) + entropy (fun p => ‖ψ.momentum p‖^2) := by
  obtain ⟨_, _, hx, hp, hs⟩ := q
  exact BBM.uncertainty hx hp hs (wave_energy h hx.final_law.mass)

/-- Connect the flow construction for positive real amplitudes to the
auxiliary Fisher bound in the marginal comparison theorem. -/
theorem positiveBBM_of_flows (E : Type*) [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    (h : ∀ ψ : Wave, ∀ hd : ψ.InDomain, (∀ x, ψ.ψ x = ↑‖ψ.ψ x‖ ∧ 0 < ‖ψ.ψ x‖) →
      (∫ x, ‖ψ.ψ x‖^2) = 1 → WaveFlows E hd) : Barrier.PositiveBBM :=
  fun ψ hd hψ hm => (h ψ hd hψ hm).uncertainty

/-- For a finite ensemble the trace gives the same unit term by summing
the commutator identity over the amplitudes. -/
theorem ensemble_uncertainty {n : ℕ} {u : Ensemble n} (h : ∀ i, (u i).InDomain)
    (ht : u.tr = 1) (hx : Flow u.bornX X) (hp : Flow u.bornP P)
    (hs : ∀ t ∈ Ioo (0:ℝ) 1, SplitAt E (oscillatorLoss u h) t (X t) (P (1-t))) :
    vacEntropy ≤ entropy u.bornX + entropy u.bornP := by
  apply uncertainty hx hp hs
  rw [oscillator_sum u h ht, formXX_eq_raw, formPP_eq_raw u h hp.final_law.second]







end JointEntropy.BBM
