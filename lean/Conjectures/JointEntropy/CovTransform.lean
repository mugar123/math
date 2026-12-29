import Conjectures.JointEntropy.CovMatrix
import Conjectures.JointEntropy.QuantumRank
import Conjectures.JointEntropy.QuantumCovariance

/-! The triangular symplectic transformations needed for Section 2.
The wavefunctions are changed by an explicit dilation and quadratic phase.
No metaplectic representation theorem is required. -/

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace ENNReal
noncomputable section
namespace JointEntropy.Cov
open Quantum

/-- Coordinates before a dilation and shear. -/
def body (a b : ℝ) (z : ℝ × ℝ) : ℝ × ℝ := (a*z.1, a⁻¹*z.2 - b*z.1)

theorem body_sub (a b : ℝ) (z v : ℝ × ℝ) :
    body a b (z-v) = body a b z - body a b v := by
  ext <;> simp only [body, Prod.fst_sub, Prod.snd_sub] <;> ring

private lemma dilation {a : ℝ} (ha : 0 < a) :
    MeasurePreserving (Prod.map (fun x : ℝ => a*x) (fun p : ℝ => a⁻¹*p)) volume volume := by
  rw [Measure.volume_eq_prod]
  refine ⟨by fun_prop, ?_⟩
  rw [← Measure.map_prod_map _ _ (by fun_prop) (by fun_prop)]
  have he {r : ℝ} (hr : 0 < r) :
      Measure.map (fun x : ℝ => r*x) volume = ENNReal.ofReal r⁻¹ • (volume : Measure ℝ) := by
    simpa [smul_eq_mul, abs_of_pos (inv_pos.mpr hr)] using
      Measure.map_addHaar_smul (volume : Measure ℝ) hr.ne'
  rw [he ha, he (inv_pos.mpr ha), inv_inv, Measure.prod_smul_left, Measure.prod_smul_right,
    smul_smul, ← ENNReal.ofReal_mul (inv_pos.mpr ha).le, inv_mul_cancel₀ ha.ne',
    ENNReal.ofReal_one, one_smul]

private lemma shear (b : ℝ) :
    MeasurePreserving (fun z : ℝ × ℝ => (z.1, z.2 - b*z.1)) volume volume := by
  rw [Measure.volume_eq_prod]
  refine ⟨by fun_prop, ?_⟩
  ext1 s hs
  have hm : Measurable (fun z : ℝ × ℝ => (z.1, z.2 - b*z.1)) := by fun_prop
  rw [Measure.map_apply hm hs, Measure.prod_apply (hm hs), Measure.prod_apply hs]
  apply lintegral_congr
  intro x
  exact (measurePreserving_sub_right volume (b*x)).measure_preimage
    (measurable_prodMk_left hs).nullMeasurableSet

theorem body_preserving {a : ℝ} (ha : 0 < a) (b : ℝ) :
    MeasurePreserving (body a b) volume volume := by
  have he : body a b = (fun z : ℝ × ℝ => (z.1, z.2 - b/a*z.1)) ∘
      Prod.map (fun x : ℝ => a*x) (fun p : ℝ => a⁻¹*p) := by
    funext z
    simp only [body, Function.comp_apply, Prod.map_fst, Prod.map_snd]
    field_simp
  rw [he]
  exact (shear _).comp (dilation ha)

private def bodyEquiv {a : ℝ} (ha : 0 < a) (b : ℝ) : (ℝ × ℝ) ≃ᵐ (ℝ × ℝ) where
  toFun := body a b
  invFun z := (a⁻¹*z.1, b*z.1 + a*z.2)
  left_inv z := by ext <;> simp only [body] <;> field_simp; ring
  right_inv z := by ext <;> simp only [body] <;> field_simp; ring
  measurable_toFun := by change Measurable (body a b); unfold body; fun_prop
  measurable_invFun := by change Measurable (fun z : ℝ × ℝ => (a⁻¹*z.1, b*z.1 + a*z.2)); fun_prop

