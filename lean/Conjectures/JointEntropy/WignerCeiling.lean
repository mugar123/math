import Conjectures.JointEntropy.MixedUncertainty
import Conjectures.JointEntropy.MixedWignerMoments
import Conjectures.JointEntropy.MetaNecessity

/-! The Gaussian entropy ceiling with the full centered determinant.
The triangular map has unit Jacobian. No restriction on the means is
needed and the Wigner law may have zeros. -/
open Real MeasureTheory
noncomputable section
namespace JointEntropy.Cov

def radialGaussian (s : ℝ) (z : ℝ × ℝ) :=
  exp (-s⁻¹ * (z.1^2+z.2^2))/(π*s)

theorem radial_mass {s : ℝ} (hs : 0 < s) : HasMoment (radialGaussian s) 1 := by
  let k := fun x : ℝ => exp (-s⁻¹*x^2)
  have hi : Integrable k := integrable_exp_neg_mul_sq (inv_pos.mpr hs)
  have eq : radialGaussian s = fun z => (k z.1 * k z.2)/(π*s) := by
    funext z
    rw [radialGaussian, mul_add, exp_add]
  unfold HasMoment
  rw [eq, Measure.volume_eq_prod]
  refine ⟨(hi.mul_prod hi).div_const _, ?_⟩
  rw [integral_div, integral_prod_mul k k, show (∫ x, k x) = √(π/s⁻¹) from
    integral_gaussian _, ← sq, sq_sqrt (by positivity), div_inv_eq_mul, div_self (by positivity)]

variable {X Y C a : ℝ} {f : ℝ × ℝ → ℝ}

lemma scaled_radius (h : Moments f 0 0 X Y C) (a b : ℝ) :
    HasMoment (fun z => f z * ((body a b z).1^2 + (body a b z).2^2))
      (a^2*X + (a⁻¹^2*Y + b^2*X - (2*a⁻¹*b)*C)) := by
  have hc := (h.xx.const_mul (a^2)).add (((h.pp.const_mul (a⁻¹^2)).add
    (h.xx.const_mul (b^2))).sub (h.xp.const_mul (2*a⁻¹*b)))
  exact hc.congr (by intro z; unfold body; ring)

