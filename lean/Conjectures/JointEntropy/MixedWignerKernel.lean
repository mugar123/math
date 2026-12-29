import Conjectures.JointEntropy.MixedWigner
import Conjectures.JointEntropy.MixedMeasurement

/-!
# Wigner kernels of arbitrary countable expansions

For fixed x the kernel series on (x+y,x−y) converges absolutely almost
everywhere in y. Its Fourier integral is absolutely convergent for all
x and p and equals the operator's displaced-parity expectation.
-/

open MeasureTheory InnerProductSpace Filter Topology Real
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.Quantum

variable {ι : Type} {ρ : H →L[ℂ] H} {u : ι → H}

namespace Mixed

theorem parity_ae (x p : ℝ) (f : H) :
    ⇑(parity (x,p) f) =ᵐ[volume] fun t : ℝ =>
      Complex.exp (I * (2*p) * ↑(t-x)) * f (2*x-t) := by
  obtain ⟨g, rfl⟩ := (displacement x p).surjective f
  rw [parity_def]
  simp only [LinearIsometryEquiv.symm_apply_apply]
  filter_upwards [displacement_apply x p (reflection g),
    (measurePreserving_sub_right volume x).quasiMeasurePreserving.ae_eq_comp (reflection_ae g),
    (Measure.measurePreserving_sub_left volume (2*x)).quasiMeasurePreserving.ae_eq_comp
      (displacement_apply x p g)] with t ht hr hd
  dsimp only [Function.comp_apply] at hr hd
  rw [ht, hr, hd, ← mul_assoc, ← Complex.exp_add, show 2*x-t-x = -(t-x) by ring]
  push_cast
  ring_nf

theorem parity_integral (x p : ℝ) (f : H) :
    ⟪parity (x,p) f, f⟫_ℂ = ∫ t : ℝ, f t *
      conj (Complex.exp (I * (2*p) * ↑(t-x)) * f (2*x-t)) := by
  rw [L2.inner_def]
  apply integral_congr_ae
  filter_upwards [parity_ae x p f] with t ht
  rw [ht, RCLike.inner_apply]

/-- The integrand in the Wigner convention of the paper. -/
def kernelTerm (f : H) (x p y : ℝ) : ℂ :=
  Complex.exp (I * (-2 * p) * y) * (f (x+y) * conj (f (x-y)))

theorem kernelTerm_integrable (f : H) (x p : ℝ) : Integrable (kernelTerm f x p) := by
  have hl := (Lp.memLp f).comp_measurePreserving (measurePreserving_add_left volume x)
  have hr := (Lp.memLp f).comp_measurePreserving (Measure.measurePreserving_sub_left volume x)
  exact Integrable.bdd_mul (c := 1) (hl.integrable_mul hr.star)
    (by fun_prop) (ae_of_all _ fun _ => by simp [Complex.norm_exp])

theorem kernelTerm_bound (f : H) (x p y : ℝ) :
    ‖kernelTerm f x p y‖ ≤ (‖f (x+y)‖ ^ 2 + ‖f (x-y)‖ ^ 2) / 2 := by
  simp only [kernelTerm, norm_mul, Complex.norm_conj]
  rw [show ‖Complex.exp (I * (-2 * p) * y)‖ = 1 by simp [Complex.norm_exp], one_mul]
  nlinarith only [sq_nonneg (‖f (x+y)‖ - ‖f (x-y)‖)]

theorem kernelTerm_integral_le (f : H) (x p : ℝ) :
    (∫ y, ‖kernelTerm f x p y‖) ≤ ‖f‖ ^ 2 := by
  have hi := square_integrable f
  refine (integral_mono (kernelTerm_integrable f x p).norm
    (((hi.comp_add_left x).add (hi.comp_sub_left x)).div_const 2) (kernelTerm_bound f x p)).trans_eq ?_
  simp only [Pi.add_apply]
  rw [integral_div, integral_add (hi.comp_add_left x) (hi.comp_sub_left x),
    integral_add_left_eq_self (fun y => ‖f y‖ ^ 2) x,
    integral_sub_left_eq_self (fun y => ‖f y‖ ^ 2) volume x, square_integral]
  ring

theorem parity_kernel (f : H) (x p : ℝ) :
    ⟪parity (x,p) f, f⟫_ℂ = ∫ y, kernelTerm f x p y := by
  rw [parity_integral, ← integral_add_left_eq_self _ x]
  apply integral_congr_ae
  refine ae_of_all _ fun y => ?_
  simp only [kernelTerm, add_sub_cancel_left, show 2*x-(x+y) = x-y by ring,
    map_mul, ← Complex.exp_conj, Complex.conj_I, Complex.conj_ofReal, map_ofNat]
  ring_nf

/-- A representative of the kernel of a countable ensemble. -/
def kernel (u : ι → H) (s t : ℝ) := ∑' i, u i s * conj (u i t)

