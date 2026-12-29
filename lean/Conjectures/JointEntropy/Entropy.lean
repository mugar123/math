import Conjectures.JointEntropy.Certificate
import Mathlib.Analysis.SpecialFunctions.Log.NegMulLog
import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.Analysis.SpecialFunctions.Gaussian.GaussianIntegral

/-!
Differential entropy of finite mixtures and the two component bounds of Section 1.
All entropy estimates include absolute integrability of the defining integrand.
-/

open Real MeasureTheory

namespace JointEntropy
noncomputable section

variable {α : Type*} [MeasureSpace α]

def entropy (f : α → ℝ) : ℝ := ∫ x, -(f x * Real.log (f x))

abbrev EntropyIntegrable (f : α → ℝ) : Prop := Integrable (fun x => -(f x * log (f x)))

private lemma entropy_meas {f : α → ℝ} (hf : Integrable f) :
    AEStronglyMeasurable (fun x => -(f x * log (f x))) volume := by
  simpa only [Real.negMulLog_eq_neg] using
    Real.continuous_negMulLog.comp_aestronglyMeasurable hf.aestronglyMeasurable

/-- Concavity supplies an integrable lower bound even for unbounded densities.
The scalar log estimate supplies both an integrable upper bound and the binary cost. -/
theorem entropy_mix {p : ℝ} (hp : 0 < p) (hp1 : p < 1)
    {f g : α → ℝ} (hf : ∀ x, 0 < f x) (hg : ∀ x, 0 < g x)
    (If : Integrable f) (Ig : Integrable g) (mf : (∫ x, f x) = 1) (mg : (∫ x, g x) = 1)
    (Ef : EntropyIntegrable f) (Eg : EntropyIntegrable g) :
    EntropyIntegrable (fun x => (1-p)*f x + p*g x) ∧
    entropy (fun x => (1-p)*f x + p*g x) ≤ (1-p)*entropy f + p*entropy g + binary p := by
  let a := 1 - p
  have ha : 0 < a := sub_pos.mpr hp1
  let m := fun x => a * f x + p * g x
  let l := fun x => a * (-(f x * log (f x))) + p * (-(g x * log (g x)))
  let u := fun x => l x - a*f x*log a - p*g x*log p
  have Im : Integrable m := (If.const_mul a).add (Ig.const_mul p)
  have Il : Integrable l := (Ef.const_mul a).add (Eg.const_mul p)
  have If' := (If.const_mul a).mul_const (log a)
  have Ig' := (Ig.const_mul p).mul_const (log p)
  have Iu : Integrable u := (Il.sub If').sub Ig'
  have hl : ∀ x, l x ≤ -(m x * log (m x)) := by
    intro x
    have h := Real.concaveOn_negMulLog.2 (Set.mem_Ici.mpr (hf x).le)
      (Set.mem_Ici.mpr (hg x).le) ha.le hp.le (sub_add_cancel 1 p)
    simpa only [l, m, smul_eq_mul, Real.negMulLog_eq_neg] using h
  have hu : ∀ x, -(m x * log (m x)) ≤ u x := by
    intro x
    simpa only [u, m, l, neg_mul] using mixture ha hp (hf x) (hg x)
  have Em : EntropyIntegrable m := integrable_of_le_of_le (entropy_meas Im)
    (ae_of_all _ hl) (ae_of_all _ hu) Il Iu
  refine ⟨Em, (integral_mono Em Iu hu).trans_eq ?_⟩
  have hl' : (∫ x, l x) = a*entropy f + p*entropy g := by
    unfold l entropy
    rw [integral_add (Ef.const_mul a) (Eg.const_mul p), integral_const_mul, integral_const_mul]
  unfold u
  rw [integral_sub (Il.sub' If') Ig', integral_sub Il If', hl', integral_mul_const,
    integral_mul_const, integral_const_mul, integral_const_mul, mf, mg]
  unfold a binary
  ring

section Translations

variable [AddGroup α] [MeasurableAdd α] [Measure.IsAddRightInvariant (volume : Measure α)]

/-- Entropy is invariant under translation with respect to a right-invariant volume. -/
theorem entropy_shift (f : α → ℝ) (d : α) : entropy (fun x => f (x - d)) = entropy f :=
  integral_sub_right_eq_self (fun x => -(f x * log (f x))) d

theorem integrable_shift {f : α → ℝ} (hf : Integrable f) (d : α) :
    Integrable (fun x => f (x - d)) :=
  ((measurePreserving_sub_right volume d).integrable_comp hf.aestronglyMeasurable).mpr hf

theorem entropy_mix_shift {p : ℝ} (hp : 0 < p) (hp1 : p < 1)
    {f g : α → ℝ} (hf : ∀ x, 0 < f x) (hg : ∀ x, 0 < g x)
    (If : Integrable f) (Ig : Integrable g) (mf : (∫ x, f x) = 1) (mg : (∫ x, g x) = 1)
    (Ef : EntropyIntegrable f) (Eg : EntropyIntegrable g) (d e : α) :
    EntropyIntegrable (fun x => (1-p)*f (x-d) + p*g (x-e)) ∧
    entropy (fun x => (1-p)*f (x-d) + p*g (x-e)) ≤
      (1-p)*entropy f + p*entropy g + binary p := by
  have h := entropy_mix hp hp1 (fun x => hf (x-d)) (fun x => hg (x-e))
    (integrable_shift If d) (integrable_shift Ig e)
    ((integral_sub_right_eq_self f d).trans mf) ((integral_sub_right_eq_self g e).trans mg)
    (integrable_shift Ef d) (integrable_shift Eg e)
  rw [entropy_shift f d, entropy_shift g e] at h
  exact h

end Translations

/-- The tangent estimate for entropy, with an arbitrary positive reference value. -/
theorem gibbs_pointwise {u v : ℝ} (hu : 0 < u) (hv : 0 < v) :
    -(u * log u) ≤ -(u * log v) + (v-u) := by
  have h := mul_le_mul_of_nonneg_right
    (Real.log_le_sub_one_of_pos (div_pos hv hu)) hu.le
  rw [Real.log_div hv.ne' hu.ne', sub_mul (v / u), div_mul_cancel₀ _ hu.ne'] at h
  linarith only [h]

/-- Gibbs inequality, including finiteness of the entropy under an L² bound. -/
theorem entropy_gibbs {f g : α → ℝ} (hf : ∀ x, 0 < f x) (hg : ∀ x, 0 < g x)
    (If : Integrable f) (Ig : Integrable g) (mf : (∫ x, f x) = 1) (mg : (∫ x, g x) = 1)
    (If2 : Integrable (fun x => f x ^ 2))
    (Ic : Integrable (fun x => -(f x * log (g x)))) :
    EntropyIntegrable f ∧ entropy f ≤ ∫ x, -(f x * log (g x)) := by
  let u := fun x => -(f x * log (g x)) + (g x - f x)
  have Iu : Integrable u := Ic.add (Ig.sub If)
  have hu : ∀ x, -(f x * log (f x)) ≤ u x := fun x => gibbs_pointwise (hf x) (hg x)
  have hl : ∀ x, -(f x ^ 2) ≤ -(f x * log (f x)) := by
    intro x
    have h := mul_le_mul_of_nonneg_left (Real.log_le_sub_one_of_pos (hf x)) (hf x).le
    linarith only [h, hf x]
  have Ef : EntropyIntegrable f := integrable_of_le_of_le (entropy_meas If)
    (ae_of_all _ hl) (ae_of_all _ hu) If2.neg Iu
  refine ⟨Ef, (integral_mono Ef Iu hu).trans_eq ?_⟩
  unfold u
  rw [integral_add Ic (Ig.sub' If), integral_sub Ig If, mg, mf, sub_self, add_zero]

/-- An absolutely integrable entropy bound with reference Gaussian of variance s/2.
No centering hypothesis is required since the input is a raw second moment. -/
theorem entropy_gaussian {s : ℝ} (hs : 0 < s) {f : ℝ → ℝ}
    (hf : ∀ x, 0 < f x) (If : Integrable f) (mf : (∫ x, f x) = 1)
    (If2 : Integrable (fun x => f x ^ 2)) (Ix2 : Integrable (fun x => f x * x ^ 2))
    (mx2 : (∫ x, f x * x ^ 2) = s / 2) :
    EntropyIntegrable f ∧ entropy f ≤ (log π + 1 + log s) / 2 := by
  let g := fun x : ℝ => exp (-(s⁻¹) * x^2) / √(π / s⁻¹)
  have hn : 0 < π / s⁻¹ := div_pos Real.pi_pos (inv_pos.mpr hs)
  have hg (x : ℝ) : 0 < g x := div_pos (exp_pos _) (sqrt_pos_of_pos hn)
  have Ig : Integrable g := (integrable_exp_neg_mul_sq (inv_pos.mpr hs)).div_const _
  have mg : (∫ x, g x) = 1 := by
    unfold g
    rw [integral_div, integral_gaussian, div_self (sqrt_pos_of_pos hn).ne']
  have hc : (fun x => -(f x * log (g x))) =
      fun x => (f x * x ^ 2) * s⁻¹ + f x * ((log π + log s) / 2) := by
    funext x
    unfold g
    rw [Real.log_div (exp_pos _).ne' (sqrt_pos_of_pos hn).ne', Real.log_exp,
      Real.log_sqrt hn.le, Real.log_div Real.pi_pos.ne' (inv_pos.mpr hs).ne', Real.log_inv]
    ring
  have Ic : Integrable (fun x => -(f x * log (g x))) := by
    rw [hc]
    exact (Ix2.mul_const _).add (If.mul_const _)
  have h := entropy_gibbs hf hg If Ig mf mg If2 Ic
  refine ⟨h.1, h.2.trans_eq ?_⟩
  rw [hc, integral_add (Ix2.mul_const _) (If.mul_const _), integral_mul_const,
    integral_mul_const, mx2, mf]
  field_simp
  ring

/-- Integrate the cubic Taylor lower bound on relative entropy.
The elementary log upper bound controls the opposite tail and proves finiteness. -/
theorem entropy_cubic {g z : α → ℝ} (hg : ∀ x, 0 < g x) (hz : ∀ x, 0 < 1 + z x)
    (Iw : Integrable (fun x => g x * (1 + z x)))
    (Ic : Integrable (fun x => -(g x * (1 + z x) * log (g x))))
    (I1 : Integrable (fun x => g x * z x)) (I2 : Integrable (fun x => g x * z x ^ 2))
    (I3 : Integrable (fun x => g x * z x ^ 3)) :
    EntropyIntegrable (fun x => g x * (1 + z x)) ∧
    entropy (fun x => g x * (1 + z x)) ≤
      (∫ x, -(g x * (1 + z x) * log (g x))) - (∫ x, g x * z x) -
        ((∫ x, g x * z x ^ 2) / 2 - (∫ x, g x * z x ^ 3) / 6) := by
  let w := fun x => g x * (1 + z x)
  let c := fun x => -(w x * log (g x)) - g x * z x
  let l := fun x => c x - g x * z x ^ 2
  let u := fun x => c x - (g x * z x ^ 2 / 2 - g x * z x ^ 3 / 6)
  have Ic' : Integrable c := Ic.sub I1
  have Il : Integrable l := Ic'.sub I2
  have Iq := (I2.div_const 2).sub' (I3.div_const 6)
  have Iu : Integrable u := Ic'.sub Iq
  have hl (x : α) : l x ≤ -(w x * log (w x)) := by
    have h := mul_le_mul_of_nonneg_left (log_le_sub_one_of_pos (hz x))
      (mul_pos (hg x) (hz x)).le
    unfold l c w
    rw [log_mul (hg x).ne' (hz x).ne']
    linarith only [h]
  have hu (x : α) : -(w x * log (w x)) ≤ u x := by
    have h := mul_le_mul_of_nonneg_left (cubic_entropy (hz x)) (hg x).le
    unfold u c w
    rw [log_mul (hg x).ne' (hz x).ne']
    linarith only [h]
  have Ew : EntropyIntegrable w := integrable_of_le_of_le (entropy_meas Iw)
    (ae_of_all _ hl) (ae_of_all _ hu) Il Iu
  refine ⟨Ew, (integral_mono Ew Iu hu).trans_eq ?_⟩
  unfold u c w
  rw [integral_sub Ic' Iq, integral_sub Ic I1, integral_sub (I2.div_const 2) (I3.div_const 6),
    integral_div, integral_div]

end
end JointEntropy
