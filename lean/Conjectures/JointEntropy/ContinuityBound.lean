import Conjectures.JointEntropy.ContinuityTail

/-!
A quantitative form of the uniform continuity estimate in Section 4. It controls
entropy integrands in L¹ directly and allows densities which vanish on sets of
positive measure.
-/

open Real MeasureTheory Filter Topology Set
noncomputable section
namespace JointEntropy

private lemma negMulLog_le_two_sqrt {u : ℝ} (hu : 0 ≤ u) : negMulLog u ≤ 2 * √u := by
  have h := Real.negMulLog_mul (√u) (√u)
  rw [Real.mul_self_sqrt hu] at h
  have hb : negMulLog (√u) ≤ 1 := (negMulLog_le_one_sub_self (sqrt_nonneg _)).trans
    (sub_le_self _ (sqrt_nonneg _))
  rw [h, ← two_mul, ← mul_assoc]
  exact mul_le_of_le_one_right (by positivity) hb

private lemma mul_log_mono_right {a b : ℝ} (ha : 0 ≤ a) (hab : a ≤ b) :
    a * log a ≤ a * log b := by
  rcases ha.eq_or_lt with rfl | ha
  · simp
  exact mul_le_mul_of_nonneg_left (Real.log_le_log ha hab) ha.le

private lemma negMulLog_diff_le_of_le {u v M : ℝ}
    (hu : 0 ≤ u) (huv : u ≤ v) (hv : v ≤ M) :
    |negMulLog u - negMulLog v| ≤ (2 + M * √M) * √(v-u) := by
  have hM : 0 ≤ M := hu.trans (huv.trans hv)
  have hd : 0 ≤ v-u := sub_nonneg.mpr huv
  have hdv : v-u ≤ v := sub_le_self _ hu
  have hsub : negMulLog v - negMulLog u ≤ negMulLog (v-u) := by
    simp only [negMulLog_eq_neg]
    linarith only [mul_log_mono_right hu huv, mul_log_mono_right hd hdv]
  have hg : negMulLog u ≤ -(u * log v) + (v-u) := by
    rw [negMulLog_eq_neg]
    rcases hu.eq_or_lt with rfl | hu
    · simpa using huv
    exact gibbs_pointwise hu (hu.trans_le huv)
  have hlin : negMulLog u - negMulLog v ≤ M * (v-u) := by
    by_cases hv0 : v = 0
    · have hu0 := le_antisymm (huv.trans_eq hv0) hu
      simp [hu0, hv0]
    have hv' : 0 < v := lt_of_le_of_ne (hu.trans huv) (Ne.symm hv0)
    have hlog : log v ≤ M-1 := (log_le_sub_one_of_pos hv').trans (by linarith)
    simp only [negMulLog_eq_neg] at hg ⊢
    linarith only [hg, mul_le_mul_of_nonneg_right hlog hd]
  rw [abs_sub_le_iff, add_mul]
  refine ⟨hlin.trans ?_, (hsub.trans (negMulLog_le_two_sqrt hd)).trans
    (le_add_of_nonneg_right (by positivity))⟩
  refine le_add_of_nonneg_of_le (by positivity) ?_
  rw [mul_assoc]
  exact mul_le_mul_of_nonneg_left ((mul_self_sqrt hd).symm.le.trans
    (mul_le_mul_of_nonneg_right (sqrt_le_sqrt (hdv.trans hv)) (sqrt_nonneg _))) hM

/-- An explicit modulus at zero and everywhere else on the bounded range. -/
theorem negMulLog_diff_le {u v M : ℝ} (hu : u ∈ Icc 0 M) (hv : v ∈ Icc 0 M) :
    |negMulLog u - negMulLog v| ≤ (2 + M * √M) * √|u-v| := by
  rcases le_total u v with h | h
  · rw [abs_sub_comm u v, abs_of_nonneg (sub_nonneg.mpr h)]
    exact negMulLog_diff_le_of_le hu.1 h hv.2
  rw [abs_sub_comm (negMulLog u), abs_of_nonneg (sub_nonneg.mpr h)]
  exact negMulLog_diff_le_of_le hv.1 h hu.2

theorem abs_mul_log_le_sqrt {u M : ℝ} (hu : u ∈ Icc 0 M) :
    |u * log u| ≤ (2 + M * √M) * √u := by
  have h0 : (0 : ℝ) ∈ Icc 0 M := ⟨le_rfl, hu.1.trans hu.2⟩
  have h := negMulLog_diff_le hu h0
  rw [negMulLog_zero, sub_zero, sub_zero, abs_of_nonneg hu.1,
    negMulLog_eq_neg, abs_neg] at h
  exact h

/-- Bounded nonnegative densities with a finite second moment have finite entropy. -/
theorem entropyIntegrable_of_bounded_second_moment {f : ℝ → ℝ} {M : ℝ}
    (hf : ∀ᵐ x, f x ∈ Icc 0 M) (If : Integrable f)
    (I2 : Integrable (fun x => f x * x ^ 2)) : EntropyIntegrable f := by
  have hs := (integral_sqrt_of_second_moment zero_lt_one
    (hf.mono fun _ hx => hx.1) If I2).1
  refine (hs.const_mul (2 + M * √M)).mono' ?_ ?_
  · simpa only [negMulLog_eq_neg] using
      continuous_negMulLog.comp_aestronglyMeasurable If.aestronglyMeasurable
  filter_upwards [hf] with x hx
  rw [Real.norm_eq_abs, abs_neg]
  exact abs_mul_log_le_sqrt hx

/-- Uniform tail control of the absolute entropy integrand. -/
theorem integral_abs_mul_log_tail {f : ℝ → ℝ} {M R : ℝ} (hR : 0 < R)
    (hf : ∀ᵐ x, f x ∈ Icc 0 M) (If : Integrable f)
    (I2 : Integrable (fun x => f x * x ^ 2)) :
    (∫ x in {x | R < |x|}, |f x * log (f x)|) ≤
      (2 + M * √M) * (√(∫ x, f x * x ^ 2) * √(2 / R)) := by
  have hM : 0 ≤ M := by
    obtain ⟨_, h⟩ := hf.exists
    exact h.1.trans h.2
  have hs := integral_sqrt_tail hR (hf.mono fun _ hx => hx.1) I2
  have hE : Integrable (fun x => |f x * log (f x)|) := by
    simpa only [abs_neg] using (entropyIntegrable_of_bounded_second_moment hf If I2).abs
  calc
    _ ≤ ∫ x in {x | R < |x|}, (2 + M * √M) * √(f x) := by
      exact integral_mono_ae hE.integrableOn (hs.1.const_mul _)
        (ae_restrict_of_ae <| hf.mono fun _ hx => abs_mul_log_le_sqrt hx)
    _ ≤ _ := by
      rw [integral_const_mul]
      exact mul_le_mul_of_nonneg_left hs.2 (by positivity)

end JointEntropy