lemma whiten {s : ℝ} (hx : 0 < X) (ha : 0 < a) (ha₂ : a^2 = s/X)
    (hs : s^2 = X*Y-C^2) :
    a^2*X + (a⁻¹^2*Y + (C/(a*X))^2*X - (2*a⁻¹*(C/(a*X)))*C) = 2*s := by
  have hv : a^2*X = s := by rw [ha₂, div_mul_cancel₀ _ hx.ne']
  field_simp
  nlinarith only [hs, congrArg (fun z : ℝ => z^2) hv, congrArg (fun z : ℝ => 2*s*z) hv]

theorem centered_ceiling (h : Moments f 0 0 X Y C) (hf : ∀ z, 0 ≤ f z)
    (hi : EntropyIntegrable f) (hx : 0 < X) (hd : 0 < X*Y-C^2) :
    entropy f ≤ vacEntropy + log (2*√(X*Y-C^2)) := by
  let s := √(X*Y-C^2)
  have hs : 0 < s := sqrt_pos_of_pos hd
  let a := √(s/X)
  have ha : 0 < a := sqrt_pos_of_pos (by positivity)
  let b := C/(a*X)
  have hq := scaled_radius h a b
  have eq := whiten (s := s) hx ha (sq_sqrt (by positivity)) (sq_sqrt hd.le)
  rw [show a^2*X + (a⁻¹^2*Y+b^2*X-2*a⁻¹*b*C) = 2*s from eq] at hq
  let g := fun z => radialGaussian (2*s) (body a b z)
  have hg : HasMoment g 1 := body_moment ha b (radial_mass (by positivity))
  have hp (z) : 0 < g z := div_pos (exp_pos _) (by positivity)
  have hc : HasMoment (fun z => -(f z * log (g z))) (vacEntropy + log (2*s)) := by
    have hm := (h.mass.const_mul (log π + log (2*s))).add (hq.const_mul (2*s)⁻¹)
    rw [mul_one,inv_mul_cancel₀ (by positivity : 2*s ≠ 0),
      show log π + log (2*s) + 1 = vacEntropy + log (2*s) by rw [vacEntropy]; ring] at hm
    refine hm.congr ?_
    intro z
    unfold g radialGaussian
    rw [log_div (exp_pos _).ne' (by positivity), log_exp, log_mul pi_pos.ne' (by positivity)]
    ring
  have hu := hc.add (hg.sub h.mass)
  refine (integral_mono hi hu.1 ?_).trans_eq (hu.2.trans (by change _ = vacEntropy + log (2*s); ring))
  intro z
  rcases (hf z).eq_or_lt with hz | hz
  · simpa only [← hz,zero_mul,neg_zero,sub_zero,zero_add] using (hp z).le
  exact gibbs_pointwise hz (hp z)

lemma scale_moment {r : ℝ} (h : HasMoment f r) (ht : 0 < a) :
    HasMoment (fun z => (a^2)⁻¹*f (a⁻¹ • z)) r := by
  refine ⟨(h.1.comp_smul (inv_pos.mpr ht).ne').const_mul _, ?_⟩
  rw [integral_const_mul,
    Measure.integral_comp_smul_of_nonneg volume f a⁻¹ (hR := (inv_pos.mpr ht).le),
    h.2, smul_eq_mul, Module.finrank_prod, Module.finrank_self, inv_pow, inv_inv]
  exact inv_mul_cancel_left₀ (by positivity) _

lemma scale_value (_ht : 0 < a) (z : ℝ × ℝ) :
    radialGaussian (a^2) z = (a^2)⁻¹ * gauss (a⁻¹ • z) := by
  unfold radialGaussian gauss
  simp only [Prod.smul_fst, Prod.smul_snd, smul_eq_mul, mul_pow, inv_pow, neg_mul, mul_add]
  ring

lemma radial_moments_sq (ht : 0 < a) :
    Moments (radialGaussian (a^2)) 0 0 (a^2/2) (a^2/2) 0 := by
  have h : Moments gauss 0 0 (1/2) (1/2) 0 := by
    rw [← seed_zero, show (1:ℝ)/2 = 1/2+3*0 by ring]
    exact ⟨seedW_mass 0,seedW_x 0,seedW_p 0,seedW_xx 0,seedW_pp 0,seedW_xp 0⟩
  refine ⟨radial_mass (by positivity), ?_, ?_, ?_, ?_, ?_⟩
  · have hh := (scale_moment h.pos ht).const_mul a
    rw [mul_zero] at hh
    exact hh.congr (by intro z; rw [scale_value ht, Prod.smul_fst, smul_eq_mul]; field_simp)
  · have hh := (scale_moment h.mom ht).const_mul a
    rw [mul_zero] at hh
    exact hh.congr (by intro z; rw [scale_value ht, Prod.smul_snd, smul_eq_mul]; field_simp)
  · have hh := (scale_moment h.xx ht).const_mul (a^2)
    rw [mul_one_div] at hh
    exact hh.congr (by intro z; rw [scale_value ht, Prod.smul_fst, smul_eq_mul]; field_simp)
  · have hh := (scale_moment h.pp ht).const_mul (a^2)
    rw [mul_one_div] at hh
    exact hh.congr (by intro z; rw [scale_value ht, Prod.smul_snd, smul_eq_mul]; field_simp)
  · have hh := (scale_moment h.xp ht).const_mul (a^2)
    rw [mul_zero] at hh
    exact hh.congr (by intro z; simp only [scale_value ht, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]; field_simp)

lemma radial_entropy {s : ℝ} (hs : 0 < s) :
    EntropyIntegrable (radialGaussian s) ∧
    entropy (radialGaussian s) = vacEntropy + log s := by
  have hm := radial_moments_sq (sqrt_pos_of_pos hs)
  rw [sq_sqrt hs.le] at hm
  have hc := (hm.mass.const_mul (log π + log s)).add ((hm.xx.add hm.pp).const_mul s⁻¹)
  rw [mul_one, add_halves, inv_mul_cancel₀ hs.ne',
    show log π + log s + 1 = vacEntropy + log s by rw [vacEntropy]; ring] at hc
  refine HasMoment.congr hc ?_
  intro z
  unfold radialGaussian
  rw [log_div (exp_pos _).ne' (by positivity), log_exp, log_mul pi_pos.ne' hs.ne']
  ring

/-- A centered Gaussian with prescribed positive definite covariance
attains the determinant ceiling. This is a classical entropy comparison. -/
theorem matched_gaussian (hx : 0 < X) (hd : 0 < X*Y-C^2) :
    ∃ (a b : ℝ), 0 < a ∧
      let g := fun z => radialGaussian (2*√(X*Y-C^2)) (body a b z)
      Moments g 0 0 X Y C ∧ EntropyIntegrable g ∧
      entropy g = vacEntropy + log (2*√(X*Y-C^2)) := by
  let s := √(X*Y-C^2)
  let a := √(s/X)
  let b := C/(a*X)
  have hs : 0 < s := sqrt_pos_of_pos hd
  have he : s^2 = X*Y-C^2 := sq_sqrt hd.le
  have ha : 0 < a := sqrt_pos_of_pos (by positivity)
  have hc : a^2*X = s := by
    unfold a
    rw [sq_sqrt (by positivity), div_mul_cancel₀ _ hx.ne']
  have ht : 0 < 2*s := by positivity
  have hm := radial_moments_sq (sqrt_pos_of_pos ht)
  rw [sq_sqrt ht.le, mul_div_cancel_left₀ _ (by norm_num : (2:ℝ) ≠ 0)] at hm
  refine ⟨a,b,ha,?_,(body_entropy ha b (radial_entropy ht).1).1,
    (body_entropy ha b (radial_entropy ht).1).2.trans (radial_entropy ht).2⟩
  have h₁ : s*sx a = X := by rw [sx, inv_pow, ← hc]; field_simp
  have h₂ : s*sc a b = C := by rw [sc, ← hc]; unfold b; field_simp
  have h₃ : s*sy a b = Y := by
    rw [sy, ← hc]
    unfold b
    field_simp
    rw [← hc] at he
    linarith only [he]
  have h := hm.transform ha b
  rwa [h₁,h₂,h₃] at h

end JointEntropy.Cov

namespace JointEntropy.Quantum
open Mixed

theorem IsDensity.wigner_gaussian_ceiling {ρ : H →L[ℂ] H} {E : ℝ}
    (hd : IsDensity ρ) (he : HasEnergy ρ E) (hw : ∀ z, 0 ≤ wigner ρ z) :
    entropy (wigner ρ) ≤ vacEntropy + log (2*√(covEntry ρ Fock.X Fock.X *
      covEntry ρ Fock.P Fock.P - covEntry ρ Fock.X Fock.P ^ 2)) := by
  have hi := (hd.wigner_entropy he hw).1
  have hm := (hd.wigner_moments he hw).center
  have hx := (hd.variance_pos he).1
  have hΔ := lt_of_lt_of_le (by norm_num : (0:ℝ) < 1/4) (hd.determinant_bound he)
  simp only [covEntry, ← sq] at hx hΔ ⊢
  have hh := Cov.centered_ceiling hm (fun z => hw _)
    (integrable_shift hi _) hx hΔ
  rwa [entropy_shift] at hh

end JointEntropy.Quantum
