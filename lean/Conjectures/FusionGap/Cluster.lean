import Conjectures.FusionGap.Plane

/-! The weighted group argument. The geometric construction of the groups,
the projection inequalities and the estimate on omitted mass are inputs. -/
noncomputable section
open Finset
namespace FusionGap

/-- A finite experiment with weights scaled by 36 to give inclusion mass one.
M is the weighted mass, P the weighted frame trace and h the row energy.
The last two fields are the group bounds before choosing a threshold. -/
structure Groups (τ : Type*) [Fintype τ] (d a H A B : ℝ) where
  w : τ → ℝ
  hw : ∀ c, 0 ≤ w c
  weight : ∑ c, w c = 36
  M : τ → ℝ
  P : τ → ℝ
  h : τ → ℝ
  x : τ → ℝ
  y : τ → ℝ
  hn : ∀ c, 0 ≤ h c
  xn : ∀ c, 0 ≤ x c
  yn : ∀ c, 0 ≤ y c
  sh : ∑ c, w c * h c ≤ H
  sx : ∑ c, w c * x c ≤ A
  sy : ∑ c, w c * y c ≤ B
  row : ∀ c, d * M c ≤ P c * H + x c
  pair : ∀ c, 2 * P c * M c ≤ 16 * a * P c * h c + y c

namespace Groups
variable {τ : Type*} [Fintype τ] {d a H A B β : ℝ} (g : Groups τ d a H A B)

theorem threshold (hd : 0 < d) (ha : 0 < a) (hH : 0 ≤ H)
    (hb : 0 < β) (c : τ) :
    g.M c ≤ 8*a*g.h c + β*H/d + g.x c/d + g.y c/(2*β) := by
  rcases lt_or_ge (g.P c) β with hp | hp
  · have ht : g.M c ≤ (β*H + g.x c) / d := by
      apply (le_div_iff₀ hd).mpr
      linarith only [g.row c, mul_le_mul_of_nonneg_right hp.le hH]
    rw [add_div] at ht
    have h1 := mul_nonneg (by positivity : 0 ≤ 8*a) (g.hn c)
    have h2 := div_nonneg (g.yn c) (by positivity : 0 ≤ 2*β)
    linarith only [ht,h1,h2]
  · have hp' : 0 < 2 * g.P c := mul_pos (by norm_num) (hb.trans_le hp)
    have ht : g.M c ≤ 8*a*g.h c + g.y c/(2*g.P c) := by
      rw [← sub_le_iff_le_add', le_div_iff₀ hp']
      linarith only [g.pair c]
    have h1 := div_le_div_of_nonneg_left (g.yn c)
      (by positivity : 0 < 2*β) (by linarith only [hp] : 2*β ≤ 2*g.P c)
    have h2 := div_nonneg (g.xn c) hd.le
    have h3 : 0 ≤ β*H/d := by positivity
    linarith only [ht,h1,h2,h3]

theorem total (hd : 0 < d) (ha : 0 < a) (hH : 0 ≤ H) (hb : 0 < β) :
    (∑ c, g.w c * g.M c) ≤ (8*a+36*β/d)*H + A/d + B/(2*β) := by
  have h := sum_le_sum (s := univ) fun c _ =>
    mul_le_mul_of_nonneg_left (g.threshold hd ha hH hb c) (g.hw c)
  simp only [mul_add, ← mul_div_assoc, mul_left_comm (g.w _) (8*a), sum_add_distrib,
    ← mul_sum, ← sum_div, ← sum_mul, g.weight] at h
  have h1 := mul_le_mul_of_nonneg_left g.sh (by positivity : 0 ≤ 8*a)
  have h2 := div_le_div_of_nonneg_right g.sx hd.le
  have h3 := div_le_div_of_nonneg_right g.sy (by positivity : 0 ≤ 2*β)
  simp only [div_eq_mul_inv] at h h2 h3 ⊢
  linarith only [h,h1,h2,h3]

end Groups

/-- One slice at the chosen scale. The weight of a mode pair is p_k p_l.
The lower bound on retained mass uses the estimate for bad directions. -/
structure Cover (ι τ : Type*) [Fintype ι] [Fintype τ] (d a : ℝ) where
  M : ℝ
  H : ℝ
  A : ℝ
  B : ℝ
  nonneg : 0 ≤ H
  w : ι → ℝ
  hw : ∀ i, 0 ≤ w i
  weight : ∑ i, w i = 9
  group : ι → Groups τ d a H A B
  retained : 2*M ≤ (∑ i, w i * ∑ c, (group i).w c * (group i).M c) + (16+24/a)*A/d

namespace Cover
variable {ι τ : Type*} [Fintype ι] [Fintype τ] {d a β : ℝ} (v : Cover ι τ d a)

theorem bound (hd : 0 < d) (ha : 0 < a) (hb : 0 < β) :
    2*v.M ≤ (72*a+324*β/d)*v.H + ((25+24/a)/d)*v.A + 9/(2*β)*v.B := by
  have step := sum_le_sum (s := univ) fun i _ =>
    mul_le_mul_of_nonneg_left ((v.group i).total hd ha v.nonneg hb) (v.hw i)
  rw [← sum_mul, v.weight] at step
  exact v.retained.trans ((add_le_add_left step _).trans_eq (by ring))

end Cover
end FusionGap
