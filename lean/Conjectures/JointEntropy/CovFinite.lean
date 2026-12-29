import Conjectures.JointEntropy.CovLimit

/-! A finite upper bound on the set of deficits, independent of the sharp
uncertainty estimate. We prove entropy subadditivity and the Wigner ceiling
1/π to control the real supremum. -/

open Real MeasureTheory Measure Filter
noncomputable section
namespace JointEntropy.Cov
open Quantum

private theorem positive_integral {f : ℝ → ℝ} (hf : ∀ x, 0 < f x) (hi : Integrable f) :
    0 < (∫ x, f x) := by
  have hu : Function.support f = Set.univ := Set.eq_univ_of_forall (fun x => (hf x).ne')
  rw [integral_pos_iff_support_of_nonneg (fun x => (hf x).le) hi, hu]
  simp

theorem cross_x {w : ℝ × ℝ → ℝ} (hw : ∀ z, 0 < w z)
    (hi : Integrable w) (he : EntropyIntegrable (posLaw w)) :
    HasMoment (fun z => -(w z * log (posLaw w z.1))) (entropy (posLaw w)) := by
  rw [Measure.volume_eq_prod] at hi
  have hx : Integrable (posLaw w) := hi.integral_prod_left
  have hl := (Real.measurable_log.comp_aemeasurable hx.aemeasurable).aestronglyMeasurable
  have hc : Integrable (fun z => -(w z * log (posLaw w z.1))) (volume.prod volume) := by
    refine (integrable_prod_iff (f := fun z => -(w z * log (posLaw w z.1)))
      (hi.aestronglyMeasurable.mul hl.comp_fst).neg).mpr ?_
    constructor
    · filter_upwards [hi.prod_right_ae] with x h
      exact (h.mul_const (log (posLaw w x))).neg
    · refine he.norm.congr (ae_of_all _ fun x => ?_)
      have hp : 0 ≤ posLaw w x := integral_nonneg (fun p => (hw (x,p)).le)
      simp only [norm_neg,norm_mul,Real.norm_of_nonneg hp,Real.norm_of_nonneg (hw _).le,
        integral_mul_const]
      rfl
  unfold HasMoment
  rw [Measure.volume_eq_prod]
  refine ⟨hc,?_⟩
  rw [integral_prod _ hc]
  simp only [integral_neg, integral_mul_const, entropy, posLaw]

theorem cross_p {w : ℝ × ℝ → ℝ} (hw : ∀ z, 0 < w z)
    (hi : Integrable w) (he : EntropyIntegrable (momLaw w)) :
    HasMoment (fun z => -(w z * log (momLaw w z.2))) (entropy (momLaw w)) := by
  rw [Measure.volume_eq_prod] at hi
  have hp : Integrable (momLaw w) := hi.integral_prod_right
  have hl := (Real.measurable_log.comp_aemeasurable hp.aemeasurable).aestronglyMeasurable
  have hc : Integrable (fun z => -(w z * log (momLaw w z.2))) (volume.prod volume) := by
    refine (integrable_prod_iff' (f := fun z => -(w z * log (momLaw w z.2)))
      (hi.aestronglyMeasurable.mul hl.comp_snd).neg).mpr ?_
    constructor
    · filter_upwards [hi.prod_left_ae] with p h
      exact (h.mul_const (log (momLaw w p))).neg
    · refine he.norm.congr (ae_of_all _ fun p => ?_)
      have hp : 0 ≤ momLaw w p := integral_nonneg (fun x => (hw (x,p)).le)
      simp only [norm_neg,norm_mul,Real.norm_of_nonneg hp,Real.norm_of_nonneg (hw _).le,
        integral_mul_const]
      rfl
  unfold HasMoment
  rw [Measure.volume_eq_prod]
  refine ⟨hc,?_⟩
  rw [integral_prod_symm _ hc]
  simp only [integral_neg, integral_mul_const, entropy, momLaw]

theorem subadditivity {w : ℝ × ℝ → ℝ} (hw : ∀ z, 0 < w z)
    (hm : HasMoment w 1) (he : EntropyIntegrable w)
    (hx : EntropyIntegrable (posLaw w)) (hp : EntropyIntegrable (momLaw w)) :
    entropy w ≤ entropy (posLaw w) + entropy (momLaw w) := by
  have hc := (cross_x hw hm.1 hx).add (cross_p hw hm.1 hp)
  have hi := hm.1
  have hmass := hm.2
  rw [Measure.volume_eq_prod] at hi hmass
  have hprod : HasMoment (fun z => posLaw w z.1 * momLaw w z.2) 1 := by
    unfold HasMoment
    rw [Measure.volume_eq_prod]
    refine ⟨hi.integral_prod_left.mul_prod hi.integral_prod_right, ?_⟩
    rw [integral_prod_mul, show (∫ x, posLaw w x) = 1 from (integral_prod _ hi).symm.trans hmass,
      show (∫ p, momLaw w p) = 1 from (integral_prod_symm _ hi).symm.trans hmass, one_mul]
  have h := hc.add (hprod.sub hm)
  rw [sub_self,add_zero] at h
  refine le_trans (integral_mono_ae he h.1 ?_) h.2.le
  rw [Measure.volume_eq_prod]
  filter_upwards [quasiMeasurePreserving_fst.ae hi.prod_right_ae,
    quasiMeasurePreserving_snd.ae hi.prod_left_ae] with z h₁ h₂
  have hx' : 0 < posLaw w z.1 := positive_integral (fun y => hw (z.1,y)) h₁
  have hp' : 0 < momLaw w z.2 := positive_integral (fun x => hw (x,z.2)) h₂
  have hh := gibbs_pointwise (hw z) (mul_pos hx' hp')
  rw [log_mul hx'.ne' hp'.ne', mul_add,neg_add] at hh
  exact hh

private lemma kernel_bound {n : ℕ} (u : Ensemble n) (x y : ℝ) :
    ‖u.kernel (x+y) (x-y)‖ ≤ (u.bornX (x+y) + u.bornX (x-y))/2 := by
  unfold Ensemble.kernel Ensemble.bornX
  rw [← Finset.sum_add_distrib, Finset.sum_div]
  refine norm_sum_le_of_le _ ?_
  intro i _
  rw [norm_mul,Complex.norm_conj]
  nlinarith only [sq_nonneg (‖(u i).ψ (x+y)‖ - ‖(u i).ψ (x-y)‖)]

/-- A pointwise ceiling for an arbitrary finite ensemble with normalized
position law. The proof uses the kernel definition of the Wigner transform. -/
theorem wigner_ceiling {n : ℕ} (u : Ensemble n) (hi : Integrable u.bornX)
    (hm : (∫ x, u.bornX x) = 1) (x p : ℝ) : ‖u.wigner x p‖ ≤ 1/π := by
  rw [Ensemble.wigner,norm_div,Complex.norm_real,Real.norm_of_nonneg pi_pos.le]
  apply div_le_div_of_nonneg_right _ pi_pos.le
  apply le_trans (norm_integral_le_integral_norm _)
  have he : (∫ y, (u.bornX (x+y)+u.bornX (x-y))/2) = 1 := by
    rw [integral_div,integral_add (hi.comp_add_left _) (hi.comp_sub_left _),
      integral_add_left_eq_self, integral_sub_left_eq_self, hm]
    norm_num
  rw [← he]
  apply integral_mono (u.wigner_integrable x p).norm
    (((hi.comp_add_left _).add (hi.comp_sub_left _)).div_const 2)
  intro y
  simpa [Complex.norm_exp] using kernel_bound u x y

theorem entropy_floor {n : ℕ} {u : Ensemble n} {w : ℝ × ℝ → ℝ}
    (hw : ∀ z, 0 < w z) (hm : HasMoment w 1) (he : EntropyIntegrable w)
    (hu : ∀ x p : ℝ, u.wigner x p = ↑(w (x,p))) (hx : u.bornX = posLaw w) :
    log π ≤ entropy w := by
  have hb : Integrable u.bornX ∧ (∫ x, u.bornX x) = 1 := by
    obtain ⟨hi,hm'⟩ := hm
    rw [Measure.volume_eq_prod] at hi hm'
    rw [hx]
    exact ⟨hi.integral_prod_left, (integral_prod _ hi).symm.trans hm'⟩
  have h := hm.const_mul (log π)
  rw [mul_one] at h
  refine h.2.ge.trans (integral_mono h.1 he ?_)
  intro z
  have hz := wigner_ceiling u hb.1 hb.2 z.1 z.2
  rw [hu, Prod.mk.eta, Complex.norm_real, Real.norm_of_nonneg (hw z).le] at hz
  have hl := log_le_log (hw z) hz
  rw [one_div,log_inv] at hl
  linarith only [mul_le_mul_of_nonneg_left hl (hw z).le]

theorem Strict.ceiling {u : Ensemble 3} {w : ℝ × ℝ → ℝ} {X Y C : ℝ}
    (h : Strict u w X Y C) : marginalDeficit w ≤ 1 + information X Y C := by
  have h₁ := entropy_floor h.positive h.moments.mass h.jointInt h.quantum.wigner h.quantum.position
  have h₂ := subadditivity h.positive h.moments.mass h.jointInt h.posInt h.momInt
  rw [marginalDeficit, h.moments.corrected, vacEntropy]
  linarith only [h₁,h₂]

end JointEntropy.Cov
