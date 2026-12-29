import Conjectures.JointEntropy.ContinuityBound
import Mathlib.MeasureTheory.Function.ConvergenceInMeasure

/-!
Section 4, continuity of the marginal entropies under L¹ convergence. In fact
the entropy integrands converge in L¹. The limit requires no separate moment or
range hypotheses, since they follow by passing to an almost everywhere convergent
subsequence and applying Fatou's lemma.
-/

open Real MeasureTheory Filter Topology Set
open scoped ENNReal

noncomputable section
namespace JointEntropy

/-- Choose the splitting radius to be the reciprocal square root of the mass. -/
private lemma integral_sqrt_le_fourth_root {f : ℝ → ℝ} {K : ℝ}
    (hf : 0 ≤ᵐ[volume] f) (If : Integrable f) (I2 : Integrable (fun x => f x * x ^ 2))
    (hK : (∫ x, f x * x ^ 2) ≤ K) :
    (∫ x, √(f x)) ≤ (1 + √K) * √(2 * √(∫ x, f x)) := by
  let d := ∫ x, f x
  have hd : 0 ≤ d := integral_nonneg_of_ae hf
  rcases hd.eq_or_lt with hd | hd
  · have h0 := (integral_eq_zero_iff_of_nonneg_ae hf If).mp hd.symm
    have hs : (fun x => √(f x)) =ᵐ[volume] fun _ => (0 : ℝ) := by
      filter_upwards [h0] with x hx
      rw [hx, Pi.zero_apply, sqrt_zero]
    rw [integral_congr_ae hs, integral_zero]
    positivity
  have hs := (integral_sqrt_of_second_moment (inv_pos.mpr (sqrt_pos_of_pos hd)) hf If I2).2
  have he : d * (2 * (√d)⁻¹) = 2 * √d := by
    rw [mul_left_comm, ← div_eq_mul_inv, Real.div_sqrt]
  change _ ≤ √d * √(2 * (√d)⁻¹) + _ at hs
  rw [← sqrt_mul hd.le, he, div_inv_eq_mul] at hs
  refine hs.trans ?_
  rw [add_mul, one_mul]
  exact add_le_add le_rfl (mul_le_mul_of_nonneg_right (sqrt_le_sqrt hK) (sqrt_nonneg _))

/-- The L¹ distance of the entropy integrands has a uniform fourth-root modulus
on the set of functions bounded by M with second moment at most K. -/
theorem integral_negMulLog_diff_le {f g : ℝ → ℝ} {M K : ℝ}
    (hf : ∀ᵐ x, f x ∈ Icc 0 M) (hg : ∀ᵐ x, g x ∈ Icc 0 M)
    (If : Integrable f) (Ig : Integrable g)
    (If2 : Integrable (fun x => f x * x ^ 2)) (Ig2 : Integrable (fun x => g x * x ^ 2))
    (hf2 : (∫ x, f x * x ^ 2) ≤ K) (hg2 : (∫ x, g x * x ^ 2) ≤ K) :
    (∫ x, |negMulLog (f x) - negMulLog (g x)|) ≤
      (2 + M * √M) * ((1 + √(2 * K)) * √(2 * √(∫ x, |f x - g x|))) := by
  have hM : 0 ≤ M := by
    obtain ⟨_, h⟩ := hf.exists
    exact h.1.trans h.2
  let d := fun x => |f x - g x|
  have hd : 0 ≤ᵐ[volume] d := ae_of_all _ fun _ => abs_nonneg _
  have Id : Integrable d := (If.sub Ig).abs
  have he : (fun x => d x * x ^ 2) = fun x => |f x * x ^ 2 - g x * x ^ 2| := by
    funext x
    rw [← sub_mul, abs_mul, abs_of_nonneg (sq_nonneg x)]
  have Id2 : Integrable (fun x => d x * x ^ 2) := he.symm ▸ (If2.sub Ig2).abs
  have hd2 : (∫ x, d x * x ^ 2) ≤ 2 * K := by
    calc
      _ ≤ ∫ x, f x * x ^ 2 + g x * x ^ 2 := by
        refine integral_mono_ae Id2 (If2.add Ig2) ?_
        filter_upwards [hf, hg] with x hx hy
        rw [← add_mul]
        exact mul_le_mul_of_nonneg_right
          (abs_sub_le_iff.mpr ⟨by linarith [hy.1], by linarith [hx.1]⟩) (sq_nonneg _)
      _ ≤ _ := by
        rw [integral_add If2 Ig2, two_mul]
        exact add_le_add hf2 hg2
  have hs := (integral_sqrt_of_second_moment zero_lt_one hd Id Id2).1
  have hI : Integrable (fun x => |negMulLog (f x) - negMulLog (g x)|) := by
    rw [negMulLog_eq_neg]
    exact ((entropyIntegrable_of_bounded_second_moment hf If If2).sub
      (entropyIntegrable_of_bounded_second_moment hg Ig Ig2)).abs
  calc
    _ ≤ ∫ x, (2 + M * √M) * √(d x) := by
      refine integral_mono_ae hI (hs.const_mul _) ?_
      filter_upwards [hf, hg] with x hx hy using negMulLog_diff_le hx hy
    _ ≤ _ := by
      rw [integral_const_mul]
      exact mul_le_mul_of_nonneg_left (integral_sqrt_le_fourth_root hd Id Id2 hd2)
        (by positivity)

variable {F : ℕ → ℝ → ℝ} {f : ℝ → ℝ} {M K : ℝ}

