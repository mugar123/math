import Conjectures.JointEntropy.PathBalanceForm
import Conjectures.JointEntropy.PathUnitaryGenerator
import Conjectures.JointEntropy.BarrierPath

/-!
# Spatial integrals of a finite Schwartz ensemble

The values of the individual amplitudes make one Euclidean vector. Its
squared norm is the measured density, and its spatial derivative is
computed componentwise. Integrating pointwise inner products recovers the
quadratic forms used to balance the ensemble.
-/

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped SchwartzMap InnerProductSpace ComplexConjugate ENNReal
noncomputable section
namespace JointEntropy.Path
open Quantum

variable {n : ℕ}

/-- The vector of amplitudes, including their probability weights. -/
def amp (f : Fin n → S) (x : ℝ) : EuclideanSpace ℂ (Fin n) :=
  WithLp.toLp 2 (fun i => f i x)

@[simp] theorem amp_apply (f : Fin n → S) (x : ℝ) (i : Fin n) : amp f x i = f i x := rfl

theorem amp_norm_sq (f : Fin n → S) (x : ℝ) : ‖amp f x‖^2 = ∑ i, ‖f i x‖^2 :=
  EuclideanSpace.norm_sq_eq _

theorem amp_bornX (f : Fin n → S) (x : ℝ) :
    ‖amp f x‖^2 = (Balance.waves f).bornX x :=
  amp_norm_sq f x

theorem amp_bornP (f : Fin n → S) (x : ℝ) :
    ‖amp (physical ∘ f) x‖^2 = (Balance.waves f).bornP x := by
  rw [amp_norm_sq]
  exact Finset.sum_congr rfl fun _ _ => by rw [Function.comp_apply, physical_asWave]; rfl

/-- Differentiate the Euclidean vector by transporting the product
derivative across the continuous linear equivalence. -/
theorem amp_hasDerivAt (f : Fin n → S) (x : ℝ) :
    HasDerivAt (amp f) (amp (D ∘ f) x) x := by
  have hd : HasDerivAt (fun t i => f i t) (fun i => D (f i) x) x :=
    hasDerivAt_pi.mpr fun i => (f i).hasDerivAt x
  exact (PiLp.continuousLinearEquiv 2 ℝ (fun _ : Fin n => ℂ)).symm.hasFDerivAt.comp_hasDerivAt x hd

@[fun_prop] theorem amp_continuous (f : Fin n → S) : Continuous (amp f) :=
  continuous_iff_continuousAt.mpr fun x => (amp_hasDerivAt f x).continuousAt

theorem amp_X (f : Fin n → S) (x : ℝ) :
    amp (X ∘ f) x = (x : ℂ) • amp f x := by
  ext i
  exact X_apply (f i) x

theorem amp_P (f : Fin n → S) (x : ℝ) :
    amp (P ∘ f) x = (-I) • amp (D ∘ f) x := by
  ext i
  exact P_apply (f i) x

theorem amp_X_sq (f : Fin n → S) (x : ℝ) :
    ‖amp (X ∘ f) x‖^2 = (x * ‖amp f x‖)^2 := by
  rw [amp_X, norm_smul, Complex.norm_real, Real.norm_eq_abs, mul_pow, sq_abs, mul_pow]

theorem amp_P_sq (f : Fin n → S) (x : ℝ) :
    ‖amp (P ∘ f) x‖^2 = ‖amp (D ∘ f) x‖^2 := by
  rw [amp_P, norm_smul, norm_neg, Complex.norm_I, one_mul]

theorem amp_inner_XP (f : Fin n → S) (x : ℝ) :
    (⟪amp (X ∘ f) x, amp (P ∘ f) x⟫_ℂ).re =
      x * (⟪amp f x, amp (D ∘ f) x⟫_ℂ).im := by
  rw [amp_X, amp_P, inner_smul_left, inner_smul_right, Complex.conj_ofReal,
    Complex.re_ofReal_mul, neg_mul, Complex.neg_re, Complex.I_mul_re, neg_neg]

private theorem column_inner_integrable (f g : S) :
    Integrable fun x => ⟪f x, g x⟫_ℂ :=
  (g.memLp 2 volume).integrable_mul (f.memLp 2 volume).star

theorem amp_inner_integrable (f g : Fin n → S) :
    Integrable fun x => ⟪amp f x, amp g x⟫_ℂ := by
  simp_rw [PiLp.inner_apply, amp_apply]
  exact integrable_finsetSum _ fun i _ => column_inner_integrable (f i) (g i)

theorem amp_integral_inner (f g : Fin n → S) :
    (∫ x, ⟪amp f x, amp g x⟫_ℂ) = ∑ i, ⟪(f i).toLp 2, (g i).toLp 2⟫_ℂ := by
  simp_rw [PiLp.inner_apply, amp_apply]
  rw [integral_finsetSum _ (fun i _ => column_inner_integrable (f i) (g i))]
  refine Finset.sum_congr rfl fun i _ => ?_
  have hi := (Fock.asWave (f i)).ket_inner (Fock.asWave (g i))
  rw [Fock.asWave_ket, Fock.asWave_ket] at hi
  exact hi.symm

