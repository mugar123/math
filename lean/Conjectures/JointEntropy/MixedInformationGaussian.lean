import Conjectures.JointEntropy.MixedInformation
import Conjectures.JointEntropy.WignerCeiling

/-!
# Mutual information of the matching classical Gaussian

The correlated Gaussian has the prescribed covariance and the entropy
of the comparison law from the determinant ceiling. Completing the square
also identifies both one-dimensional marginals and their entropies.
-/

open Real MeasureTheory
noncomputable section
namespace JointEntropy.Cov
open Quantum

/-- Centered Gaussian of variance X. -/
def lineGaussian (X x : ℝ) := exp (-(2*X)⁻¹*x^2) / √(π*(2*X))

/-- The classical Gaussian with centered covariance entries X, Y, C. -/
def pairGaussian (X Y C : ℝ) (z : ℝ × ℝ) :=
  exp (-(2*(X*Y-C^2))⁻¹ * (Y*z.1^2 + X*z.2^2 - 2*C*z.1*z.2)) /
    (π*(2*√(X*Y-C^2)))

variable {X Y C : ℝ}

theorem lineGaussian_integrable (hx : 0 < X) : Integrable (lineGaussian X) :=
  (integrable_exp_neg_mul_sq (by positivity : 0 < (2*X)⁻¹)).div_const _

theorem lineGaussian_mass (hx : 0 < X) : (∫ x, lineGaussian X x) = 1 := by
  unfold lineGaussian
  rw [integral_div, integral_gaussian, div_inv_eq_mul, div_self (by positivity)]

theorem pairGaussian_pos (hd : 0 < X*Y-C^2) (z : ℝ × ℝ) :
    0 < pairGaussian X Y C z :=
  div_pos (exp_pos _) (by positivity)

theorem pairGaussian_factor (hx : 0 < X) (hd : 0 < X*Y-C^2) (x p : ℝ) :
    pairGaussian X Y C (x,p) = lineGaussian X x *
      lineGaussian ((X*Y-C^2)/X) (p-C/X*x) := by
  have hn : √(π*(2*X)) * √(π*(2*((X*Y-C^2)/X))) = π*(2*√(X*Y-C^2)) := by
    apply (sq_eq_sq₀ (by positivity) (by positivity)).mp
    rw [mul_pow, sq_sqrt (by positivity), sq_sqrt (by positivity), mul_pow, mul_pow, sq_sqrt hd.le]
    field_simp
  have he : -(2*(X*Y-C^2))⁻¹ * (Y*x^2 + X*p^2 - 2*C*x*p) =
      -(2*X)⁻¹*x^2 + -(2*((X*Y-C^2)/X))⁻¹*(p-C/X*x)^2 := by
    field_simp
    ring
  rw [lineGaussian, lineGaussian, div_mul_div_comm, hn, ← exp_add, ← he]
  rfl

theorem pairGaussian_posLaw (hx : 0 < X) (hd : 0 < X*Y-C^2) :
    posLaw (pairGaussian X Y C) = lineGaussian X := by
  funext x
  simp_rw [posLaw, pairGaussian_factor hx hd]
  rw [integral_const_mul, integral_sub_right_eq_self, lineGaussian_mass (div_pos hd hx), mul_one]

theorem pairGaussian_swap (X Y C x p : ℝ) :
    pairGaussian X Y C (x,p) = pairGaussian Y X C (p,x) := by
  simp only [pairGaussian, mul_comm Y X, add_comm (X*p^2), mul_right_comm (2*C) p x]

