import Conjectures.JointEntropy.CovTransform
import Conjectures.JointEntropy.Violation

/-! Exact means, second moments and energy of the family at prescribed covariance. -/

open Real MeasureTheory
noncomputable section
namespace JointEntropy.Cov

/-- Raw moments. All six integrals are absolutely convergent. -/
structure Moments (w : ℝ × ℝ → ℝ) (x p X Y C : ℝ) : Prop where
  mass : HasMoment w 1
  pos : HasMoment (fun z => w z * z.1) x
  mom : HasMoment (fun z => w z * z.2) p
  xx : HasMoment (fun z => w z * z.1^2) X
  pp : HasMoment (fun z => w z * z.2^2) Y
  xp : HasMoment (fun z => w z * (z.1*z.2)) C

namespace Moments

variable {f g : ℝ × ℝ → ℝ} {w x y z X Y C U V D : ℝ}

theorem energy (h : Moments f x y X Y C) :
    HasMoment (fun z => f z * ((z.1^2 + z.2^2 - 1)/2)) ((X+Y-1)/2) := by
  have he := ((h.xx.add h.pp).sub h.mass).const_mul (1/2)
  rw [show 1/2*(X+Y-1) = (X+Y-1)/2 by ring] at he
  exact he.congr (by intro z; ring)

theorem entries (h : Moments f 0 0 X Y C) :
    varianceX f = X ∧ varianceP f = Y ∧ covariance f = C := by
  simp [varianceX, varianceP, covariance, h.pos.2, h.mom.2, h.xx.2, h.pp.2, h.xp.2]

theorem corrected (h : Moments f 0 0 X Y C) : correction f = information X Y C := by
  rw [correction, h.entries.1, h.entries.2.1, h.entries.2.2]
  rfl

theorem translate (h : Moments f 0 0 X Y C) (d : ℝ × ℝ) :
    Moments (fun z => f (z-d)) d.1 d.2 (X+d.1^2) (Y+d.2^2) (C+d.1*d.2) := by
  refine ⟨h.mass.translate d, ?_, ?_, ?_, ?_, ?_⟩
  · have hm := (h.pos.add (h.mass.const_mul d.1)).translate d
    simp only [mul_one, zero_add] at hm
    exact hm.congr (by intro z; simp only [Prod.fst_sub]; ring)
  · have hm := (h.mom.add (h.mass.const_mul d.2)).translate d
    simp only [mul_one, zero_add] at hm
    exact hm.congr (by intro z; simp only [Prod.snd_sub]; ring)
  · have hm := ((h.xx.add (h.pos.const_mul (2*d.1))).add (h.mass.const_mul (d.1^2))).translate d
    simp only [mul_one, mul_zero, add_zero] at hm
    exact hm.congr (by intro z; simp only [Prod.fst_sub]; ring)
  · have hm := ((h.pp.add (h.mom.const_mul (2*d.2))).add (h.mass.const_mul (d.2^2))).translate d
    simp only [mul_one, mul_zero, add_zero] at hm
    exact hm.congr (by intro z; simp only [Prod.snd_sub]; ring)
  · have hm := (((h.xp.add (h.pos.const_mul d.2)).add (h.mom.const_mul d.1)).add
      (h.mass.const_mul (d.1*d.2))).translate d
    simp only [mul_one, mul_zero, add_zero] at hm
    exact hm.congr (by intro z; simp only [Prod.fst_sub, Prod.snd_sub]; ring)

