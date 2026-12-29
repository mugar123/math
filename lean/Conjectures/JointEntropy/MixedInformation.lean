import Conjectures.JointEntropy.MixedWignerMoments
import Conjectures.JointEntropy.MixedEntropy

/-!
# Mutual information of a nonnegative Wigner density

We use the integral of the log likelihood ratio of the joint density
to the product of its marginals. Marginals can vanish. Testing against
the indicator of their zero sets shows that the joint density vanishes
almost everywhere on the exceptional fibers.
-/

open Real MeasureTheory Measure Filter
noncomputable section
namespace JointEntropy

def marginalProduct (w : ℝ × ℝ → ℝ) (z : ℝ × ℝ) : ℝ :=
  posLaw w z.1 * momLaw w z.2

def informationIntegrand (w : ℝ × ℝ → ℝ) (z : ℝ × ℝ) : ℝ :=
  w z * log (w z / marginalProduct w z)

/-- Classical mutual information in nats. -/
def mutualInformation (w : ℝ × ℝ → ℝ) : ℝ := ∫ z, informationIntegrand w z

namespace Information

variable {w : ℝ × ℝ → ℝ}

theorem product_mass (hm : HasMoment w 1) : HasMoment (marginalProduct w) 1 := by
  obtain ⟨hi, ha⟩ := hm
  rw [volume_eq_prod] at hi ha
  unfold HasMoment marginalProduct
  rw [volume_eq_prod]
  refine ⟨hi.integral_prod_left.mul_prod hi.integral_prod_right, ?_⟩
  rw [integral_prod_mul, show (∫ x, posLaw w x) = 1 from (integral_prod _ hi).symm.trans ha,
    show (∫ p, momLaw w p) = 1 from (integral_prod_symm _ hi).symm.trans ha, one_mul]

theorem product_nonneg (hw : ∀ z, 0 ≤ w z) (z : ℝ × ℝ) : 0 ≤ marginalProduct w z :=
  mul_nonneg (integral_nonneg (fun _ => hw _)) (integral_nonneg (fun _ => hw _))

private theorem lift_left (hw : ∀ z, 0 ≤ w z) (hi : Integrable w)
    (F : ℝ → ℝ) (hf : Measurable F)
    (he : Integrable (fun x => posLaw w x * F (posLaw w x))) :
    HasMoment (fun z => w z * F (posLaw w z.1)) (∫ x, posLaw w x * F (posLaw w x)) := by
  rw [volume_eq_prod] at hi
  have hx : Integrable (posLaw w) := hi.integral_prod_left
  have hl := (hf.comp_aemeasurable hx.aemeasurable).aestronglyMeasurable
  have hc : Integrable (fun z => w z * F (posLaw w z.1)) (volume.prod volume) := by
    refine (integrable_prod_iff (f := fun z => w z * F (posLaw w z.1))
      (hi.aestronglyMeasurable.mul hl.comp_fst)).mpr ?_
    constructor
    · filter_upwards [hi.prod_right_ae] with x h using h.mul_const (F (posLaw w x))
    · refine he.norm.congr (ae_of_all _ fun x => ?_)
      have hp : 0 ≤ posLaw w x := integral_nonneg (fun p => hw (x,p))
      simp only [norm_mul, Real.norm_of_nonneg hp, Real.norm_of_nonneg (hw _),
        integral_mul_const]
      rfl
  unfold HasMoment
  rw [volume_eq_prod, integral_prod _ hc]
  exact ⟨hc, by simp only [integral_mul_const, posLaw]⟩

private theorem lift_right (hw : ∀ z, 0 ≤ w z) (hi : Integrable w)
    (F : ℝ → ℝ) (hf : Measurable F)
    (he : Integrable (fun p => momLaw w p * F (momLaw w p))) :
    HasMoment (fun z => w z * F (momLaw w z.2)) (∫ p, momLaw w p * F (momLaw w p)) := by
  have hs : Integrable (fun z : ℝ × ℝ => w z.swap) := by
    rw [volume_eq_prod] at hi ⊢
    exact hi.swap
  obtain ⟨h₁, h₂⟩ := lift_left (fun z => hw z.swap) hs F hf he
  rw [volume_eq_prod] at h₁ h₂
  unfold HasMoment
  rw [volume_eq_prod]
  exact ⟨h₁.swap, (integral_prod_swap _).trans h₂⟩

