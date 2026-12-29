import Conjectures.JointEntropy.MixedWignerPosition
import Conjectures.JointEntropy.EntropyVacuum

/-!
# Diagonal moments and entropy of a nonnegative Wigner function

Transfer the first and second measured moments by Fubini. The phase-space
ceiling and comparison with the vacuum Gaussian then sandwich the entropy
integrand between two integrable functions, including at zeros.
-/

open MeasureTheory InnerProductSpace Filter Topology Real
noncomputable section
namespace JointEntropy.Quantum

variable {ρ : H →L[ℂ] H} {E : ℝ}

namespace Mixed

variable {W : ℝ × ℝ → ℝ} {g : ℝ → ℝ} {a : ℝ} {k : ℕ}

theorem joint_position (hw : ∀ z, 0 ≤ W z) (hi : Integrable W)
    (hl : posLaw W =ᵐ[volume] g) (hg : HasRaw g k a) :
    HasMoment (fun z => W z * z.1^k) a := by
  have hp (x) : 0 ≤ posLaw W x := integral_nonneg fun _ => hw _
  have ht : (fun x => posLaw W x * x^k) =ᵐ[volume] (fun x => g x * x^k) :=
    hl.mul EventuallyEq.rfl
  have hu := hg.1.congr ht.symm
  rw [Measure.volume_eq_prod] at hi
  have hj : Integrable (fun z => W z * z.1^k) (volume.prod volume) := by
    refine (integrable_prod_iff (f := fun z => W z * z.1^k)
      (hi.aestronglyMeasurable.mul (by fun_prop))).mpr ⟨?_, ?_⟩
    · filter_upwards [hi.prod_right_ae] with x hx using hx.mul_const (x^k)
    · simp only [norm_mul, Real.norm_of_nonneg (hw _), integral_mul_const]
      have hn := hu.norm
      simp only [norm_mul, Real.norm_of_nonneg (hp _)] at hn
      exact hn
  unfold HasMoment
  rw [Measure.volume_eq_prod, integral_prod _ hj]
  refine ⟨hj, ?_⟩
  simp only [integral_mul_const]
  exact (integral_congr_ae ht).trans hg.2

theorem joint_momentum (hw : ∀ z, 0 ≤ W z) (hi : Integrable W)
    (hl : momLaw W =ᵐ[volume] g) (hg : HasRaw g k a) :
    HasMoment (fun z => W z * z.2^k) a := by
  have hp (p) : 0 ≤ momLaw W p := integral_nonneg fun _ => hw _
  have ht : (fun p => momLaw W p * p^k) =ᵐ[volume] (fun p => g p * p^k) :=
    hl.mul EventuallyEq.rfl
  have hu := hg.1.congr ht.symm
  rw [Measure.volume_eq_prod] at hi
  have hj : Integrable (fun z => W z * z.2^k) (volume.prod volume) := by
    refine (integrable_prod_iff' (f := fun z => W z * z.2^k)
      (hi.aestronglyMeasurable.mul (by fun_prop))).mpr ⟨?_, ?_⟩
    · filter_upwards [hi.prod_left_ae] with p hp using hp.mul_const (p^k)
    · simp only [norm_mul, Real.norm_of_nonneg (hw _), integral_mul_const]
      have hn := hu.norm
      simp only [norm_mul, Real.norm_of_nonneg (hp _)] at hn
      exact hn
  unfold HasMoment
  rw [Measure.volume_eq_prod, integral_prod_symm _ hj]
  refine ⟨hj, ?_⟩
  simp only [integral_mul_const]
  exact (integral_congr_ae ht).trans hg.2

end Mixed

open Mixed

namespace IsDensity

theorem wigner_position_moments (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hw : ∀ z, 0 ≤ wigner ρ z) :
    HasMoment (fun z => wigner ρ z * z.1) (mean ρ Fock.X) ∧
    HasMoment (fun z => wigner ρ z * z.1^2) (moment ρ Fock.X Fock.X).re := by
  have hi := (h.wigner_mass he hw).1
  have hl := h.wigner_position he hw
  have hm := h.position_moments he
  exact ⟨by simpa only [pow_one] using joint_position hw hi hl hm.1,
    joint_position hw hi hl hm.2⟩

