import Conjectures.JointEntropy.Entropy

/-! Entropy of any finite convex mixture, on an arbitrary measure
space, including zero weights and densities that vanish. -/
open Real MeasureTheory
noncomputable section
namespace JointEntropy

variable {ι α : Type*} [Fintype ι] [MeasureSpace α]

private lemma mixing_term {w f g : ℝ} (hw : 0 ≤ w) (hf : 0 ≤ f) (hg : w*f ≤ g) :
    -(w*f*log g) ≤ w * -(f*log f) - (w*log w)*f := by
  rcases hw.eq_or_lt with h|h
  · simp [← h]
  rcases hf.eq_or_lt with k|k
  · simp [← k]
  have hl := log_le_log (mul_pos h k) hg
  rw [log_mul h.ne' k.ne'] at hl
  linarith only [mul_le_mul_of_nonneg_left hl (mul_pos h k).le]

theorem finite_mixture {w : ι → ℝ} {f : ι → α → ℝ} {g : α → ℝ}
    (hw : ∀ i, 0 ≤ w i) (hm : ∑ i, w i = 1)
    (hf : ∀ i, ∀ᵐ x, 0 ≤ f i x) (hi : ∀ i, Integrable (f i))
    (hn : ∀ i, (∫ x, f i x) = 1) (he : ∀ i, EntropyIntegrable (f i))
    (hg : g =ᵐ[volume] fun x => ∑ i, w i * f i x) :
    Integrable g ∧ (∫ x, g x) = 1 ∧ EntropyIntegrable g ∧
    (∑ i, w i * entropy (f i)) ≤ entropy g ∧
    entropy g ≤ (∑ i, w i * entropy (f i)) - ∑ i, w i * log (w i) := by
  have ih (i) (_ : i ∈ Finset.univ) := (hi i).const_mul (w i)
  have ig := (integrable_finsetSum _ ih).congr hg.symm
  refine ⟨ig, ?_, ?_⟩
  · rw [integral_congr_ae hg, integral_finsetSum _ ih]
    simp only [integral_const_mul, hn, mul_one, hm]
  let l := fun x => ∑ i, w i * -(f i x * log (f i x))
  let d := fun x => ∑ i, (w i * log (w i)) * f i x
  have il (i) (_ : i ∈ Finset.univ) := (he i).const_mul (w i)
  have id (i) (_ : i ∈ Finset.univ) := (hi i).const_mul (w i * log (w i))
  have i₁ : Integrable l := integrable_finsetSum _ il
  have i₂ : Integrable d := integrable_finsetSum _ id
  have hl : ∀ᵐ x, l x ≤ -(g x * log (g x)) := by
    filter_upwards [ae_all_iff.mpr hf, hg] with x hx eg
    rw [eg]
    simpa only [l, smul_eq_mul, negMulLog_eq_neg] using
      concaveOn_negMulLog.le_map_sum (fun i _ => hw i) hm
        (fun i _ => Set.mem_Ici.mpr (hx i))
  have hu : ∀ᵐ x, -(g x * log (g x)) ≤ l x - d x := by
    filter_upwards [ae_all_iff.mpr hf, hg] with x hx eg
    unfold l d
    conv_lhs => arg 1; lhs; rw [eg]
    rw [Finset.sum_mul, ← Finset.sum_neg_distrib, ← Finset.sum_sub_distrib]
    apply Finset.sum_le_sum
    intro i h
    apply mixing_term (hw i) (hx i)
    rw [eg]
    exact Finset.single_le_sum (f := fun j => w j * f j x)
      (fun j _ => mul_nonneg (hw j) (hx j)) h
  have ha : AEStronglyMeasurable (fun x => -(g x * log (g x))) volume := by
    simpa only [negMulLog_eq_neg] using continuous_negMulLog.comp_aestronglyMeasurable
      ig.aestronglyMeasurable
  have iu := i₁.sub' i₂
  have hG : EntropyIntegrable g := integrable_of_le_of_le ha hl hu i₁ iu
  have el : (∫ x, l x) = ∑ i, w i * entropy (f i) := by
    unfold l entropy
    rw [integral_finsetSum _ il]
    simp only [integral_const_mul]
  have ed : (∫ x, d x) = ∑ i, w i * log (w i) := by
    unfold d
    rw [integral_finsetSum _ id]
    simp only [integral_const_mul, hn, mul_one]
  refine ⟨hG, el.symm.trans_le (integral_mono_ae i₁ hG hl), ?_⟩
  rw [← el, ← ed, ← integral_sub i₁ i₂]
  exact integral_mono_ae hG iu hu

end JointEntropy
