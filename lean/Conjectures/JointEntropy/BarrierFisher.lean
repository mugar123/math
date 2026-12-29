import Conjectures.JointEntropy.Barrier
import Conjectures.JointEntropy.BarrierFourier

/-! Section 3. Apply the ordinary entropic uncertainty inequality to
the positive real amplitude of a marginal. Its momentum may have zeros.
We compute its raw second moment, which is sufficient for the Gaussian
entropy bound without any assumption on its first moment. -/

open Real MeasureTheory
open scoped InnerProductSpace
noncomputable section
namespace JointEntropy.Barrier

open Quantum Current

/-- Gaussian upper bound for a nonnegative density. A bound on the raw
second moment suffices. The strictly positive version in `Entropy` cannot
be applied directly to the squared modulus of a Fourier transform. -/
theorem gaussian_ceiling {s : ℝ} (hs : 0 < s) {g : ℝ → ℝ}
    (hg : ∀ᵐ x, 0 ≤ g x) (ig : Integrable g) (mg : (∫ x, g x) = 1)
    (ig2 : Integrable (fun x => g x*x^2)) (mg2 : (∫ x, g x*x^2) ≤ s/2)
    (he : EntropyIntegrable g) : entropy g ≤ (vacEntropy + log s)/2 := by
  let r := fun x : ℝ => exp (-s⁻¹*x^2)/√(π/s⁻¹)
  have hn : 0 < π/s⁻¹ := by positivity
  have hr (x : ℝ) : 0 < r x := div_pos (exp_pos _) (sqrt_pos_of_pos hn)
  have ir : Integrable r := (integrable_exp_neg_mul_sq (inv_pos.mpr hs)).div_const _
  have mr : (∫ x, r x) = 1 := by
    unfold r
    rw [integral_div, integral_gaussian, div_self (sqrt_pos_of_pos hn).ne']
  let b := (log π + log s)/2
  have ia : Integrable (fun x => g x*x^2*s⁻¹ + g x*b) :=
    (ig2.mul_const s⁻¹).add (ig.mul_const b)
  have hi : Integrable (fun x => g x*x^2*s⁻¹ + g x*b + (r x-g x)) := ia.add (ir.sub' ig)
  refine (integral_mono_ae he hi ?_).trans ?_
  · filter_upwards [hg] with x hx
    rcases hx.eq_or_lt with hx|hx
    · simpa [← hx] using (hr x).le
    have hp := gibbs_pointwise hx (hr x)
    have hl : log (r x) = -s⁻¹*x^2 - b := by
      unfold r b
      rw [Real.log_div (exp_pos _).ne' (sqrt_pos_of_pos hn).ne',
        Real.log_exp, Real.log_sqrt hn.le, Real.log_div pi_pos.ne' (inv_pos.mpr hs).ne',
        Real.log_inv, sub_neg_eq_add]
    rw [hl] at hp
    linarith only [hp]
  · rw [integral_add ia (ir.sub' ig),
      integral_add (ig2.mul_const _) (ig.mul_const _), integral_mul_const,
      integral_mul_const, integral_sub ir ig, mg, mr]
    have hm := mul_le_mul_of_nonneg_right mg2 (inv_pos.mpr hs).le
    rw [show s/2*s⁻¹ = 1/2 by field_simp] at hm
    unfold b vacEntropy
    linarith only [hm]

/-- BBM is needed here only on normalized, strictly positive real waves.
The independent BBM input at the start of the covariance path is separate. -/
def PositiveBBM : Prop :=
  ∀ f : Wave, f.InDomain → (∀ x, f.ψ x = ↑‖f.ψ x‖ ∧ 0 < ‖f.ψ x‖) →
    (∫ x, ‖f.ψ x‖^2) = 1 →
    vacEntropy ≤ entropy (fun x => ‖f.ψ x‖^2) + entropy (fun p => ‖f.momentum p‖^2)

variable {A u J : ℝ} {h : ℝ → ℝ}

lemma fisher_of_bbm {k : ℝ} (hA : 0 ≤ A) (hJ : 0 < J)
    (hbbm : vacEntropy ≤ h u + k) (hk : k ≤ (vacEntropy + log (J/2))/2) :
    exp (2*D A h u) ≤ V A u * J := by
  have hv := V_pos hA u
  rw [← Real.le_log_iff_exp_le (by positivity), D, gaussian_log hv,
    Real.log_mul (by norm_num) hv.ne', Real.log_mul hv.ne' hJ.ne']
  rw [Real.log_div hJ.ne' (by norm_num)] at hk
  linarith only [hbbm,hk]

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
variable {F G : ℝ → E}

lemma amplitude_deriv {x : ℝ} {g : E} (hd : HasDerivAt F g x) (hf : 0 < ‖F x‖) :
    HasDerivAt (fun y => ‖F y‖) (score (F x) g / 2) x := by
  have hh := (density_deriv hd).sqrt (by positivity)
  simp only [Real.sqrt_sq (norm_nonneg _)] at hh
  refine hh.congr_deriv ?_
  rw [score]
  ring

private lemma square_mem {a : ℝ → ℝ} (hc : Continuous a) (hm : 0 < ∫ x, (a x)^2) :
    MemLp a 2 volume :=
  (memLp_two_iff_integrable_sq hc.aestronglyMeasurable).mpr (Integrable.of_integral_ne_zero hm.ne')

/-- The auxiliary amplitude is a normalized real wave in the operator
domain. Its momentum second moment is exactly a quarter of the Fisher
information, including the constant from the Fourier convention. -/
theorem amplitude_momentum (hd : ∀ x, HasDerivAt F (G x) x) (hg : Continuous G)
    (hf : ∀ x, 0 < ‖F x‖) (hm : (∫ x, ‖F x‖^2) = 1)
    (hy : 0 < ∫ x, (x*‖F x‖)^2) (hJ : 0 < ∫ x, score (F x) (G x) ^ 2) :
    ∃ f : Wave, f.InDomain ∧ (∀ x, f.ψ x = ↑‖F x‖) ∧
      (∫ p, ‖f.momentum p‖^2*p^2) = (∫ x, score (F x) (G x) ^ 2)/4 := by
  have hc : Continuous F := continuous_iff_continuousAt.mpr fun x => (hd x).continuousAt
  have ha := square_mem hc.norm (by rw [hm]; norm_num)
  have hs : Continuous fun x => score (F x) (G x) :=
    ((continuous_const (y:=(2:ℝ))).mul (Complex.continuous_re.comp (hc.inner (𝕜 := ℂ) hg))).div hc.norm
      (fun x => (hf x).ne')
  have hsc := square_mem hs hJ
  let f : Wave := ⟨fun x => ↑‖F x‖, by fun_prop, ha.ofReal⟩
  have df (x : ℝ) : HasDerivAt f.ψ (↑(score (F x) (G x) / 2) : ℂ) x :=
    (amplitude_deriv (hd x) (hf x)).ofReal_comp
  have hdom : f.InDomain := by
    refine ⟨fun x => (df x).differentiableAt, ?_, ?_⟩
    · have hxy := square_mem (continuous_id.mul hc.norm) hy
      refine (hxy.ofReal (K:=ℂ)).ae_eq (ae_of_all _ fun x => ?_)
      simp [Xop, f]
    · refine ((hsc.mul_const (2⁻¹:ℝ)).ofReal (K:=ℂ)).ae_eq (ae_of_all _ fun x => ?_)
      rw [(df x).deriv, div_eq_mul_inv]
      rfl
  refine ⟨f,hdom,fun _ => rfl, (momentum_second hdom).2.trans ?_⟩
  rw [Wave.InDomain.pKet, Cov.ket_norm_integral hdom.memP.coeFn_toLp, ← integral_div]
  refine integral_congr_ae (ae_of_all _ fun x => ?_)
  dsimp only
  rw [Pop, (df x).deriv, norm_mul, norm_neg, Complex.norm_I, one_mul,
    Complex.norm_real, Real.norm_eq_abs, sq_abs, div_pow]
  norm_num




/-- Fisher estimate for the measured law, conditional only on BBM for
the positive real auxiliary waves and the displayed regularity and moments. -/
theorem fisher (hA : 0 ≤ A) (bbm : PositiveBBM)
    (hd : ∀ x, HasDerivAt F (G x) x) (hg : Continuous G)
    (hf : ∀ x, 0 < ‖F x‖) (hm : (∫ x, ‖F x‖^2) = 1)
    (hy : 0 < ∫ x, (x*‖F x‖)^2) (hJ : 0 < ∫ x, score (F x) (G x) ^ 2)
    (he : h u = entropy (fun x => ‖F x‖^2)) :
    exp (2*D A h u) ≤ V A u * (∫ x, score (F x) (G x) ^ 2) := by
  obtain ⟨f,hd',hf',hp⟩ := amplitude_momentum hd hg hf hm hy hJ
  have hn (x : ℝ) : ‖f.ψ x‖ = ‖F x‖ := by
    rw [hf', Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (norm_nonneg _)]
  have hm' : (∫ x, ‖f.ψ x‖^2) = 1 := by simpa only [hn] using hm
  have hb := bbm f hd' (fun x => by rw [hn]; exact ⟨hf' x,hf x⟩) hm'
  simp only [hn, ← he] at hb
  apply fisher_of_bbm hA hJ hb
  apply gaussian_ceiling (by positivity) (ae_of_all _ fun x => sq_nonneg _)
    (momentum_mass hd').1 ((momentum_mass hd').2.trans hm') (momentum_second hd').1
    _ (momentum_entropy_integrable hd')
  linarith only [hp]

/-- A regular measurement at one value of the path parameter. The sign
is +1 for position and -1 for momentum. -/
structure Measurement (A u σ : ℝ) (F G : ℝ → E) : Prop where
  derivative : ∀ x, HasDerivAt F (G x) x
  regular : Continuous G
  positive : ∀ x, 0 < ‖F x‖
  mass : (∫ x, ‖F x‖^2) = 1
  variance : (∫ x, (x*‖F x‖)^2) = V A u
  covariance : (∫ x, x*(σ*(⟪F x,G x⟫_ℂ).im)) = u
  kinetic : Integrable (fun x => ‖G x‖^2)
  bound : (∫ x, ‖G x‖^2) ≤ V A u

/-- The integral against the current that occurs in the entropy derivative. -/
def currentScore (σ : ℝ) (F G : ℝ → E) : ℝ :=
  ∫ x, velocity σ (F x) (G x) * score (F x) (G x)

/-- Both local comparison inequalities follow from the wave data.
The only remaining local entropy inputs are the derivative identity and
BBM applied to the real amplitude. -/
theorem Measurement.marginalAt {σ : ℝ} (q : Measurement A u σ F G)
    (hA : 0 ≤ A) (hσ : σ^2 = 1) (bbm : PositiveBBM)
    (he : h u = entropy (fun x => ‖F x‖^2))
    (dh : HasDerivAt h (-currentScore σ F G/(2*V A u)) u) :
    MarginalAt A u h := by
  have hv := V_pos hA u
  have hc : Continuous F := continuous_iff_continuousAt.mpr fun x => (q.derivative x).continuousAt
  have hy := q.variance.symm ▸ hv
  have ha := square_mem hc.norm (q.mass.symm ▸ zero_lt_one)
  have hxy := square_mem (continuous_id.mul hc.norm) hy
  obtain ⟨_,hz,_,hp⟩ := wave_semicircle hσ q.derivative q.regular q.positive ha hxy
    q.mass hv q.variance q.covariance q.kinetic q.bound (determinant hA u) rfl rfl
  have hJ : 0 < ∫ x, score (F x) (G x) ^ 2 := by
    apply pos_of_mul_pos_right _ hv.le
    linarith only [hz]
  exact ⟨_,_,dh,fisher hA bbm q.derivative q.regular q.positive q.mass hy hJ he,hp⟩





end JointEntropy.Barrier