theorem amp_form (f g : Fin n → S) :
    (∫ x, (⟪amp f x, amp g x⟫_ℂ).re) = Balance.form f g := by
  simp_rw [← RCLike.re_to_complex]
  rw [integral_re (amp_inner_integrable f g), amp_integral_inner, RCLike.re_to_complex,
    Complex.re_sum, Balance.form]

theorem amp_sq_integrable (f : Fin n → S) :
    Integrable fun x => ‖amp f x‖^2 := by
  simp_rw [amp_norm_sq]
  exact integrable_finsetSum _ fun i _ =>
    (memLp_two_iff_integrable_sq_norm (f i).continuous.aestronglyMeasurable).mp
      ((f i).memLp 2 volume)

theorem amp_integral_sq (f : Fin n → S) :
    (∫ x, ‖amp f x‖^2) = Balance.form f f := by
  simpa only [← RCLike.re_to_complex, inner_self_eq_norm_sq] using amp_form f f

theorem amp_second_integrable (f : Fin n → S) :
    Integrable fun x => ‖amp f x‖^2 * x^2 := by
  simpa only [amp_X_sq, mul_pow, mul_comm (‖amp f _‖ ^ 2)] using amp_sq_integrable (X ∘ f)

theorem amp_norm_integrable (f : Fin n → S) :
    Integrable fun x => ‖amp f x‖ := by
  have ht := integral_sqrt_of_second_moment zero_lt_one
    (ae_of_all _ fun x => sq_nonneg ‖amp f x‖) (amp_sq_integrable f) (amp_second_integrable f)
  simpa only [sqrt_sq (norm_nonneg _)] using ht.1

theorem amp_integrable (f : Fin n → S) : Integrable (amp f) :=
  (integrable_norm_iff (amp_continuous f).aestronglyMeasurable).mp (amp_norm_integrable f)

theorem amp_variance (f : Fin n → S) :
    (∫ x, (x * ‖amp f x‖)^2) = Balance.form (X ∘ f) (X ∘ f) := by
  simpa only [amp_X_sq] using amp_integral_sq (X ∘ f)

theorem amp_kinetic (f : Fin n → S) :
    (∫ x, ‖amp (D ∘ f) x‖^2) = Balance.form (P ∘ f) (P ∘ f) := by
  simpa only [amp_P_sq] using amp_integral_sq (P ∘ f)

theorem amp_current_integrable (f : Fin n → S) (σ : ℝ) :
    Integrable (fun x => x * (σ * (⟪amp f x, amp (D ∘ f) x⟫_ℂ).im)) := by
  have hi := (amp_inner_integrable (X ∘ f) (P ∘ f)).re.const_mul σ
  simpa only [RCLike.re_to_complex, amp_inner_XP, mul_left_comm σ] using hi

theorem amp_current (f : Fin n → S) (σ : ℝ) :
    (∫ x, x * (σ * (⟪amp f x, amp (D ∘ f) x⟫_ℂ).im)) =
      σ * Balance.form (X ∘ f) (P ∘ f) := by
  rw [← amp_form, ← integral_const_mul]
  simp only [amp_inner_XP, mul_left_comm σ]

variable {f : Fin n → S} {A u σ : ℝ}

theorem amp_pos (hg : ∃ i, IsGaussian (f i)) (x : ℝ) : 0 < ‖amp f x‖ := by
  obtain ⟨i, hi⟩ := hg
  have hp := (hi.born_pos (u := Balance.waves f) (i := i) rfl x).1
  rw [← amp_bornX] at hp
  exact lt_of_le_of_ne (norm_nonneg _) (sq_pos_iff.mp hp).symm

/-- Spatial input for a measurement in either representation. The
mixed form carries the sign of the physical current. -/
theorem amp_measurement
    (hm : Balance.form f f = 1)
    (hx : Balance.form (X ∘ f) (X ∘ f) = Barrier.V A u)
    (hp : Balance.form (P ∘ f) (P ∘ f) = Barrier.V A u)
    (hc : σ * Balance.form (X ∘ f) (P ∘ f) = u)
    (hg : ∃ i, IsGaussian (f i)) :
    Barrier.Measurement A u σ (amp f) (amp (D ∘ f)) :=
  ⟨amp_hasDerivAt f, amp_continuous _, amp_pos hg, (amp_integral_sq f).trans hm,
    (amp_variance f).trans hx, (amp_current f σ).trans hc, amp_sq_integrable _,
    (amp_kinetic f).trans_le hp.le⟩










end JointEntropy.Path