theorem wigner_momentum_moments (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hw : ∀ z, 0 ≤ wigner ρ z) :
    HasMoment (fun z => wigner ρ z * z.2) (mean ρ Fock.P) ∧
    HasMoment (fun z => wigner ρ z * z.2^2) (moment ρ Fock.P Fock.P).re := by
  have hi := (h.wigner_mass he hw).1
  have hl := h.wigner_momentum he
  have hm := h.momentum_moments he
  exact ⟨by simpa only [pow_one] using joint_momentum hw hi hl hm.1,
    joint_momentum hw hi hl hm.2⟩

theorem wigner_radius (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hw : ∀ z, 0 ≤ wigner ρ z) :
    HasMoment (fun z => wigner ρ z * (z.1^2 + z.2^2)) (2*E+1) := by
  rw [← h.columns_expansion.quadrature_energy he]
  exact (((h.wigner_position_moments he hw).2).add
    (h.wigner_momentum_moments he hw).2).congr fun z => (mul_add _ _ _).symm

theorem wigner_energy (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hw : ∀ z, 0 ≤ wigner ρ z) :
    HasMoment (fun z => wigner ρ z * ((z.1^2 + z.2^2 - 1)/2)) E := by
  have ht := ((h.wigner_radius he hw).sub (h.wigner_mass he hw)).const_mul (1/2)
  rw [show 1/2 * (2*E+1-1) = E by ring] at ht
  exact ht.congr fun z => by ring

/-- Joint entropy exists as an absolutely convergent integral. The
bounds follow from the parity ceiling and the vacuum cross entropy. -/
theorem wigner_entropy (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hw : ∀ z, 0 ≤ wigner ρ z) :
    EntropyIntegrable (wigner ρ) ∧ log π ≤ entropy (wigner ρ) ∧
      entropy (wigner ρ) ≤ vacEntropy + 2*E := by
  have hm := h.wigner_mass he hw
  have hc := cross_gauss hm (h.wigner_radius he hw)
  have hg : HasMoment gauss 1 := ⟨gauss_integrable, gauss_integral⟩
  have hu := hc.add (hg.sub hm)
  have hl := hm.const_mul (log π)
  have hlo (z) : log π * wigner ρ z ≤ -(wigner ρ z * log (wigner ρ z)) := by
    rcases (hw z).eq_or_lt with hz | hz
    · simp [← hz]
    have ha := h.wigner_bound z
    rw [abs_of_pos hz] at ha
    have ht := Real.log_le_log hz ha
    rw [one_div, Real.log_inv] at ht
    linarith only [mul_le_mul_of_nonneg_left ht hz.le]
  have hup (z) : -(wigner ρ z * log (wigner ρ z)) ≤
      -(wigner ρ z * log (gauss z)) + (gauss z - wigner ρ z) := by
    rcases (hw z).eq_or_lt with hz | hz
    · simpa only [← hz, zero_mul, neg_zero, sub_zero, zero_add] using (gauss_pos z).le
    exact gibbs_pointwise hz (gauss_pos z)
  have ha : AEStronglyMeasurable (fun z => -(wigner ρ z * log (wigner ρ z))) volume := by
    simpa only [Real.negMulLog_eq_neg] using
      Real.continuous_negMulLog.comp_aestronglyMeasurable hm.1.aestronglyMeasurable
  have hi : EntropyIntegrable (wigner ρ) := integrable_of_le_of_le ha
    (ae_of_all _ hlo) (ae_of_all _ hup) hl.1 hu.1
  refine ⟨hi, ?_, ?_⟩
  · rw [mul_one] at hl
    exact hl.2.ge.trans (integral_mono hl.1 hi hlo)
  · refine (integral_mono hi hu.1 hup).trans_eq (hu.2.trans ?_)
    unfold vacEntropy
    ring

end IsDensity


end JointEntropy.Quantum
