import Conjectures.JointEntropy.MixedRaw
import Conjectures.JointEntropy.CovMatrix

/-!
# Schrödinger–Robertson for arbitrary finite-energy density operators

In every expansion of the density, the centered position and momentum
vectors have a common complex pairing. Completing the square gives the
determinant excess as a sum of squared errors. This also describes
equality, column by column, with a single complex coefficient.
-/

open InnerProductSpace Real
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.Quantum
open Fock (Factor X)

variable {ρ : H →L[ℂ] H} {E : ℝ} {A B : H → H}

namespace Mixed

/-- Subtract the mean in the given state from a quadrature. -/
def centered (ρ : H →L[ℂ] H) (A : H → H) (f : H) : H :=
  A f - (mean ρ A : ℂ) • f

/-- The complex centered pairing retains the commutator contribution. -/
def centeredMoment (ρ : H →L[ℂ] H) (A B : H → H) : ℂ :=
  moment ρ A B - ↑(mean ρ A * mean ρ B)

theorem centeredMoment_re (ρ : H →L[ℂ] H) (A B : H → H) :
    (centeredMoment ρ A B).re = covEntry ρ A B := by
  rw [centeredMoment, Complex.sub_re, Complex.ofReal_re, covEntry]

theorem centeredMoment_im (ρ : H →L[ℂ] H) (A B : H → H) :
    (centeredMoment ρ A B).im = (moment ρ A B).im := by
  rw [centeredMoment, Complex.sub_im, Complex.ofReal_im, sub_zero]

end Mixed

open Mixed

namespace IsExpansion

variable {ι : Type} {u : ι → H}

theorem complex_mean (h : IsExpansion ρ u) (he : HasEnergy ρ E) (hA : Factor A) :
    HasSum (fun i => ⟪u i, A (u i)⟫_ℂ) (mean ρ A : ℂ) := by
  refine (Complex.hasSum_ofReal.mpr (h.real_moment he .identity hA)).congr_fun ?_
  intro i
  have hi := (h.hasEnergy_iff.mp he).1 i
  exact (Complex.conj_eq_iff_re.mp
    ((inner_conj_symm (A (u i)) (u i)).trans (hA.symmetric hi hi).symm)).symm

/-- Centering a pair of quadratures subtracts the product of their
means, leaving the imaginary part unchanged. -/
theorem centered_inner (h : IsExpansion ρ u) (he : HasEnergy ρ E)
    (hA : Factor A) (hB : Factor B) :
    HasSum (fun i => ⟪centered ρ A (u i), centered ρ B (u i)⟫_ℂ)
      (centeredMoment ρ A B) := by
  have h₁ := (h.moment_sums he hA hB).2
  have h₂ := (h.complex_mean he hA).mul_left (mean ρ B : ℂ)
  have h₃ := (h.complex_mean he hB).mul_left (mean ρ A : ℂ)
  have h₄ := (Complex.hasSum_ofReal.mpr h.mass).mul_left
    ((mean ρ A : ℂ) * (mean ρ B : ℂ))
  have hs := ((h₁.sub h₂).sub h₃).add h₄
  rw [Complex.ofReal_one, mul_one, sub_add_cancel, mul_comm (mean ρ B : ℂ),
    ← Complex.ofReal_mul] at hs
  refine hs.congr_fun fun i => ?_
  have hi := (h.hasEnergy_iff.mp he).1 i
  simp only [centered, inner_sub_left, inner_sub_right, inner_smul_left, inner_smul_right,
    Complex.conj_ofReal, inner_self_eq_norm_sq_to_K, RCLike.ofReal_eq_complex_ofReal,
    Complex.ofReal_pow, Complex.ofReal_mul, hA.symmetric hi hi]
  ring

theorem variance_sum (h : IsExpansion ρ u) (he : HasEnergy ρ E) (hA : Factor A) :
    HasSum (fun i => ‖centered ρ A (u i)‖ ^ 2) (covEntry ρ A A) := by
  rw [← centeredMoment_re]
  exact (Complex.hasSum_re (h.centered_inner he hA hA)).congr_fun
    fun i => (inner_self_eq_norm_sq (𝕜 := ℂ) _).symm

theorem canonical_pair (h : IsExpansion ρ u) (he : HasEnergy ρ E) :
    centeredMoment ρ X Fock.P = (covEntry ρ X Fock.P : ℂ) + I / 2 := by
  apply Complex.ext
  · simp [centeredMoment_re]
  · rw [centeredMoment_im]
    norm_num
    linarith only [h.mixed_ccr he]

