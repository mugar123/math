import FirstBound

/-!
# Dos desigualdades enteras cuando la razón no supera dos

La primera usa que f < g implica f ≤ g - 1. La segunda acota una
cuadrática por el extremo izquierdo, el interior o el extremo derecho,
según la posición de f con respecto a g y a 2g.
-/

namespace Erdos688.First

theorem small_gap (f g : ℕ) {r : ℝ} (hr : 0 ≤ r) (hr' : r ≤ 1) :
    r^2*g ≤ ((f:ℝ)-r*g)^2 + f := by
  by_cases h : g ≤ f
  · have hh : (g:ℝ) ≤ f := by exact_mod_cast h
    have hg : r^2 ≤ 1 := by nlinarith only [hr,hr']
    linarith only [mul_le_mul_of_nonneg_right hg (Nat.cast_nonneg (α:=ℝ) g),
      hh, sq_nonneg ((f:ℝ)-r*g)]
  have he : (f:ℝ)+1 ≤ g := by exact_mod_cast (show f+1 ≤ g by omega)
  rcases le_or_gt (g:ℝ) 1 with hg|hg
  · have hz : (f:ℝ) = 0 := by linarith only [he,hg,Nat.cast_nonneg (α:=ℝ) f]
    have hone : (g:ℝ) = 1 := by linarith only [he,hg,hz]
    rw [hz,hone]
    nlinarith
  apply le_of_mul_le_mul_left _ (sub_pos.mpr hg)
  linarith only [mul_nonneg (Nat.cast_nonneg (α:=ℝ) g) (sq_nonneg (r*g-r-f)),
    mul_nonneg (Nat.cast_nonneg (α:=ℝ) f) (show (0:ℝ) ≤ g-1-f by linarith only [he])]

theorem mid_gap (f g : ℕ) {r : ℝ} (hr : 1 ≤ r) (hr' : r ≤ 2) :
    (f:ℝ) + 2*g ≤ ((f:ℝ)-r*g)^2 + r^2*g + (4-2*r)*f := by
  have hn := Nat.cast_nonneg (α:=ℝ) g
  rcases lt_or_ge (f:ℝ) g with h|h
  · have hf : f < g := by exact_mod_cast h
    have h₁ : (f:ℝ)+1 ≤ g := by exact_mod_cast (show f+1 ≤ g from hf)
    have h₂ : (g:ℝ) - f ≤ r*g-f := by linarith only [mul_le_mul_of_nonneg_right hr hn]
    have h₃ := pow_le_pow_left₀ (sub_nonneg.mpr h.le) h₂ 2
    linarith only [h₃, mul_nonneg (sub_nonneg.mpr h.le)
      (show (0:ℝ) ≤ g-f-1 by linarith only [h₁]),
      mul_nonneg (sub_nonneg.mpr hr) (sub_nonneg.mpr h.le),
      mul_nonneg (sq_nonneg (r-1)) hn]
  rcases lt_or_ge (2*(g:ℝ)) f with hh|hh
  · have hf : 2*g < f := by exact_mod_cast hh
    have h₁ : 2*(g:ℝ)+1 ≤ f := by exact_mod_cast (show 2*g+1 ≤ f from hf)
    have h₂ : (f:ℝ)-2*g ≤ f-r*g := by linarith only [mul_le_mul_of_nonneg_right hr' hn]
    have h₃ := pow_le_pow_left₀ (sub_nonneg.mpr hh.le) h₂ 2
    linarith only [h₃, mul_nonneg (sub_nonneg.mpr hh.le)
      (show (0:ℝ) ≤ f-2*g-1 by linarith only [h₁]),
      mul_nonneg (sub_nonneg.mpr hr') (sub_nonneg.mpr hh.le),
      mul_nonneg (sq_nonneg (r-2)) hn]
  linarith only [sq_nonneg ((f:ℝ)-r*g), mul_nonneg (sub_nonneg.mpr hh) (sq_nonneg (r-1)),
    mul_nonneg (sub_nonneg.mpr h) (sq_nonneg (r-2))]

#print axioms small_gap
#print axioms mid_gap
end Erdos688.First
