import HarmonyCut

/-!
# Consecuencias para el exponente y parametrización de las franjas

Una brecha fija, por pequeña que sea, bastaría para pasar de 1/e con
el extremo inferior adecuado. No se afirma que la brecha exista.
-/

namespace Erdos688.Harmony
open First Filter Topology

theorem upper_limit {u j z v ρ : ℝ} (h : Balanced u j z v)
    (hcut : cut (2*ρ/5) < u) (ht : Margin u j z v ρ) :
    limsup epsilonFunction atTop ≤ cut (2*ρ/5) :=
  loss_upper h.total hcut (margin_to_loss h ht)

theorem below_baseline {u j z v ρ : ℝ} (h : Balanced u j z v)
    (hu : Real.exp (-1) ≤ u) (hp : 0 < ρ) (ht : Margin u j z v ρ) :
    limsup epsilonFunction atTop < Real.exp (-1) := by
  have he : cut (2*ρ/5) < Real.exp (-1) :=
    Real.exp_lt_exp.mpr (by linarith only [hp])
  exact (upper_limit h (he.trans_le hu) ht).trans_lt he

theorem ratio_geo {u r : ℝ} (hu : 0 < u) (hr : 1 < r) :
    ratio u (u*r) (u*r^2) = 1 := by
  have hr' : 0 < r := by linarith only [hr]
  unfold ratio
  rw [show u*r^2/(u*r) = r by field_simp, mul_div_cancel_left₀ _ hu.ne']
  exact div_self (Real.log_pos hr).ne'

theorem geometric {u r : ℝ} (hu : 0 < u) (hr : 1 < r) (ht : u*r^4 ≤ 1/2) :
    Balanced u (u*r) (u*r^2) (u*r^4) := by
  have hr' : 0 < r := by linarith only [hr]
  have hr₂ : 1 < r^2 := one_lt_pow₀ hr (by decide)
  have h₁ : u < u*r := lt_mul_of_one_lt_right hu hr
  have h₂ : u*r < u*r^2 := mul_lt_mul_of_pos_left
    (by simpa using pow_lt_pow_right₀ hr (show 1 < 2 by decide)) hu
  have h₃ : u*r^2 < u*r^4 := mul_lt_mul_of_pos_left
    (pow_lt_pow_right₀ hr (by decide)) hu
  refine ⟨⟨hu,h₁,h₂,h₃.le.trans ht⟩,⟨hu,h₁.trans h₂,h₃,ht⟩,ratio_geo hu hr,?_⟩
  rw [show (4:ℕ) = 2*2 by decide, pow_mul]
  exact ratio_geo hu hr₂

theorem example_span : Balanced (37/100) (37/100*(21/20)) (37/100*(21/20)^2)
    (37/100*(21/20)^4) ∧ Real.exp (-1) ≤ 37/100 := by
  refine ⟨geometric (by norm_num) (by norm_num) (by norm_num),?_⟩
  rw [Real.exp_neg, ← one_div]
  exact (div_le_iff₀ (Real.exp_pos _)).mpr (by linarith only [Real.exp_one_gt_d9])

#print axioms upper_limit
#print axioms below_baseline
#print axioms ratio_geo
#print axioms geometric
#print axioms example_span
end Erdos688.Harmony