private theorem zero_of_sum_sq {v : ι → H} (hs : HasSum (fun i => ‖v i‖ ^ 2) 0)
    (i : ι) : v i = 0 :=
  norm_eq_zero.mp (sq_eq_zero_iff.mp
    (le_antisymm (le_hasSum hs i (fun _ _ => sq_nonneg _)) (sq_nonneg _)))

theorem position_variance_pos (h : IsExpansion ρ u) (he : HasEnergy ρ E) :
    0 < covEntry ρ X X := by
  have hx := h.variance_sum he .position
  refine lt_of_le_of_ne (hx.nonneg (fun _ => sq_nonneg _)) fun h₀ => ?_
  rw [← h₀] at hx
  have hh : centeredMoment ρ X Fock.P = 0 :=
    (h.centered_inner he .position .momentum).unique
      (hasSum_zero.congr_fun fun i => by rw [zero_of_sum_sq hx i, inner_zero_left])
  have hi := congrArg Complex.im hh
  rw [centeredMoment_im, Complex.zero_im] at hi
  linarith only [h.mixed_ccr he, hi]

theorem square_sum (h : IsExpansion ρ u) (he : HasEnergy ρ E) (z : ℂ) :
    HasSum (fun i => ‖z • centered ρ X (u i) - centered ρ Fock.P (u i)‖ ^ 2)
      (‖z‖ ^ 2 * covEntry ρ X X - 2 * (conj z * centeredMoment ρ X Fock.P).re +
        covEntry ρ Fock.P Fock.P) := by
  have hx := (h.variance_sum he .position).mul_left (‖z‖ ^ 2)
  have hc := (Complex.hasSum_re ((h.centered_inner he .position .momentum).mul_left
    (conj z))).mul_left 2
  refine ((hx.sub hc).add (h.variance_sum he .momentum)).congr_fun fun i => ?_
  rw [norm_sub_sq (𝕜 := ℂ), norm_smul, mul_pow, inner_smul_left, RCLike.re_to_complex]

private theorem complete_square {x y : ℝ} (hx : 0 < x) (b : ℂ) :
    ‖b / (x : ℂ)‖^2 * x - 2 * (conj (b / x) * b).re + y =
      (x * y - ‖b‖^2) / x := by
  rw [norm_div, Complex.norm_real, Real.norm_eq_abs, abs_of_pos hx, map_div₀,
    Complex.conj_ofReal, div_mul_eq_mul_div, ← Complex.normSq_eq_conj_mul_self,
    Complex.div_ofReal_re, Complex.ofReal_re, Complex.normSq_eq_norm_sq]
  field_simp
  ring

/-- Exact remainder in the determinant inequality, valid for each
expansion of the original state. -/
theorem uncertainty_sum (h : IsExpansion ρ u) (he : HasEnergy ρ E) :
    HasSum (fun i =>
        ‖(centeredMoment ρ X Fock.P / (covEntry ρ X X : ℂ)) • centered ρ X (u i) -
          centered ρ Fock.P (u i)‖ ^ 2)
      ((covEntry ρ X X * covEntry ρ Fock.P Fock.P - (covEntry ρ X Fock.P)^2 - 1/4) /
        covEntry ρ X X) := by
  have hx := h.position_variance_pos he
  have hs := h.square_sum he (centeredMoment ρ X Fock.P / (covEntry ρ X X : ℂ))
  have him : (centeredMoment ρ X Fock.P).im = 1/2 := by
    rw [centeredMoment_im]
    linarith only [h.mixed_ccr he]
  have hn : ‖centeredMoment ρ X Fock.P‖^2 = (covEntry ρ X Fock.P)^2 + 1/4 := by
    rw [Complex.sq_norm, Complex.normSq_apply, centeredMoment_re, him]
    ring
  rw [complete_square hx, hn, ← sub_sub] at hs
  exact hs

theorem determinant_bound (h : IsExpansion ρ u) (he : HasEnergy ρ E) :
    1/4 ≤ covEntry ρ X X * covEntry ρ Fock.P Fock.P - (covEntry ρ X Fock.P)^2 := by
  have hs := (h.uncertainty_sum he).nonneg (fun _ => sq_nonneg _)
  rw [le_div_iff₀ (h.position_variance_pos he), zero_mul, sub_nonneg] at hs
  exact hs