theorem pairGaussian_momLaw (hy : 0 < Y) (hd : 0 < X*Y-C^2) :
    momLaw (pairGaussian X Y C) = lineGaussian Y := by
  have hd' : 0 < Y*X-C^2 := by rwa [mul_comm Y X]
  rw [← pairGaussian_posLaw hy hd']
  funext p
  apply integral_congr_ae
  exact ae_of_all _ fun x => pairGaussian_swap X Y C x p

/-- Identify the explicit Gaussian with the triangular image used for
the Gaussian determinant ceiling. -/
theorem pairGaussian_data (hx : 0 < X) (hd : 0 < X*Y-C^2) :
    Moments (pairGaussian X Y C) 0 0 X Y C ∧ EntropyIntegrable (pairGaussian X Y C) ∧
    entropy (pairGaussian X Y C) = vacEntropy + log (2*√(X*Y-C^2)) := by
  obtain ⟨a,b,ha,hm,hi,he⟩ := matched_gaussian hx hd
  let s := √(X*Y-C^2)
  have hs : 0 < s := sqrt_pos_of_pos hd
  have ht : 0 < 2*s := by positivity
  have hr := radial_moments_sq (sqrt_pos_of_pos ht)
  rw [sq_sqrt ht.le, mul_div_cancel_left₀ _ (by norm_num : (2:ℝ) ≠ 0)] at hr
  have hh := hr.transform ha b
  have hX : X = s*sx a := hm.xx.2.symm.trans hh.xx.2
  have hY : Y = s*sy a b := hm.pp.2.symm.trans hh.pp.2
  have hC : C = s*sc a b := hm.xp.2.symm.trans hh.xp.2
  have hsq : s^2 = X*Y-C^2 := sq_sqrt hd.le
  have hf : pairGaussian X Y C = fun z => radialGaussian (2*s) (body a b z) := by
    funext z
    have hu : -(2*(X*Y-C^2))⁻¹ * (Y*z.1^2 + X*z.2^2 - 2*C*z.1*z.2) =
        -(2*s)⁻¹ * ((a*z.1)^2 + (a⁻¹*z.2-b*z.1)^2) := by
      rw [← hsq, hX, hY, hC, sx, sy, sc]
      field_simp
      ring
    rw [pairGaussian, hu]
    rfl
  rw [hf]
  exact ⟨hm,hi,he⟩

theorem lineGaussian_entropy (hx : 0 < X) (h₂ : HasRaw (lineGaussian X) 2 X) :
    EntropyIntegrable (lineGaussian X) ∧
    entropy (lineGaussian X) = (vacEntropy + log (2*X))/2 := by
  have hi := lineGaussian_integrable hx
  have he : (fun x => -(lineGaussian X x * log (lineGaussian X x))) =
      fun x => (lineGaussian X x * x^2) * (2*X)⁻¹ +
        lineGaussian X x * ((log π + log (2*X))/2) := by
    funext x
    unfold lineGaussian
    rw [log_div (exp_pos _).ne' (by positivity), log_exp, log_sqrt (by positivity),
      log_mul pi_pos.ne' (by positivity)]
    ring
  unfold EntropyIntegrable entropy
  rw [he]
  refine ⟨(h₂.1.mul_const _).add (hi.mul_const _), ?_⟩
  rw [integral_add (h₂.1.mul_const _) (hi.mul_const _), integral_mul_const, integral_mul_const,
    lineGaussian_mass hx, show (∫ x, lineGaussian X x * x^2) = X from h₂.2, vacEntropy]
  field_simp
  ring

theorem pairGaussian_marginal_entropies (hx : 0 < X) (hy : 0 < Y) (hd : 0 < X*Y-C^2) :
    EntropyIntegrable (posLaw (pairGaussian X Y C)) ∧
    EntropyIntegrable (momLaw (pairGaussian X Y C)) ∧
    entropy (posLaw (pairGaussian X Y C)) = (vacEntropy + log (2*X))/2 ∧
    entropy (momLaw (pairGaussian X Y C)) = (vacEntropy + log (2*Y))/2 := by
  have hm := (pairGaussian_data hx hd).1
  have hx₂ := raw_position hm.xx
  have hy₂ := raw_momentum hm.pp
  rw [pairGaussian_posLaw hx hd] at hx₂ ⊢
  rw [pairGaussian_momLaw hy hd] at hy₂ ⊢
  obtain ⟨ix,ex⟩ := lineGaussian_entropy hx hx₂
  obtain ⟨iy,ey⟩ := lineGaussian_entropy hy hy₂
  exact ⟨ix,iy,ex,ey⟩

theorem pairGaussian_information (hx : 0 < X) (hy : 0 < Y) (hd : 0 < X*Y-C^2) :
    Integrable (informationIntegrand (pairGaussian X Y C)) ∧
    mutualInformation (pairGaussian X Y C) = information X Y C := by
  obtain ⟨hm,hi,he⟩ := pairGaussian_data hx hd
  obtain ⟨ix,iy,ex,ey⟩ := pairGaussian_marginal_entropies hx hy hd
  have ht := Information.integral (fun z => (pairGaussian_pos hd z).le) hm.mass.1 hi ix iy
  refine ⟨ht.1, ht.2.trans ?_⟩
  rw [ex,ey,he,information,log_mul (by norm_num : (2:ℝ) ≠ 0) hx.ne',
    log_mul (by norm_num : (2:ℝ) ≠ 0) hy.ne',
    log_mul (by norm_num : (2:ℝ) ≠ 0) (sqrt_pos_of_pos hd).ne', log_sqrt hd.le,
    log_div (mul_pos hx hy).ne' hd.ne', log_mul hx.ne' hy.ne']
  ring







end JointEntropy.Cov