theorem kernelTerm_tsum (u : ι → H) (x p y : ℝ) :
    (∑' i, kernelTerm (u i) x p y) =
      Complex.exp (I * (-2 * p) * y) * kernel u (x+y) (x-y) := by
  simp only [kernelTerm, kernel, tsum_mul_left]

end Mixed

open Mixed
namespace IsExpansion

variable [Countable ι]

theorem kernel_summable (h : IsExpansion ρ u) (x : ℝ) :
    ∀ᵐ y : ℝ, Summable (fun i => ‖u i (x+y) * conj (u i (x-y))‖) := by
  have hs := law_hasSum_ae h.mass.summable
  filter_upwards [(measurePreserving_add_left volume x).quasiMeasurePreserving.ae hs,
    (Measure.measurePreserving_sub_left volume x).quasiMeasurePreserving.ae hs] with y hl hr
  apply (hl.add hr).summable.of_nonneg_of_le (fun i => norm_nonneg _)
  intro i
  rw [norm_mul, Complex.norm_conj]
  nlinarith only [sq_nonneg (‖u i (x+y)‖ - ‖u i (x-y)‖), sq_nonneg ‖u i (x+y)‖,
    sq_nonneg ‖u i (x-y)‖]

omit [Countable ι] in
theorem kernelTerm_summable (h : IsExpansion ρ u) (x p : ℝ) :
    Summable (fun i => ∫ y, ‖kernelTerm (u i) x p y‖) :=
  h.mass.summable.of_nonneg_of_le (fun _ => integral_nonneg (fun _ => norm_nonneg _))
    fun i => kernelTerm_integral_le (u i) x p

theorem wigner_integrable (h : IsExpansion ρ u) (x p : ℝ) :
    Integrable (fun y : ℝ => Complex.exp (I * (-2 * p) * y) * kernel u (x+y) (x-y)) := by
  have hm : AEStronglyMeasurable (fun y => ∑' i, kernelTerm (u i) x p y) volume :=
    AEStronglyMeasurable.tsum (f := fun i => kernelTerm (u i) x p)
      (fun i => (kernelTerm_integrable (u i) x p).aestronglyMeasurable)
  simp_rw [kernelTerm_tsum] at hm
  have hi := law_integrable h.mass.summable
  refine (((hi.comp_add_left x).add (hi.comp_sub_left x)).div_const 2).mono' hm ?_
  have hs := law_hasSum_ae h.mass.summable
  filter_upwards [(measurePreserving_add_left volume x).quasiMeasurePreserving.ae hs,
    (Measure.measurePreserving_sub_left volume x).quasiMeasurePreserving.ae hs,
    h.kernel_summable x] with y hl hr hn
  simp only [norm_mul, show ‖Complex.exp (I * (-2 * p) * y)‖ = 1 by simp [Complex.norm_exp],
    one_mul, kernel, Pi.add_apply, law, hl.tsum_eq, hr.tsum_eq]
  refine (norm_tsum_le_tsum_norm hn).trans ?_
  have hu := (hl.add hr).div_const 2
  refine (hn.tsum_le_tsum (fun i => ?_) hu.summable).trans_eq hu.tsum_eq
  rw [norm_mul, Complex.norm_conj]
  nlinarith only [sq_nonneg (‖u i (x+y)‖ - ‖u i (x-y)‖)]

theorem wigner_kernel (h : IsExpansion ρ u) (x p : ℝ) :
    (wigner ρ (x,p) : ℂ) =
      (∫ y : ℝ, Complex.exp (I * (-2 * p) * y) * kernel u (x+y) (x-y)) / π := by
  have ht := (hasSum_integral_of_summable_integral_norm
    (F := fun i => kernelTerm (u i) x p) (fun i => kernelTerm_integrable (u i) x p)
    (h.kernelTerm_summable x p)).div_const (π : ℂ)
  simp_rw [kernelTerm_tsum, ← parity_kernel] at ht
  exact (h.wigner_complex (x,p)).unique ht

end IsExpansion


namespace Ensemble
variable {n : ℕ} (w : Ensemble n)

/-- The operator formula agrees pointwise with the complex oscillatory
integral used in the finite-ensemble construction. -/
theorem wigner_operator (hd : IsDensity w.op) (x p : ℝ) :
    w.wigner x p = (Mixed.wigner w.op (x,p) : ℂ) := by
  rw [(w.isExpansion hd).wigner_kernel, Ensemble.wigner]
  refine congrArg (fun z : ℂ => z / π) (integral_congr_ae ?_)
  have hs := ae_all_iff.mpr (fun i => (w i).ae_ket)
  filter_upwards [(measurePreserving_add_left volume x).quasiMeasurePreserving.ae hs,
    (Measure.measurePreserving_sub_left volume x).quasiMeasurePreserving.ae hs] with y hl hr
  simp only [Mixed.kernel, tsum_fintype, Ensemble.kernel, hl, hr]

theorem wigner_eq_real (hd : IsDensity w.op) {W : ℝ × ℝ → ℝ}
    (hw : ∀ x p, w.wigner x p = (W (x,p) : ℂ)) : Mixed.wigner w.op = W := by
  funext z
  exact Complex.ofReal_injective ((w.wigner_operator hd z.1 z.2).symm.trans (hw z.1 z.2))

end Ensemble

theorem Mixed.wigner_ground : wigner ground.op = gauss :=
  ground.wigner_eq_real ground_isDensity ground_wigner

theorem Mixed.wigner_seed {t : ℝ} (ht : 0 < t) (h : t ≤ T) :
    wigner (seed t).op = seedW t :=
  (seed t).wigner_eq_real ((seed t).isDensity (seed_trace ht h)) (seed_wigner ht h)

theorem Mixed.wigner_witness {t ε : ℝ} (ht : 0 < t) (h : t ≤ T)
    (he : 0 < ε) (he' : ε < 1) (q₀ k₀ q₁ k₁ : ℝ) :
    wigner (witness t ε q₀ k₀ q₁ k₁).op = fun z =>
      (1-ε) * seedW t (z.1-q₀,z.2-k₀) + ε * gauss (z.1-q₁,z.2-k₁) :=
  (witness t ε q₀ k₀ q₁ k₁).wigner_eq_real (witness_isDensity ht h he he' q₀ k₀ q₁ k₁)
    (witness_wigner ht h he he' q₀ k₀ q₁ k₁)












end JointEntropy.Quantum