private def atZero (x : ℝ) : ℝ := if x = 0 then 1 else 0

private theorem measurable_atZero : Measurable atZero :=
  Measurable.ite (measurableSet_singleton 0) measurable_const measurable_const

private theorem atZero_cancel (g : ℝ → ℝ) : (fun x => g x * atZero (g x)) = fun _ => 0 := by
  funext x
  by_cases hx : g x = 0 <;> simp [atZero,hx]

/-- Joint probability never charges the zeros of the product law.
This permits both densities to have zeros. -/
theorem product_support (hw : ∀ z, 0 ≤ w z) (hi : Integrable w) :
    ∀ᵐ z, w z ≠ 0 → marginalProduct w z ≠ 0 := by
  have hx := lift_left hw hi atZero measurable_atZero (by rw [atZero_cancel]; exact integrable_zero _ _ _)
  have hp := lift_right hw hi atZero measurable_atZero (by rw [atZero_cancel]; exact integrable_zero _ _ _)
  rw [atZero_cancel (posLaw w), integral_zero] at hx
  rw [atZero_cancel (momLaw w), integral_zero] at hp
  have hn (z) (x : ℝ) : 0 ≤ w z * atZero x :=
    mul_nonneg (hw z) (by unfold atZero; split <;> norm_num)
  have h₁ := (integral_eq_zero_iff_of_nonneg (fun z => hn z _) hx.1).mp hx.2
  have h₂ := (integral_eq_zero_iff_of_nonneg (fun z => hn z _) hp.1).mp hp.2
  filter_upwards [h₁,h₂] with z h₁ h₂ hz
  refine mul_ne_zero (fun hx => hz ?_) (fun hp => hz ?_)
  · simpa only [atZero, hx, ite_true, mul_one, Pi.zero_apply] using h₁
  · simpa only [atZero, hp, ite_true, mul_one, Pi.zero_apply] using h₂

private theorem log_lifts (hw : ∀ z, 0 ≤ w z) (hi : Integrable w)
    (hx : EntropyIntegrable (posLaw w)) (hp : EntropyIntegrable (momLaw w)) :
    HasMoment (fun z => -(w z * log (posLaw w z.1))) (entropy (posLaw w)) ∧
    HasMoment (fun z => -(w z * log (momLaw w z.2))) (entropy (momLaw w)) := by
  have ax := lift_left hw hi (fun x => -log x) Real.measurable_log.neg
    (by simpa only [mul_neg] using hx)
  have ap := lift_right hw hi (fun x => -log x) Real.measurable_log.neg
    (by simpa only [mul_neg] using hp)
  simpa only [mul_neg, entropy] using And.intro ax ap

theorem integral (hw : ∀ z, 0 ≤ w z) (hi : Integrable w) (he : EntropyIntegrable w)
    (hx : EntropyIntegrable (posLaw w)) (hp : EntropyIntegrable (momLaw w)) :
    HasMoment (informationIntegrand w)
      (entropy (posLaw w) + entropy (momLaw w) - entropy w) := by
  obtain ⟨h₁,h₂⟩ := log_lifts hw hi hx hp
  have hj : HasMoment (fun z => -(w z * log (w z))) (entropy w) := ⟨he,rfl⟩
  have hs := (h₁.add h₂).sub hj
  have hae : informationIntegrand w =ᵐ[volume]
      (fun z => -(w z * log (posLaw w z.1)) + -(w z * log (momLaw w z.2)) -
        -(w z * log (w z))) := by
    filter_upwards [product_support hw hi] with z hz
    by_cases hwz : w z = 0
    · simp [informationIntegrand, hwz]
    have hn := hz hwz
    have hm := mul_ne_zero_iff.mp hn
    rw [informationIntegrand, log_div hwz hn, marginalProduct, log_mul hm.1 hm.2]
    ring
  exact ⟨hs.1.congr hae.symm, (integral_congr_ae hae).trans hs.2⟩

