import Conjectures.JointEntropy.MixedRaw
import Conjectures.JointEntropy.ContinuityTail
import Conjectures.JointEntropy.Current

/-!
The one-dimensional Sobolev estimate for scalar amplitudes and the two
quadrature densities. Oscillator partial sums extend the scalar bounds to
the full form domain. Cauchy–Schwarz then handles a countable expansion.
-/

open Real MeasureTheory InnerProductSpace Filter Topology Set
open scoped ENNReal InnerProductSpace
noncomputable section
namespace JointEntropy.Quantum
open Cov Mixed

/-- The scalar Sobolev estimate with no normalization or position moment
assumption. The derivative only needs to be square integrable. -/
theorem sobolev_sq {F G : ℝ → ℂ} (hd : ∀ t, HasDerivAt F (G t) t)
    (hf : MemLp F 2 volume) (hg : MemLp G 2 volume) (y : ℝ) :
    ‖F y‖^2 ≤ 2 * ‖hf.toLp F‖ * ‖hg.toLp G‖ := by
  have hc := real_inner_mul_inner_self_le (hf.norm.toLp _) (hg.norm.toLp _)
  rw [Current.pair_sq, Current.pair_sq, Current.pairing,
    ← ket_norm_integral hf.coeFn_toLp, ← ket_norm_integral hg.coeFn_toLp, ← sq,
    ← mul_pow] at hc
  have hb : (∫ x, ‖F x‖ * ‖G x‖) ≤ ‖hf.toLp F‖ * ‖hg.toLp G‖ :=
    (sq_le_sq.mp hc).trans' (le_abs_self _) |>.trans_eq (abs_of_nonneg (by positivity))
  let r := fun t => G t * F t + F t * G t
  have ir : Integrable r := (hg.integrable_mul hf).add (hf.integrable_mul hg)
  have ih := hf.integrable_mul hf
  have dr : ∀ x ∈ Iic y, HasDerivAt (fun t => F t * F t) (r x) x :=
    fun x _ => (hd x).fun_mul (hd x)
  have ht := tendsto_zero_of_hasDerivAt_of_integrableOn_Iic dr ir.integrableOn ih.integrableOn
  have he := integral_Iic_of_hasDerivAt_of_tendsto' dr ir.integrableOn ht
  rw [sub_zero] at he
  calc
    ‖F y‖^2 = ‖∫ x in Iic y, r x‖ := by rw [he, norm_mul, sq]
    _ ≤ ∫ x in Iic y, ‖r x‖ := norm_integral_le_integral_norm _
    _ ≤ ∫ x, ‖r x‖ := setIntegral_le_integral ir.norm (ae_of_all _ fun _ => norm_nonneg _)
    _ ≤ ∫ x, 2 * (‖F x‖ * ‖G x‖) := by
      apply integral_mono ir.norm ((hf.norm.integrable_mul hg.norm).const_mul 2)
      intro x
      change ‖r x‖ ≤ 2 * (‖F x‖ * ‖G x‖)
      exact (norm_add_le _ _).trans_eq (by rw [norm_mul, norm_mul, mul_comm ‖G x‖, two_mul])
    _ ≤ _ := by
      rw [integral_const_mul, mul_assoc]
      exact mul_le_mul_of_nonneg_left hb (by norm_num)

variable {w : Wave}

theorem Wave.InDomain.sobolev_position (h : w.InDomain) (y : ℝ) :
    ‖w.ψ y‖^2 ≤ 2 * ‖w.ket‖ * ‖h.pKet‖ := by
  have he : ‖h.2.2.toLp _‖ = ‖h.pKet‖ := by
    apply (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).mp
    rw [ket_norm_integral h.2.2.coeFn_toLp, Wave.InDomain.pKet, ket_norm_integral h.memP.coeFn_toLp]
    simp only [Pop, norm_mul, norm_neg, Complex.norm_I, one_mul]
  simpa only [Wave.ket, he] using sobolev_sq (fun t => (h.1 t).hasDerivAt) w.mem h.2.2 y