theorem mix (h : Moments f x y X Y C) (k : Moments g w z U V D) (p : ℝ) :
    Moments (fun s => (1-p)*f s + p*g s)
      ((1-p)*x + p*w) ((1-p)*y + p*z)
      ((1-p)*X + p*U) ((1-p)*Y + p*V) ((1-p)*C + p*D) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · simpa only [mul_one, sub_add_cancel] using
      (h.mass.const_mul (1-p)).add (k.mass.const_mul p)
  · exact ((h.pos.const_mul (1-p)).add (k.pos.const_mul p)).congr (by intro s; ring)
  · exact ((h.mom.const_mul (1-p)).add (k.mom.const_mul p)).congr (by intro s; ring)
  · exact ((h.xx.const_mul (1-p)).add (k.xx.const_mul p)).congr (by intro s; ring)
  · exact ((h.pp.const_mul (1-p)).add (k.pp.const_mul p)).congr (by intro s; ring)
  · exact ((h.xp.const_mul (1-p)).add (k.xp.const_mul p)).congr (by intro s; ring)

/-- Triangular congruence of any isotropic, centered component. -/
theorem transform (h : Moments f 0 0 X X 0) {a : ℝ} (ha : 0 < a) (b : ℝ) :
    Moments (fun z => f (body a b z)) 0 0 (X*sx a) (X*sy a b) (X*sc a b) := by
  have e₁ (z : ℝ × ℝ) : a⁻¹*(body a b z).1 = z.1 := by unfold body; field_simp
  have e₂ (z : ℝ × ℝ) : b*(body a b z).1+a*(body a b z).2 = z.2 := by
    unfold body
    field_simp
    ring
  refine ⟨body_moment ha b h.mass, ?_, ?_, ?_, ?_, ?_⟩
  · have hm := body_moment ha b (h.pos.const_mul a⁻¹)
    rw [mul_zero] at hm
    exact hm.congr (by intro z; rw [mul_left_comm, e₁])
  · have hm := body_moment ha b ((h.pos.const_mul b).add (h.mom.const_mul a))
    simp only [mul_zero, add_zero] at hm
    exact hm.congr (by intro z; rw [mul_left_comm b, mul_left_comm a, ← mul_add, e₂])
  · have hm := body_moment ha b (h.xx.const_mul (a⁻¹ ^ 2))
    rw [mul_comm (a⁻¹^2) X] at hm
    exact hm.congr (by intro z; rw [mul_left_comm, ← mul_pow, e₁])
  · have hm := body_moment ha b (((h.xx.const_mul (b^2)).add
      (h.pp.const_mul (a^2))).add (h.xp.const_mul (2*b*a)))
    rw [mul_zero, add_zero, show b^2 * X + a^2 * X = X * sy a b by unfold sy; ring] at hm
    refine hm.congr ?_
    intro z
    calc
      _ = f (body a b z) * (b*(body a b z).1+a*(body a b z).2)^2 := by ring
      _ = _ := by rw [e₂]
  · have hm := body_moment ha b ((h.xx.const_mul (a⁻¹*b)).add (h.xp.const_mul (a⁻¹*a)))
    rw [mul_zero, add_zero, mul_comm (a⁻¹*b) X] at hm
    refine hm.congr ?_
    intro z
    calc
      _ = f (body a b z) * ((a⁻¹*(body a b z).1)*(b*(body a b z).1+a*(body a b z).2)) := by ring
      _ = _ := by rw [e₁,e₂]

end Moments

def component (a b t : ℝ) (z : ℝ × ℝ) := seedW t (body a b z)

lemma seed_zero : seedW 0 = gauss := by funext z; simp [seedW, seedZ]

theorem component_pos {t : ℝ} (ht : 0 ≤ t) (h : t ≤ T) (a b : ℝ) (z : ℝ × ℝ) :
    0 < component a b t z := by
  rcases ht.eq_or_lt with he|hp
  · rw [component, ← he, seed_zero]
    exact gauss_pos _
  · exact seedW_pos hp h _

theorem component_moments {a : ℝ} (ha : 0 < a) (b t : ℝ) :
    Moments (component a b t) 0 0
      ((1/2+3*t)*sx a) ((1/2+3*t)*sy a b) ((1/2+3*t)*sc a b) :=
  Moments.transform ⟨seedW_mass t, seedW_x t, seedW_p t, seedW_xx t, seedW_pp t, seedW_xp t⟩ ha b