theorem nonneg (hw : ∀ z, 0 ≤ w z) (hm : HasMoment w 1)
    (hi : Integrable (informationIntegrand w)) : 0 ≤ mutualInformation w := by
  have hu := hm.sub (product_mass hm)
  rw [sub_self] at hu
  refine hu.2.ge.trans (integral_mono_ae hu.1 hi ?_)
  filter_upwards [product_support hw hm.1] with z hz
  rcases (hw z).eq_or_lt with h | h
  · simpa only [informationIntegrand, ← h, zero_sub, zero_mul, neg_nonpos] using product_nonneg hw z
  have hg := lt_of_le_of_ne (product_nonneg hw z) (hz h.ne').symm
  rw [informationIntegrand, log_div h.ne' hg.ne']
  linarith only [gibbs_pointwise h hg]

theorem entropy_identity (hw : ∀ z, 0 ≤ w z) (hi : Integrable w) (he : EntropyIntegrable w)
    (hx : EntropyIntegrable (posLaw w)) (hp : EntropyIntegrable (momLaw w)) :
    entropy (posLaw w) + entropy (momLaw w) = entropy w + mutualInformation w := by
  rw [mutualInformation, (integral hw hi he hx hp).2]
  ring

end Information






namespace Quantum.IsDensity
open Mixed

variable {ρ : H →L[ℂ] H} {E : ℝ}

private theorem entropy_transfer {f g : ℝ → ℝ} (hf : EntropyIntegrable g)
    (h : f =ᵐ[volume] g) : EntropyIntegrable f ∧ entropy f = entropy g := by
  have he : (fun x => -(f x * log (f x))) =ᵐ[volume] fun x => -(g x * log (g x)) := by
    filter_upwards [h] with x hx
    rw [hx]
  exact ⟨hf.congr he.symm, integral_congr_ae he⟩

theorem wigner_information (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hw : ∀ z, 0 ≤ wigner ρ z) :
    Integrable (informationIntegrand (wigner ρ)) ∧ 0 ≤ mutualInformation (wigner ρ) ∧
    entropy (born ρ positionRep) + entropy (born ρ momentumRep) =
      entropy (wigner ρ) + mutualInformation (wigner ρ) := by
  obtain ⟨hm,hx,hp⟩ := h.wigner_laws he hw
  obtain ⟨ex,ep⟩ := h.finite_entropies he
  obtain ⟨ix,ax⟩ := entropy_transfer ex hx
  obtain ⟨ip,ap⟩ := entropy_transfer ep hp
  have hi := (h.wigner_entropy he hw).1
  have hg := (Information.integral hw hm.1 hi ix ip).1
  rw [← ax, ← ap]
  exact ⟨hg, Information.nonneg hw hm hg, Information.entropy_identity hw hm.1 hi ix ip⟩

/-- Independence of the representatives chosen for the two measured laws. -/
theorem wigner_information_born (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hw : ∀ z, 0 ≤ wigner ρ z) :
    HasMoment (fun z => wigner ρ z * log
      (wigner ρ z / (born ρ positionRep z.1 * born ρ momentumRep z.2)))
      (mutualInformation (wigner ρ)) := by
  obtain ⟨_,hx,hp⟩ := h.wigner_laws he hw
  have ha : informationIntegrand (wigner ρ) =ᵐ[volume] (fun z => wigner ρ z *
      log (wigner ρ z / (born ρ positionRep z.1 * born ρ momentumRep z.2))) := by
    rw [volume_eq_prod]
    filter_upwards [quasiMeasurePreserving_fst.ae hx, quasiMeasurePreserving_snd.ae hp]
      with z h₁ h₂
    rw [informationIntegrand, marginalProduct, h₁, h₂]
  exact ⟨(h.wigner_information he hw).1.congr ha, integral_congr_ae ha.symm⟩

theorem wigner_deficit_identity (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hw : ∀ z, 0 ≤ wigner ρ z) :
    marginalDeficit (wigner ρ) =
      wignerDeficit (wigner ρ) + correction (wigner ρ) - mutualInformation (wigner ρ) := by
  obtain ⟨_,hx,hp⟩ := h.wigner_laws he hw
  obtain ⟨ex,ep⟩ := h.finite_entropies he
  rw [marginalDeficit, wignerDeficit, (entropy_transfer ex hx).2, (entropy_transfer ep hp).2]
  linarith only [(h.wigner_information he hw).2.2]

end Quantum.IsDensity





end JointEntropy
