import Conjectures.JointEntropy.BBMSplitRows

/-! Continuity equation for the Hermite beam splitter. The squared
residual in the derivative of the flux cancels the occupation of the
other output, by summation over the unobserved index. -/

open Real MeasureTheory Set Finset
open scoped InnerProductSpace
noncomputable section
namespace JointEntropy.BBM.Split

variable {N : ℕ} {c : ℕ → ℂ} {t : ℝ}

/-- Spatial lowering in the real Hilbert space underlying ℂ. -/
lemma row_dx (h : Cut N c) (t : ℝ) (k : ℕ) (x : ℝ) :
    HasDerivAt (row N c t k) (residual N c t k x - x • row N c t k x) x := by
  rw [Complex.real_smul]
  exact row_deriv h _ _ _

theorem law_dx (h : Cut N c) (t x : ℝ) :
    HasDerivAt (law N c t)
      ((∑ k ∈ range (N+1), 2*⟪row N c t k x,residual N c t k x⟫_ℝ) -
        2*x*law N c t x) x := by
  refine (HasDerivAt.fun_sum (u := range (N+1))
    (fun k _ => (row_dx h t k x).norm_sq)).congr_deriv ?_
  simp only [inner_sub_right, real_inner_smul_right, real_inner_self_eq_norm_sq,
    law, mul_sum, ← sum_sub_distrib]
  exact sum_congr rfl fun k _ => by ring

theorem flux_eq (h : Cut N c) (t : ℝ) :
    flux t (law N c t) = fun x =>
      ∑ k ∈ range (N+1), ⟪row N c t k x,residual N c t k x⟫_ℝ / (2*t) := by
  funext x
  rw [flux, (law_dx h t x).deriv, sub_add_cancel, sum_div]
  exact sum_congr rfl fun k _ => by ring

theorem law_dt (N : ℕ) (c : ℕ → ℂ) (ht : t ∈ Ioo (0:ℝ) 1) (x : ℝ) :
    HasDerivAt (fun s => law N c s x)
      (∑ k ∈ range (N+1), (⟪row N c t k x,counted N c t k x⟫_ℝ / t -
        ((k:ℝ)/(1-t)) * ‖row N c t k x‖ ^ 2)) t := by
  refine (HasDerivAt.fun_sum (u := range (N+1))
    (fun k _ => (row_dt N c ht k x).norm_sq)).congr_deriv ?_
  simp only [inner_sub_right, real_inner_smul_right, real_inner_self_eq_norm_sq]
  have hp := ht.1
  have hq := sub_pos.mpr ht.2
  exact sum_congr rfl fun k _ => by field_simp

theorem timeDeriv_eq (N : ℕ) (c : ℕ → ℂ) (ht : t ∈ Ioo (0:ℝ) 1) (x : ℝ) :
    timeDeriv (law N c) t x =
      ∑ k ∈ range (N+1), (⟪row N c t k x,counted N c t k x⟫_ℝ / t -
        ((k:ℝ)/(1-t)) * ‖row N c t k x‖ ^ 2) :=
  (law_dt N c ht x).deriv

lemma flux_term_dx (h : Cut N c) (t : ℝ) (k : ℕ) (x : ℝ) :
    HasDerivAt (fun y => ⟪row N c t k y,residual N c t k y⟫_ℝ / (2*t))
      (‖residual N c t k x‖^2 / (2*t) -
        ⟪row N c t k x,counted N c t k x⟫_ℝ / t) x := by
  refine (((row_dx h t k x).inner ℝ (residual_dx h t k x)).div_const (2*t)).congr_deriv ?_
  simp only [inner_sub_right, inner_sub_left, real_inner_smul_right, real_inner_smul_left,
    real_inner_self_eq_norm_sq]
  ring

theorem equation (h : Cut N c) (ht : t ∈ Ioo (0:ℝ) 1) (x : ℝ) :
    HasDerivAt (flux t (law N c t)) (-(timeDeriv (law N c) t x)) x := by
  rw [flux_eq h]
  refine (HasDerivAt.fun_sum (u := range (N+1))
    (fun k _ => flux_term_dx h t k x)).congr_deriv ?_
  rw [timeDeriv_eq N c ht, sum_sub_distrib, sum_sub_distrib, residual_sum h ht, neg_sub]





end JointEntropy.BBM.Split