/-- The bounded range and second moment bound pass to the L¹ limit. -/
theorem bounded_second_moment_of_tendsto_L1
    (hF : ∀ n, ∀ᵐ x, F n x ∈ Icc 0 M) (IF : ∀ n, Integrable (F n))
    (I2 : ∀ n, Integrable (fun x => F n x * x ^ 2))
    (hK : ∀ n, (∫ x, F n x * x ^ 2) ≤ K) (If : Integrable f)
    (ht : Tendsto (fun n => ∫ x, |F n x - f x|) atTop (𝓝 0)) :
    (∀ᵐ x, f x ∈ Icc 0 M) ∧ Integrable (fun x => f x * x ^ 2) ∧
      (∫ x, f x * x ^ 2) ≤ K := by
  have hmeas : TendstoInMeasure volume F atTop f := by
    apply tendstoInMeasure_of_tendsto_eLpNorm (one_ne_zero : (1 : ℝ≥0∞) ≠ 0)
    have ht' := ENNReal.tendsto_ofReal ht
    rw [ENNReal.ofReal_zero] at ht'
    refine ht'.congr' (Eventually.of_forall fun n => ?_)
    have hi := (IF n).sub If
    dsimp only
    rw [eLpNorm_one_eq_lintegral_enorm hi.aestronglyMeasurable,
      ← ofReal_integral_norm_eq_lintegral_enorm hi]
    simp only [Pi.sub_apply, Real.norm_eq_abs]
  obtain ⟨s, _, hs⟩ := hmeas.exists_seq_tendsto_ae
  have hf : ∀ᵐ x, f x ∈ Icc 0 M := by
    filter_upwards [hs, ae_all_iff.mpr hF] with x hx h
    exact isClosed_Icc.mem_of_tendsto hx (Eventually.of_forall fun i => h (s i))
  let G := fun n x => F (s n) x * x ^ 2
  have IG (n) : Integrable (G n) := I2 (s n)
  have hG : ∀ᵐ x, Tendsto (fun n => G n x) atTop (𝓝 (f x * x ^ 2)) :=
    hs.mono fun x hx => hx.mul_const (x ^ 2)
  have hG0 (n) : 0 ≤ᵐ[volume] G n :=
    (hF (s n)).mono fun x hx => mul_nonneg hx.1 (sq_nonneg x)
  have hK0 : 0 ≤ K := (integral_nonneg_of_ae (hG0 0)).trans (hK (s 0))
  have hlim : liminf (fun n => ∫⁻ x, ‖G n x‖ₑ) atTop ≤ ENNReal.ofReal K := by
    refine liminf_le_of_frequently_le' (Frequently.of_forall fun n => ?_)
    rw [← ofReal_integral_norm_eq_lintegral_enorm (IG n)]
    have he : (fun x => ‖G n x‖) =ᵐ[volume] G n :=
      (hG0 n).mono fun _ hx => Real.norm_of_nonneg hx
    rw [integral_congr_ae he]
    exact ENNReal.ofReal_le_ofReal (hK (s n))
  have If2 := integrable_of_tendsto hG (fun n => (IG n).aestronglyMeasurable)
    (hlim.trans_lt ENNReal.ofReal_lt_top).ne
  refine ⟨hf, If2, ?_⟩
  have hle := (lintegral_enorm_le_liminf_of_tendsto hG
    (fun n => (IG n).aemeasurable.enorm)).trans hlim
  rw [← ofReal_integral_norm_eq_lintegral_enorm If2, ENNReal.ofReal_le_ofReal_iff hK0] at hle
  exact (le_abs_self _).trans (abs_integral_le_integral_abs.trans
    (by simpa only [Real.norm_eq_abs] using hle))

/-- Entropy is continuous along any sequence converging in L¹ whose terms are
nonnegative with a uniform essential bound and a uniform second moment bound.
No mass normalization, strict positivity or pointwise convergence is needed. -/
theorem tendsto_entropy_of_tendsto_L1
    (hF : ∀ n, ∀ᵐ x, F n x ∈ Icc 0 M) (IF : ∀ n, Integrable (F n))
    (I2 : ∀ n, Integrable (fun x => F n x * x ^ 2))
    (hK : ∀ n, (∫ x, F n x * x ^ 2) ≤ K) (If : Integrable f)
    (ht : Tendsto (fun n => ∫ x, |F n x - f x|) atTop (𝓝 0)) :
    (∀ n, EntropyIntegrable (F n)) ∧ EntropyIntegrable f ∧
    Tendsto (fun n => ∫ x, |negMulLog (F n x) - negMulLog (f x)|) atTop (𝓝 0) ∧
    Tendsto (fun n => entropy (F n)) atTop (𝓝 (entropy f)) := by
  obtain ⟨hf, If2, hf2⟩ := bounded_second_moment_of_tendsto_L1 hF IF I2 hK If ht
  have EF (n) := entropyIntegrable_of_bounded_second_moment (hF n) (IF n) (I2 n)
  have Ef := entropyIntegrable_of_bounded_second_moment hf If If2
  have hI : Tendsto (fun n => ∫ x, |negMulLog (F n x) - negMulLog (f x)|) atTop (𝓝 0) := by
    refine tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds ?_
      (fun _ => integral_nonneg fun _ => abs_nonneg _)
      (fun n => integral_negMulLog_diff_le (hF n) hf (IF n) If (I2 n) If2 (hK n) hf2)
    simpa only [sqrt_zero, mul_zero] using
      (((ht.sqrt.const_mul 2).sqrt.const_mul (1 + √(2 * K))).const_mul (2 + M * √M))
  refine ⟨EF, Ef, hI, tendsto_iff_dist_tendsto_zero.mpr ?_⟩
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds hI
    (fun _ => dist_nonneg) (fun n => ?_)
  rw [Real.dist_eq, entropy, entropy, ← integral_sub (EF n) Ef, negMulLog_eq_neg]
  exact abs_integral_le_integral_abs

end JointEntropy