theorem body_moment {f : ℝ × ℝ → ℝ} {a r : ℝ} (ha : 0 < a) (b : ℝ)
    (h : HasMoment f r) : HasMoment (fun z => f (body a b z)) r := by
  have hp : MeasurePreserving (bodyEquiv ha b) volume volume := body_preserving ha b
  exact ⟨(hp.integrable_comp h.1.aestronglyMeasurable).mpr h.1, (hp.integral_comp' f).trans h.2⟩

theorem body_entropy {f : ℝ × ℝ → ℝ} {a : ℝ} (ha : 0 < a) (b : ℝ)
    (h : EntropyIntegrable f) :
    EntropyIntegrable (fun z => f (body a b z)) ∧ entropy (fun z => f (body a b z)) = entropy f :=
  body_moment ha b (f := fun z => -(f z * log (f z))) ⟨h, rfl⟩

/-- A position dilation followed by a chirp. -/
def phase (a b x : ℝ) : ℂ := Complex.exp (I * a * b * (x:ℂ)^2 / 2)

@[simp] lemma phase_norm (a b x : ℝ) : ‖phase a b x‖ = 1 := by
  rw [phase, show I * a * b * (x:ℂ)^2 / 2 = I * (↑(a*b*x^2/2 : ℝ) : ℂ) by push_cast; ring]
  rw [Complex.norm_exp, Complex.I_mul_re, Complex.ofReal_im, neg_zero, exp_zero]

def liftWave {a : ℝ} (ha : 0 < a) (b : ℝ) (f : Wave) : Wave where
  ψ x := ↑(√a) * phase a b x * f.ψ (a*x)
  continuous := by unfold phase; fun_prop
  mem := by
    apply (memLp_two_iff_integrable_sq_norm (by unfold phase; fun_prop)).mpr
    simp only [norm_mul, phase_norm, mul_one, mul_pow]
    exact (((memLp_two_iff_integrable_sq_norm f.mem.aestronglyMeasurable).mp
      f.mem).comp_mul_left' ha.ne').const_mul _

def lift {n : ℕ} {a : ℝ} (ha : 0 < a) (b : ℝ) (u : Ensemble n) : Ensemble n :=
  fun i => liftWave ha b (u i)

variable {n : ℕ} {a : ℝ} (ha : 0 < a) (b : ℝ) (u : Ensemble n)

theorem lift_L1 (hi : ∀ i, Integrable (u i).ψ) (i : Fin n) :
    Integrable (lift ha b u i).ψ := by
  apply ((hi i).comp_mul_left' ha.ne').bdd_mul (c := ‖(↑(√a):ℂ)‖)
  · unfold phase; fun_prop
  · exact ae_of_all _ fun x => by simp

theorem lift_diff (hd : ∀ i, Differentiable ℝ (u i).ψ) (i : Fin n) :
    Differentiable ℝ (lift ha b u i).ψ := by
  have h := hd i
  simp only [lift, liftWave, phase]
  fun_prop

theorem lift_kernel (s r : ℝ) :
    (lift ha b u).kernel s r =
      ↑a * (phase a b s * conj (phase a b r)) * u.kernel (a*s) (a*r) := by
  unfold Ensemble.kernel
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  simp only [lift, liftWave, map_mul, Complex.conj_ofReal]
  linear_combination phase a b s * conj (phase a b r) * (u i).ψ (a*s) *
    conj ((u i).ψ (a*r)) * c_sqrt_sq ha.le

include ha in
private lemma rescale (f : ℝ → ℂ) : (∫ x, ↑a * f (a*x)) = ∫ x, f x := by
  rw [integral_const_mul, Measure.integral_comp_mul_left, abs_of_pos (inv_pos.mpr ha),
    Complex.real_smul, Complex.ofReal_inv, ← mul_assoc,
    mul_inv_cancel₀ (Complex.ofReal_ne_zero.mpr ha.ne'), one_mul]

theorem lift_trace : (lift ha b u).tr = u.tr := by
  rw [Ensemble.trace_integral, Ensemble.trace_integral]
  simp_rw [lift_kernel, Complex.mul_conj, ← Complex.sq_norm, phase_norm, one_pow,
    Complex.ofReal_one, mul_one]
  exact rescale ha (fun x => u.kernel x x)

theorem lift_wigner (x p : ℝ) :
    (lift ha b u).wigner x p = u.wigner (a*x) (a⁻¹*p-b*x) := by
  unfold Ensemble.wigner
  refine congrArg (fun z : ℂ => z / π) ?_
  rw [← rescale ha (fun y : ℝ => Complex.exp (I * (-2 * (↑(a⁻¹*p-b*x):ℂ)) * y) *
    u.kernel (a*x+y) (a*x-y))]
  refine integral_congr_ae (ae_of_all _ fun y => ?_)
  dsimp only
  rw [lift_kernel, mul_add a, mul_sub a]
  have he : Complex.exp (I * (-2 * p) * y) *
      (phase a b (x+y) * conj (phase a b (x-y))) =
      Complex.exp (I * (-2 * (↑(a⁻¹*p-b*x):ℂ)) * ↑(a*y)) := by
    simp only [phase, ← Complex.exp_conj, map_div₀, map_ofNat, map_mul, map_pow,
      Complex.conj_I, Complex.conj_ofReal, ← Complex.exp_add]
    apply congrArg Complex.exp
    push_cast
    have hc := Complex.ofReal_ne_zero.mpr ha.ne'
    field_simp
    ring
  rw [← he]
  ring

private lemma ket_sum_zero (g : Fin n → ℂ)
    (h : ∀ x, ∑ i, g i * (u i).ψ x = 0) : ∑ i, g i • (u i).ket = 0 := by
  have h₀ : ∀ᵐ y : ℝ, ∀ i, (g i • (u i).ket : H) y = g i * (u i).ψ y := by
    apply Filter.eventually_all.mpr
    intro i
    filter_upwards [Lp.coeFn_smul (g i) (u i).ket, (u i).ae_ket] with y h₁ h₂
    simp only [h₁, Pi.smul_apply, h₂, smul_eq_mul]
  apply Lp.ext
  filter_upwards [h₀, Lp.coeFn_finsetSum Finset.univ (fun i => g i • (u i).ket),
    Lp.coeFn_zero ℂ 2 (volume : Measure ℝ)] with x hx hsum hz
  simp only [hsum, hz, Finset.sum_apply, hx, h, Pi.zero_apply]

theorem lift_independent (hu : LinearIndependent ℂ (fun i => (u i).ket)) :
    LinearIndependent ℂ (fun i => (lift ha b u i).ket) := by
  apply Fintype.linearIndependent_iff.mpr
  intro g hg
  apply Fintype.linearIndependent_iff.mp hu g
  apply ket_sum_zero
  intro x
  have hx := Ensemble.pointwise_zero _ g hg (x/a)
  simp only [lift, liftWave, mul_div_cancel₀ _ ha.ne'] at hx
  have hn : (↑(√a):ℂ) * phase a b (x/a) ≠ 0 :=
    mul_ne_zero (Complex.ofReal_ne_zero.mpr (Real.sqrt_pos_of_pos ha).ne') (Complex.exp_ne_zero _)
  apply (mul_eq_zero.mp _).resolve_left hn
  rw [Finset.mul_sum]
  simpa only [mul_left_comm ((↑(√a):ℂ) * phase a b (x/a))] using hx

end JointEntropy.Cov
