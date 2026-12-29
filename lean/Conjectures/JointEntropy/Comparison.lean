import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

open Real Set
namespace JointEntropy

/- Strict gap in Section 2 for q = sqrt d / m and r = 1/(2*m). -/
theorem strict_gap {q r : ℝ} (hr : 1 < r) (hq : r < q) :
    log ((r+1/r)/2) < log ((q+1/q)/2) := by
  have hr' : 0 < r := by linarith
  have hq' := hr'.trans hq
  have hprod : 0 < q*r-1 := by nlinarith
  apply Real.log_lt_log (by positivity)
  have he : (q+1/q)/2 - (r+1/r)/2 = (q-r)*(q*r-1)/(2*q*r) := by
    field_simp
    ring
  apply sub_pos.mp
  rw [he]
  exact div_pos (mul_pos (sub_pos.mpr hq) hprod) (by positivity)

/- Differential comparison even if the barrier slope is not Lipschitz.
   Take the last nonpositive point on the compact interval. -/
theorem no_crossing {f : ℝ → ℝ} {a b : ℝ} (hab : a ≤ b) (hf : ContinuousOn f (Icc a b))
    (ha : f a ≤ 0) (hd : ∀ x ∈ Ioo a b, 0 < f x →
      ∃ s : ℝ, HasDerivAt f s x ∧ s ≤ 0) : f b ≤ 0 := by
  let S := Icc a b ∩ f ⁻¹' Iic 0
  have hc : IsClosed S := hf.preimage_isClosed_of_isClosed isClosed_Icc isClosed_Iic
  have hS : IsCompact S := isCompact_Icc.of_isClosed_subset hc inter_subset_left
  obtain ⟨l, hl, hmax⟩ := hS.exists_isGreatest ⟨a, left_mem_Icc.mpr hab, ha⟩
  have sub : Icc l b ⊆ Icc a b := Icc_subset_Icc_left hl.1.1
  have hder : ∀ x ∈ interior (Icc l b), ∃ s : ℝ, HasDerivAt f s x ∧ s ≤ 0 := by
    rw [interior_Icc]
    intro x hx
    have ax := lt_of_le_of_lt hl.1.1 hx.1
    apply hd x ⟨ax,hx.2⟩
    exact lt_of_not_ge (fun h => hx.1.not_ge (hmax (show x ∈ S from ⟨⟨ax.le,hx.2.le⟩,h⟩)))
  have hanti : AntitoneOn f (Icc l b) := by
    apply antitoneOn_of_deriv_nonpos (convex_Icc l b) (hf.mono sub)
    · intro x hx
      obtain ⟨s, hs, _⟩ := hder x hx
      exact hs.differentiableAt.differentiableWithinAt
    · intro x hx
      obtain ⟨s, hs, hs'⟩ := hder x hx
      exact hs.deriv.trans_le hs'
  exact (hanti (left_mem_Icc.mpr hl.1.2) (right_mem_Icc.mpr hl.1.2) hl.1.2).trans hl.2

/- The two semicircles in (2), after scaling each derivative by 2 V^2.
   w is V^2 T', with zT = (exp T - 1)/2. -/
theorem two_currents {A p q x y w zT : ℝ}
    (hp : p^2 + (x-A)^2 ≤ A^2) (hq : q^2 + (y-A)^2 ≤ A^2)
    (hw : w^2 + (zT-A)^2 = A^2) (hw0 : 0 ≤ w) (hz : A ≤ zT)
    (hxy : zT < (x+y)/2) : (p+q)/2 < w := by
  have h₁ : ((p+q)/2)^2 + ((x+y)/2-A)^2 ≤ A^2 := by
    nlinarith only [hp, hq, sq_nonneg (p-q), sq_nonneg (x-y)]
  have h₂ : (zT-A)^2 < ((x+y)/2-A)^2 := by
    nlinarith only [mul_pos (sub_pos.mpr hxy)
      (show 0 < (x+y)/2-A+(zT-A) by linarith)]
  by_contra! h
  nlinarith only [h, hw0, h₁, h₂, hw]

/- Sharp low-energy constant in Section 5 with E = 3*a^2. -/
theorem cubic_max {a c : ℝ} (ha : 0 ≤ a) (hc : 0 ≤ c) :
    4*c*(3*a^2-c^2) ≤ 8*a^3 := by
  nlinarith only [mul_nonneg (sq_nonneg (c-a)) (show 0 ≤ c+2*a by linarith)]

/-- Comparison from the two individual differential estimates, the two
    information inequalities, and the barrier identity. The inputs p,q,w
    are the derivatives scaled by 2 V^2, 2 V^2, V^2 respectively.
    The input f is D_X + D_P - T. -/
theorem entropy_comparison {a b : ℝ} {f : ℝ → ℝ}
    (hab : a ≤ b) (hf : ContinuousOn f (Icc a b)) (ha : f a ≤ 0)
    (bounds : ∀ u ∈ Ioo a b, ∃ V A X Y T x y p q w : ℝ,
      0 < V ∧ f u = X + Y - T ∧
      HasDerivAt f (((p+q)/2-w)/V^2) u ∧
      exp (2*X) ≤ 1+2*x ∧ exp (2*Y) ≤ 1+2*y ∧
      p^2 + (x-A)^2 ≤ A^2 ∧ q^2 + (y-A)^2 ≤ A^2 ∧
      w^2 + ((exp T-1)/2-A)^2 = A^2 ∧ 0 ≤ w ∧ A ≤ (exp T-1)/2) :
    f b ≤ 0 := by
  apply no_crossing hab hf ha
  intro u hu hpos
  obtain ⟨V,A,X,Y,T,x,y,p,q,w,hv,he,hd,hx,hy,hp,hq,hw,hw0,hz⟩ := bounds u hu
  have hexp := Real.exp_lt_exp.mpr (show T < X+Y by linarith)
  rw [two_mul, Real.exp_add] at hx hy
  rw [Real.exp_add] at hexp
  have hxy : (exp T-1)/2 < (x+y)/2 := by
    nlinarith only [hx,hy,hexp,sq_nonneg (exp X-exp Y)]
  have hlt := two_currents hp hq hw hw0 hz hxy
  exact ⟨_, hd, div_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr hlt.le) (sq_nonneg V)⟩

end JointEntropy