/-- The coefficient is fixed by the state and its imaginary part before
division by the variance is exactly one half. -/
theorem determinant_eq_iff (h : IsExpansion ρ u) (he : HasEnergy ρ E) :
    covEntry ρ X X * covEntry ρ Fock.P Fock.P - (covEntry ρ X Fock.P)^2 = 1/4 ↔
      ∀ i, centered ρ Fock.P (u i) = (((covEntry ρ X Fock.P : ℂ) + I / 2) /
        (covEntry ρ X X : ℂ)) • centered ρ X (u i) := by
  have hs := h.uncertainty_sum he
  rw [h.canonical_pair he] at hs
  constructor
  · intro hd i
    rw [hd, sub_self, zero_div] at hs
    exact (sub_eq_zero.mp (zero_of_sum_sq hs i)).symm
  · intro hv
    have ht := hs.unique (hasSum_zero.congr_fun fun i => by
      rw [hv i, sub_self, norm_zero, zero_pow (by decide : 2 ≠ 0)])
    exact sub_eq_zero.mp ((div_eq_zero_iff.mp ht).resolve_right (h.position_variance_pos he).ne')

end IsExpansion

namespace IsDensity

/-- Schrödinger–Robertson for the actual centered covariance of any
finite-energy state, without assumptions on its Wigner function. -/
theorem determinant_bound (h : IsDensity ρ) (he : HasEnergy ρ E) :
    1/4 ≤ covEntry ρ X X * covEntry ρ Fock.P Fock.P - (covEntry ρ X Fock.P)^2 :=
  h.columns_expansion.determinant_bound he

theorem variance_pos (h : IsDensity ρ) (he : HasEnergy ρ E) :
    0 < covEntry ρ X X ∧ 0 < covEntry ρ Fock.P Fock.P := by
  have hx := h.columns_expansion.position_variance_pos he
  refine ⟨hx, pos_of_mul_pos_right ?_ hx.le⟩
  linarith only [h.determinant_bound he, sq_nonneg (covEntry ρ X Fock.P)]

theorem covEntry_comm (h : IsDensity ρ) (he : HasEnergy ρ E) (hA : Factor A) (hB : Factor B) :
    covEntry ρ A B = covEntry ρ B A := by
  have hu := h.columns_expansion
  have hf := hu.real_moment he hA hB
  have hg := hu.real_moment he hB hA
  unfold covEntry
  rw [mul_comm (mean ρ A)]
  exact congrArg (· - mean ρ B * mean ρ A)
    (hf.unique (hg.congr_fun fun i => by rw [← inner_conj_symm, Complex.conj_re]))

theorem covariance_positive (h : IsDensity ρ) (he : HasEnergy ρ E)
    {a b : ℝ} (hab : a ≠ 0 ∨ b ≠ 0) :
    0 < covEntry ρ X X * a^2 + 2 * covEntry ρ X Fock.P * a * b +
      covEntry ρ Fock.P Fock.P * b^2 := by
  have hx := (h.variance_pos he).1
  by_cases hb : b = 0
  · have ha := hab.resolve_right (not_not.mpr hb)
    simpa [hb] using mul_pos hx (sq_pos_of_ne_zero ha)
  have hd : 0 < covEntry ρ X X * covEntry ρ Fock.P Fock.P - (covEntry ρ X Fock.P)^2 :=
    lt_of_lt_of_le (by norm_num) (h.determinant_bound he)
  apply pos_of_mul_pos_right _ hx.le
  linear_combination
    mul_pos hd (sq_pos_of_ne_zero hb) + sq_nonneg (covEntry ρ X X * a + covEntry ρ X Fock.P * b)

theorem small_pos (h : IsDensity ρ) (he : HasEnergy ρ E) :
    0 < Cov.small (covEntry ρ X X) (covEntry ρ Fock.P Fock.P) (covEntry ρ X Fock.P) :=
  Cov.small_pos (lt_of_lt_of_le (by norm_num) (h.determinant_bound he))

theorem covariance_trace_le (h : IsDensity ρ) (he : HasEnergy ρ E) :
    covEntry ρ X X + covEntry ρ Fock.P Fock.P ≤ 2 * (1/2 + E) := by
  rw [h.covariance_trace he]
  linarith only [sq_nonneg (mean ρ X), sq_nonneg (mean ρ Fock.P)]

end IsDensity

namespace Mixed

/-- The balanced coordinates have variance v, nonnegative cross term c
and energy bound S = 1/2 + E. -/
structure BalancedConstraints (v c S : ℝ) : Prop where
  c_nonneg : 0 ≤ c
  c_lt : c < v
  determinant : 1/4 ≤ v^2 - c^2
  cap : v ≤ S

namespace BalancedConstraints

variable {v c S T : ℝ}

theorem mono (q : BalancedConstraints v c S) (h : S ≤ T) : BalancedConstraints v c T :=
  { q with cap := q.cap.trans h }

theorem m_pos (q : BalancedConstraints v c S) : 0 < v - c := sub_pos.mpr q.c_lt

theorem m_le (q : BalancedConstraints v c S) : v - c ≤ v := sub_le_self _ q.c_nonneg

theorem v_min (q : BalancedConstraints v c S) : 1/2 ≤ v :=
  le_of_sq_le_sq (by linarith only [q.determinant, sq_nonneg c])
    (q.c_nonneg.trans q.c_lt.le)

theorem eigen_product (q : BalancedConstraints v c S) : 1/4 ≤ (v-c) * (v+c) :=
  q.determinant.trans_eq (by ring)

theorem cross_max (q : BalancedConstraints v c S) : c ≤ √(S^2 - 1/4) := by
  apply Real.le_sqrt_of_sq_le
  have hv : 0 ≤ v := q.c_nonneg.trans q.c_lt.le
  linarith only [q.determinant, pow_le_pow_left₀ hv q.cap 2]

/-- Physical range of the smaller eigenvalue at the given energy cap. -/
theorem m_range (q : BalancedConstraints v c S) :
    S - √(S^2 - 1/4) ≤ v - c ∧ v - c ≤ S := by
  refine ⟨sub_le_comm.mpr (Real.le_sqrt_of_sq_le ?_), q.m_le.trans q.cap⟩
  have h := mul_nonneg q.m_pos.le (sub_nonneg.mpr q.cap)
  nlinarith only [h, q.determinant]

end BalancedConstraints
end Mixed

namespace IsDensity

theorem balanced_constraints (h : IsDensity ρ) (he : HasEnergy ρ E) :
    BalancedConstraints (√(covEntry ρ X X * covEntry ρ Fock.P Fock.P))
      |covEntry ρ X Fock.P| (1/2 + E) := by
  obtain ⟨hx, hp⟩ := h.variance_pos he
  refine ⟨abs_nonneg _, sub_pos.mp (h.small_pos he), ?_, ?_⟩
  · rw [Real.sq_sqrt (mul_pos hx hp).le, sq_abs]
    exact h.determinant_bound he
  · have ht := h.covariance_trace_le he
    refine le_trans (b := (covEntry ρ X X + covEntry ρ Fock.P Fock.P) / 2)
      (Real.sqrt_le_iff.mpr ⟨by positivity, ?_⟩) (by linarith only [ht])
    nlinarith only [sq_nonneg (covEntry ρ X X - covEntry ρ Fock.P Fock.P)]

theorem small_range (h : IsDensity ρ) (he : HasEnergy ρ E) {M : ℝ} (hM : E ≤ M) :
    1/2 + M - √((1/2 + M)^2 - 1/4) ≤
      Cov.small (covEntry ρ X X) (covEntry ρ Fock.P Fock.P) (covEntry ρ X Fock.P) ∧
    Cov.small (covEntry ρ X X) (covEntry ρ Fock.P Fock.P) (covEntry ρ X Fock.P) ≤ 1/2 + M :=
  ((h.balanced_constraints he).mono (add_le_add_right hM _)).m_range

/-- A reciprocal rescaling equalizes the diagonal entries. -/
theorem balanced_scale (h : IsDensity ρ) (he : HasEnergy ρ E) :
    ∃ a : ℝ, 0 < a ∧
      a^2 * covEntry ρ X X = √(covEntry ρ X X * covEntry ρ Fock.P Fock.P) ∧
      a⁻¹^2 * covEntry ρ Fock.P Fock.P = √(covEntry ρ X X * covEntry ρ Fock.P Fock.P) := by
  obtain ⟨hx, hp⟩ := h.variance_pos he
  let v := √(covEntry ρ X X * covEntry ρ Fock.P Fock.P)
  have hv : 0 < v := Real.sqrt_pos_of_pos (mul_pos hx hp)
  have hv₂ : v^2 = covEntry ρ X X * covEntry ρ Fock.P Fock.P :=
    Real.sq_sqrt (mul_pos hx hp).le
  have ha : 0 < v / covEntry ρ X X := div_pos hv hx
  refine ⟨√(v / covEntry ρ X X), Real.sqrt_pos_of_pos ha, ?_⟩
  rw [inv_pow, Real.sq_sqrt ha.le, div_mul_cancel₀ _ hx.ne', inv_div, div_mul_eq_mul_div]
  exact ⟨rfl, (div_eq_iff hv.ne').mpr (by rw [← sq]; exact hv₂.symm)⟩

end IsDensity


















end JointEntropy.Quantum