def dist (p : ℝ) := 1 / √(p*(1-p))
def leftShift (p : ℝ) := -p*dist p
def rightShift (p : ℝ) := (1-p)*dist p

theorem shift_weights {p : ℝ} (hp : 0 < p) (hp1 : p < 1) :
    (1-p)*leftShift p + p*rightShift p = 0 ∧
    (1-p)*leftShift p^2 + p*rightShift p^2 = 1 := by
  have h := mul_pos hp (sub_pos.mpr hp1)
  apply between_means
  rw [dist, div_pow, Real.sq_sqrt h.le, one_pow, mul_one_div, div_self h.ne']

theorem shift_ne {p x : ℝ} (hp : 0 < p) (hp1 : p < 1) (hx : 0 < x) :
    leftShift p*x ≠ rightShift p*x := by
  have h := mul_pos hp (sub_pos.mpr hp1)
  have hd : 0 < dist p := by unfold dist; positivity
  exact ne_of_lt (lt_trans (mul_neg_of_neg_of_pos (mul_neg_of_neg_of_pos (neg_lt_zero.mpr hp) hd) hx)
    (mul_pos (mul_pos (sub_pos.mpr hp1) hd) hx))

def internal (t : ℝ) := 1/2 + 3*(1-t^2)*t

def along (s x y : ℝ) : ℝ × ℝ := (s*x, s*y)
def mixture (a b t : ℝ) (d e z : ℝ × ℝ) :=
  (1-t^2)*component a b t (z-d) + t^2*component a b 0 (z-e)

def family (a b t x y : ℝ) :=
  mixture a b t (along (leftShift (t^2)) x y) (along (rightShift (t^2)) x y)

lemma weight_lt {t : ℝ} (ht : 0 < t) (h : t ≤ T) : t^2 < 1 := by
  unfold T at h
  nlinarith

theorem family_pos {t : ℝ} (ht : 0 < t) (h : t ≤ T) (a b x y : ℝ) (z : ℝ × ℝ) :
    0 < family a b t x y z :=
  add_pos (mul_pos (sub_pos.mpr (weight_lt ht h)) (component_pos ht.le h _ _ _))
    (mul_pos (sq_pos_of_pos ht) (component_pos le_rfl (by norm_num [T]) _ _ _))

theorem family_moments {t X Y C m a b x y : ℝ} (ht : 0 < t) (h : t ≤ T)
    (s : Split X Y C m (internal t) a b x y) : Moments (family a b t x y) 0 0 X Y C := by
  obtain ⟨h₁,h₂⟩ := shift_weights (sq_pos_of_pos ht) (weight_lt ht h)
  let d := along (leftShift (t^2)) x y
  let e := along (rightShift (t^2)) x y
  have hm := ((component_moments s.scale b t).translate d).mix
    ((component_moments s.scale b 0).translate e) (t^2)
  dsimp only [d,e,along] at hm
  have mean (u : ℝ) : (1-t^2)*(leftShift (t^2)*u) + t^2*(rightShift (t^2)*u) = 0 := by
    linear_combination u*h₁
  have var (u v : ℝ) :
      (1-t^2)*((1/2+3*t)*v + (leftShift (t^2)*u)^2) +
      t^2*((1/2+3*0)*v + (rightShift (t^2)*u)^2) = internal t*v + u^2 := by
    unfold internal
    linear_combination u^2*h₂
  have cross :
      (1-t^2)*((1/2+3*t)*sc a b + leftShift (t^2)*x*(leftShift (t^2)*y)) +
      t^2*((1/2+3*0)*sc a b + rightShift (t^2)*x*(rightShift (t^2)*y)) =
      internal t*sc a b + x*y := by
    unfold internal
    linear_combination x*y*h₂
  rw [mean, mean, var, var, cross, s.xx, s.pp, s.xp] at hm
  exact hm

end JointEntropy.Cov