/-- Choose the splitting radius so that the two Cauchy–Schwarz bounds
on the inner and outer integrals have the same size. -/
private theorem balanced_split {a b : ℝ} (ha : 0 < a) (hb : 0 < b) :
    (a * √(2 * (b/a)) + b * √(2 / (b/a)))^2 = 8 * a * b := by
  have ea : a * √(2 * (b/a)) = √(2*a*b) := by
    apply (sq_eq_sq₀ (by positivity) (by positivity)).mp
    rw [mul_pow, sq_sqrt (by positivity), sq_sqrt (by positivity)]
    field_simp
  have eb : b * √(2 / (b/a)) = √(2*a*b) := by
    apply (sq_eq_sq₀ (by positivity) (by positivity)).mp
    rw [mul_pow, sq_sqrt (by positivity), sq_sqrt (by positivity)]
    field_simp
  rw [ea, eb, ← two_mul, mul_pow, sq_sqrt (by positivity)]
  ring

private theorem amplitude_bound (h : w.InDomain) :
    (∫ y, ‖w.ψ y‖)^2 ≤ 8 * ‖w.ket‖ * ‖h.xKet‖ := by
  by_cases hw : w.ket = 0
  · have hz := w.ae_ket.symm.trans (Lp.eq_zero_iff_ae_eq_zero.mp hw)
    have h₀ : (fun y => ‖w.ψ y‖) =ᵐ[volume] (0 : ℝ → ℝ) := by
      filter_upwards [hz] with y hy using by simp [hy]
    rw [integral_congr_ae h₀, hw]
    simp
  have hx : h.xKet ≠ 0 := by
    intro he
    have hc := (Fock.wave_forms h).ccr
    rw [he, inner_zero_left, Complex.zero_im, mul_zero] at hc
    exact hw (norm_eq_zero.mp (sq_eq_zero_iff.mp hc.symm))
  have ha := norm_pos_iff.mpr hw
  have hb := norm_pos_iff.mpr hx
  have he : (fun y => ‖w.ψ y‖^2 * y^2) = fun y => ‖Xop w.ψ y‖^2 := by
    funext y
    rw [Xop, norm_mul, Complex.norm_real, Real.norm_eq_abs, mul_pow, sq_abs, mul_comm]
  have hi := (memLp_two_iff_integrable_sq_norm w.mem.aestronglyMeasurable).mp w.mem
  have hi' := (memLp_two_iff_integrable_sq_norm h.2.1.aestronglyMeasurable).mp h.2.1
  have hs := (integral_sqrt_of_second_moment (div_pos hb ha)
    (ae_of_all _ fun y => sq_nonneg ‖w.ψ y‖) hi (he.symm ▸ hi')).2
  simp only [sqrt_sq (norm_nonneg _), he, ← ket_norm_integral w.ae_ket,
    ← ket_norm_integral h.2.1.coeFn_toLp] at hs
  exact (pow_le_pow_left₀ (integral_nonneg (fun _ => norm_nonneg _)) hs 2).trans_eq
    (balanced_split ha hb)

/-- With the physical momentum normalization, the two-region estimate
actually gives the smaller constant 4/π. -/
theorem Wave.InDomain.sobolev_momentum (h : w.InDomain) (p : ℝ) :
    ‖w.momentum p‖^2 ≤ 2 * ‖w.ket‖ * ‖h.xKet‖ := by
  have hb : ‖∫ x, w.modulated p x‖ ≤ ∫ x, ‖w.ψ x‖ := by
    refine (norm_integral_le_integral_norm _).trans_eq (integral_congr_ae ?_)
    exact ae_of_all _ fun x => by simp [Wave.modulated, Complex.norm_exp]
  rw [Wave.momentum, norm_div, div_pow, Complex.norm_real, Real.norm_eq_abs, sq_abs,
    sq_sqrt (by positivity), div_le_iff₀ (by positivity)]
  refine ((pow_le_pow_left₀ (norm_nonneg _) hb 2).trans (amplitude_bound h)).trans ?_
  have hπ := mul_le_mul_of_nonneg_right Real.two_le_pi
    (show 0 ≤ 4 * ‖w.ket‖ * ‖h.xKet‖ by positivity)
  linarith only [hπ]

open Fock (Factor X)

private theorem sobolev_closed {f : H} (hf : Fock.FiniteEnergy f)
    (U : H ≃ₗᵢ[ℂ] H) {A : H → H} (hA : Factor A)
    (hw : ∀ w : Wave, w.InDomain →
      ∀ᵐ t : ℝ, ‖U w.ket t‖^2 ≤ 2 * ‖w.ket‖ * ‖A w.ket‖) :
    ∀ᵐ t : ℝ, ‖U f t‖^2 ≤ 2 * ‖f‖ * ‖A f‖ := by
  have hp (n) : ∀ᵐ t : ℝ,
      ‖U (Fock.proj n f) t‖^2 ≤ 2 * ‖Fock.proj n f‖ * ‖A (Fock.proj n f)‖ := by
    simpa only [Fock.asWave_ket, Fock.projSchwartz_ket] using
      hw _ (Fock.asWave_domain (Fock.projSchwartz n f))
  have hs := Fock.proj_tendsto f
  have ht := ((hs.norm.const_mul 2).mul (hA.proj_tendsto hf).norm)
  have hu : Tendsto (fun n => U (Fock.proj n f)) atTop (𝓝 (U f)) :=
    (U.continuous.tendsto f).comp hs
  obtain ⟨r, hr, hlim⟩ := (tendstoInMeasure_of_tendsto_Lp hu).exists_seq_tendsto_ae
  filter_upwards [hlim, ae_all_iff.mpr hp] with t hl hb
  exact le_of_tendsto_of_tendsto' (hl.norm.pow 2) (ht.comp hr.tendsto_atTop)
    (fun n => hb (r n))

/-- The two Sobolev estimates on the full spectral form domain. -/
theorem sobolev_amplitudes {f : H} (hf : Fock.FiniteEnergy f) :
    (∀ᵐ t : ℝ, ‖positionRep f t‖^2 ≤ 2 * ‖f‖ * ‖Fock.P f‖) ∧
    (∀ᵐ t : ℝ, ‖momentumRep f t‖^2 ≤ 2 * ‖f‖ * ‖X f‖) := by
  refine ⟨sobolev_closed hf positionRep .momentum ?_,
    sobolev_closed hf momentumRep .position ?_⟩
  · intro w hw
    rw [(Fock.wave_eval hw).2]
    filter_upwards [w.ae_ket] with t ht
    change ‖w.ket t‖^2 ≤ _
    rw [ht]
    exact hw.sobolev_position t
  · intro w hw
    rw [(Fock.wave_eval hw).1]
    filter_upwards [momentumRep_ae hw] with t ht
    rw [ht]
    exact hw.sobolev_momentum t

variable {ρ : H →L[ℂ] H} {E : ℝ}

namespace IsExpansion
variable {ι : Type} [Countable ι] {u : ι → H}

private theorem sobolev_sum (h : IsExpansion ρ u) (he : HasEnergy ρ E)
    (U : H ≃ₗᵢ[ℂ] H) {A : H → H} (hA : Factor A)
    (hi : ∀ i, ∀ᵐ t : ℝ, ‖U (u i) t‖^2 ≤ 2 * ‖u i‖ * ‖A (u i)‖) :
    ∀ᵐ t : ℝ, measured U u t ≤ 2 * √(moment ρ A A).re := by
  filter_upwards [ae_all_iff.mpr hi] with t ht
  apply Real.tsum_le_of_sum_le (fun _ => sq_nonneg _)
  intro s
  have hm := sum_le_hasSum s (fun _ _ => sq_nonneg _) h.mass
  have hb := sum_le_hasSum s (fun _ _ => sq_nonneg _) (h.square_moment he hA)
  calc
    _ ≤ ∑ i ∈ s, 2 * (‖u i‖ * ‖A (u i)‖) :=
      Finset.sum_le_sum fun i _ => (ht i).trans_eq (mul_assoc _ _ _)
    _ ≤ 2 * (√(∑ i ∈ s, ‖u i‖^2) * √(∑ i ∈ s, ‖A (u i)‖^2)) := by
      rw [← Finset.mul_sum]
      exact mul_le_mul_of_nonneg_left
        (Real.sum_mul_le_sqrt_mul_sqrt s _ _) (by norm_num)
    _ ≤ _ := by
      have hh := mul_le_mul (sqrt_le_sqrt hm) (sqrt_le_sqrt hb) (sqrt_nonneg _)
        (sqrt_nonneg _)
      rw [sqrt_one, one_mul] at hh
      exact mul_le_mul_of_nonneg_left hh (by norm_num)

/-- A countable ensemble of subnormalized amplitudes with its full
uncentered moments. The vectors need not be orthogonal. -/
theorem sobolev (h : IsExpansion ρ u) (he : HasEnergy ρ E) :
    (∀ᵐ x : ℝ, measured positionRep u x ≤ 2 * √(moment ρ Fock.P Fock.P).re) ∧
    (∀ᵐ p : ℝ, measured momentumRep u p ≤ 2 * √(moment ρ X X).re) := by
  have hb (i) := sobolev_amplitudes ((h.hasEnergy_iff.mp he).1 i)
  exact ⟨h.sobolev_sum he _ .momentum (fun i => (hb i).1),
    h.sobolev_sum he _ .position (fun i => (hb i).2)⟩

end IsExpansion

namespace IsDensity

/-- All finite-energy density operators satisfy the two a.e. bounds. -/
theorem sobolev (h : IsDensity ρ) (he : HasEnergy ρ E) :
    (∀ᵐ x : ℝ, born ρ positionRep x ≤ 2 * √(moment ρ Fock.P Fock.P).re) ∧
    (∀ᵐ p : ℝ, born ρ momentumRep p ≤ 2 * √(moment ρ X X).re) :=
  h.columns_expansion.sobolev he

private theorem linfty_bound (h : IsDensity ρ) {U : H ≃ₗᵢ[ℂ] H} {M : ℝ}
    (hb : ∀ᵐ x : ℝ, born ρ U x ≤ M) :
    eLpNorm (born ρ U) ⊤ volume ≤ ENNReal.ofReal M := by
  rw [eLpNorm_exponent_top (h.born_integrable _).aestronglyMeasurable]
  apply eLpNormEssSup_le_of_ae_bound
  filter_upwards [hb] with x hx
  rwa [Real.norm_of_nonneg (born_nonneg _ _ _)]

/-- The exact L∞ estimates of Section 4 in operator notation. -/
theorem sobolev_Linfty (h : IsDensity ρ) (he : HasEnergy ρ E) :
    eLpNorm (born ρ positionRep) ⊤ volume ≤ ENNReal.ofReal (2 * √(moment ρ Fock.P Fock.P).re) ∧
    eLpNorm (born ρ momentumRep) ⊤ volume ≤ ENNReal.ofReal (2 * √(moment ρ X X).re) :=
  ⟨h.linfty_bound (h.sobolev he).1, h.linfty_bound (h.sobolev he).2⟩

/-- Equivalently, each bound uses the second moment measured in the
conjugate representation. -/
theorem sobolev_raw (h : IsDensity ρ) (he : HasEnergy ρ E) :
    eLpNorm (born ρ positionRep) ⊤ volume ≤
      ENNReal.ofReal (2 * √(raw (born ρ momentumRep) 2)) ∧
    eLpNorm (born ρ momentumRep) ⊤ volume ≤
      ENNReal.ofReal (2 * √(raw (born ρ positionRep) 2)) := by
  rw [(h.momentum_moments he).2.2, (h.position_moments he).2.2]
  exact h.sobolev_Linfty he

end IsDensity










end JointEntropy.Quantum
