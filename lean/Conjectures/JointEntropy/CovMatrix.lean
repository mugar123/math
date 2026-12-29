import Conjectures.JointEntropy.Comparison
import Conjectures.JointEntropy.EntropyLimit

/-!
Section 2. A covariance is given by its three independent entries X, Y, C.
The internal covariance is ℓ S Sᵀ with S = [[1/a,0],[b,a]]. Using this
triangular factor lets us implement every required transformation directly
by dilation and a quadratic phase on L²(ℝ).
-/

open Real Filter Topology
noncomputable section
namespace JointEntropy.Cov

def small (X Y C : ℝ) := √(X * Y) - |C|
def information (X Y C : ℝ) := log (X * Y / (X * Y - C^2)) / 2
def G (m : ℝ) := if m < 1 / 2 then log (m + 1 / (4*m)) else 0
def optimum (X Y C : ℝ) := information X Y C - G (small X Y C)

/-- Twice the geometric mean of the two internal variances.
The positive part gives a single continuous expression at m = ℓ. -/
def factor (m ℓ : ℝ) := 2*ℓ + (max (ℓ-m) 0)^2 / m

lemma factor_pos {m ℓ : ℝ} (hm : 0 < m) (hl : 0 < ℓ) : 0 < factor m ℓ := by
  unfold factor
  positivity

lemma factor_low {m ℓ : ℝ} (hm : 0 < m) (h : m < ℓ) :
    factor m ℓ = m + ℓ^2/m := by
  rw [factor, max_eq_left (sub_nonneg.mpr h.le)]
  field_simp
  ring

lemma factor_high {m ℓ : ℝ} (h : ℓ ≤ m) : factor m ℓ = 2*ℓ := by
  simp [factor, max_eq_right (sub_nonpos.mpr h)]

lemma G_eq {m : ℝ} (hm : 0 < m) : G m = log (factor m (1/2)) := by
  unfold G
  split
  next h =>
    rw [factor_low hm h]
    congr 1
    ring
  next h => rw [factor_high (le_of_not_gt h)]; norm_num

lemma small_pos {X Y C : ℝ} (hd : 0 < X*Y-C^2) : 0 < small X Y C := by
  have hp : 0 < X*Y := by linarith [sq_nonneg C]
  have h : |C| < √(X*Y) := by
    nlinarith only [Real.sq_sqrt hp.le, Real.sqrt_nonneg (X*Y), abs_nonneg C,
      sq_abs C, hd]
  exact sub_pos.mpr h

/-- The gap is strictly positive on the whole open admissible region. -/
theorem optimum_pos {X Y C : ℝ} (hc : C ≠ 0) (hd : 1/4 < X*Y-C^2) :
    0 < optimum X Y C := by
  have hd0 : 0 < X*Y-C^2 := by linarith
  have hm := small_pos hd0
  have hxy : 0 < X*Y := by linarith [sq_nonneg C]
  have hv := Real.sqrt_pos_of_pos hxy
  have hs := Real.sqrt_pos_of_pos hd0
  have hs' : 1/2 < √(X*Y-C^2) := by
    nlinarith only [Real.sq_sqrt hd0.le, hs, hd]
  have hI : information X Y C = log (√(X*Y) / √(X*Y-C^2)) := by
    rw [information, ← Real.sqrt_div hxy.le, Real.log_sqrt (by positivity)]
  unfold optimum
  rw [sub_pos, G, hI]
  split
  next h =>
    set m := small X Y C
    set s := √(X*Y-C^2)
    have h1 : 1 < 1 / (2*m) := (lt_div_iff₀ (by positivity)).mpr (by linarith)
    have h2 : 1 / (2*m) < s/m := by
      rw [div_lt_div_iff₀ (by positivity) hm]
      nlinarith only [mul_pos (sub_pos.mpr hs') hm]
    have h3 : (1/(2*m) + 1/(1/(2*m))) / 2 = m + 1/(4*m) := by
      field_simp
      ring
    have h4 : (s/m + 1/(s/m)) / 2 = √(X*Y) / s := by
      field_simp
      unfold m s small
      nlinarith only [Real.sq_sqrt hd0.le, Real.sq_sqrt hxy.le, sq_abs C]
    simpa only [h3, h4] using strict_gap h1 h2
  next =>
    apply Real.log_pos
    rw [one_lt_div hs]
    exact Real.sqrt_lt_sqrt hd0.le (sub_lt_self _ (sq_pos_of_ne_zero hc))

/-- The two diagonal entries of S Sᵀ and its off-diagonal entry. -/
def sx (a : ℝ) := a⁻¹ ^ 2
def sy (a b : ℝ) := b^2 + a^2
def sc (a b : ℝ) := a⁻¹*b

lemma sx_pos {a : ℝ} (ha : 0 < a) : 0 < sx a := by unfold sx; positivity
lemma sy_pos {a : ℝ} (ha : 0 < a) (b : ℝ) : 0 < sy a b := by unfold sy; positivity

theorem symplectic_det {a : ℝ} (ha : 0 < a) (b : ℝ) :
    sx a * sy a b - sc a b ^ 2 = 1 := by
  unfold sx sy sc
  field_simp
  ring

/-- A strictly positive rank-one residual with a nonzero first coordinate.
This entrywise formulation also records the exact entropy cost. -/
structure Split (X Y C m ℓ a b x y : ℝ) : Prop where
  scale : 0 < a
  displaced : 0 < x
  xx : ℓ * sx a + x^2 = X
  pp : ℓ * sy a b + y^2 = Y
  xp : ℓ * sc a b + x*y = C
  product : 4 * (ℓ * sx a) * (ℓ * sy a b) = factor m ℓ ^ 2

private lemma triangular {U V D ℓ : ℝ} (hu : 0 < U) (hl : 0 < ℓ)
    (hdet : U*V - D^2 = ℓ^2) :
    ∃ a b : ℝ, 0 < a ∧ ℓ * sx a = U ∧ ℓ * sy a b = V ∧ ℓ * sc a b = D := by
  let a := √(ℓ / U)
  have ha : 0 < a := by unfold a; positivity
  have ha2 : a^2 = ℓ / U := Real.sq_sqrt (by positivity)
  refine ⟨a, a*D/ℓ, ha, ?_, ?_, ?_⟩
  · rw [sx, inv_pow, ha2]
    field_simp
  · rw [sy, div_pow, mul_pow, ha2]
    field_simp
    linarith only [hdet]
  · unfold sc
    field_simp

private lemma balanced_low {v c m ℓ : ℝ} (hm : 0 < m) (em : m = v-c)
    (hd : ℓ^2 < v^2 - c^2) (h : m < ℓ) :
    ∃ U V D x y : ℝ, 0 < U ∧ 0 < x ∧ U*V-D^2 = ℓ^2 ∧
      U + x^2 = v ∧ V + y^2 = v ∧ D + x*y = c ∧ 4*U*V = factor m ℓ ^ 2 := by
  let r := (v^2-c^2-ℓ^2)/(2*m)
  have hr : 0 < r := div_pos (sub_pos.mpr hd) (by positivity)
  have he : 2*m*r = v^2-c^2-ℓ^2 := by unfold r; field_simp
  have hs : (√r)^2 = r := Real.sq_sqrt hr.le
  have hu : 2*(v-r) = factor m ℓ := by
    rw [factor_low hm h]
    field_simp
    rw [em] at *
    linarith only [he]
  have hp := factor_pos hm (hm.trans h)
  refine ⟨v-r, v-r, c-r, √r, √r, by linarith, Real.sqrt_pos_of_pos hr,
    ?_, by linarith, by linarith, by rw [Real.mul_self_sqrt hr.le]; ring, ?_⟩
  · rw [em] at he
    linarith only [he]
  · rw [← hu]
    ring

private lemma balanced_high {v c m ℓ : ℝ} (hc : 0 < c) (hl : 0 < ℓ)
    (em : m = v-c) (hd : ℓ^2 < v^2 - c^2) (h : ℓ ≤ m) :
    ∃ U V D x y : ℝ, 0 < U ∧ 0 < x ∧ U*V-D^2 = ℓ^2 ∧
      U + x^2 = v ∧ V + y^2 = v ∧ D + x*y = c ∧ 4*U*V = factor m ℓ ^ 2 := by
  have hv : 0 < v := by linarith
  let s := (v^2-c^2+ℓ^2)/v
  have hs : s * v = v^2-c^2+ℓ^2 := div_mul_cancel₀ _ hv.ne'
  have hl' : 2*ℓ ≤ s := by
    apply le_of_mul_le_mul_right _ hv
    rw [hs]
    nlinarith only [mul_nonneg (show 0 ≤ v-ℓ-c by linarith)
      (show 0 ≤ v-ℓ+c by linarith)]
  have hs' : s < 2*v := by
    apply lt_of_mul_lt_mul_right _ hv.le
    rw [hs]
    linarith only [hd, sq_nonneg c, sq_pos_of_pos hc]
  let r := √(s^2-4*ℓ^2)
  have hr : r^2 = s^2-4*ℓ^2 := Real.sq_sqrt (by nlinarith only [hl', hl])
  let U := (s-r)/2
  let V := (s+r)/2
  have hsum : U + V = s := by unfold U V; ring
  have hprod : U * V = ℓ^2 := by unfold U V; linarith only [hr]
  have hu : 0 < U := by unfold U; nlinarith only [hl, hl', hr]
  have huv : U ≤ V := by unfold U V; linarith only [Real.sqrt_nonneg (s^2-4*ℓ^2)]
  have hres : (v-U)*(v-V) = c^2 := by
    rw [← hsum] at hs
    linarith only [hs,hprod]
  let x := √(v-U)
  have hx : 0 < x := Real.sqrt_pos_of_pos (by linarith)
  have hx2 : x^2 = v-U := Real.sq_sqrt (by linarith)
  refine ⟨U, V, 0, x, c/x, hu, hx, by linarith, by linarith, ?_, ?_, ?_⟩
  · rw [div_pow, hx2, ← hres, mul_div_cancel_left₀ _ (show v-U ≠ 0 by linarith)]
    ring
  · field_simp
    ring
  · rw [factor_high h]
    linarith only [hprod]

/-- Every admissible covariance, including unbalanced variances and either
sign of the covariance. The rank-one residual is given by its vector. -/
theorem decompose {X Y C ℓ : ℝ} (hx : 0 < X) (hc : C ≠ 0)
    (hl : 0 < ℓ) (hd : ℓ^2 < X*Y-C^2) :
    ∃ a b x y : ℝ, Split X Y C (small X Y C) ℓ a b x y := by
  let v := √(X*Y)
  let c := |C|
  let m := small X Y C
  have hm : 0 < m := small_pos (lt_trans (by positivity) hd)
  have hp : 0 < X*Y := by linarith [sq_nonneg C, sq_nonneg ℓ]
  have hv : 0 < v := Real.sqrt_pos_of_pos hp
  have hv2 : v^2 = X*Y := Real.sq_sqrt hp.le
  have hcp : 0 < c := abs_pos.mpr hc
  have hc2 : c^2 = C^2 := sq_abs C
  have hd' : ℓ^2 < v^2-c^2 := by rwa [hv2,hc2]
  obtain ⟨U,V,D,x,y,hu,hx',hdet,ex,ey,ec,hpr⟩ :
      ∃ U V D x y : ℝ, 0 < U ∧ 0 < x ∧ U*V-D^2 = ℓ^2 ∧
        U + x^2 = v ∧ V + y^2 = v ∧ D + x*y = c ∧ 4*U*V = factor m ℓ ^ 2 := by
    rcases lt_or_ge m ℓ with h|h
    · exact balanced_low hm rfl hd' h
    · exact balanced_high hcp hl rfl hd' h
  let k := √(X/v)
  let σ := C/c
  have hk : 0 < k := by unfold k; positivity
  have hk2 : k^2 = X/v := Real.sq_sqrt (by positivity)
  have hσ : σ^2 = 1 := by unfold σ; rw [div_pow, ← hc2, div_self (by positivity)]
  have hσc : σ*c = C := div_mul_cancel₀ _ hcp.ne'
  have hdet' : (k^2*U)*(V/k^2) - (σ*D)^2 = ℓ^2 := by
    rw [mul_pow, hσ, one_mul, ← hdet]
    field_simp
  obtain ⟨a,b,ha,hU,hV,hD⟩ := triangular (by positivity) hl hdet'
  refine ⟨a,b,k*x,σ*y/k,ha,mul_pos hk hx',?_,?_,?_,?_⟩
  · rw [hU, mul_pow, ← mul_add, ex, hk2, div_mul_cancel₀ _ hv.ne']
  · rw [hV, div_pow, mul_pow, hσ, one_mul, ← add_div, ey, hk2]
    field_simp
    linarith only [hv2]
  · rw [hD, ← hσc, ← ec]
    field_simp
  · rw [hU,hV]
    change _ = factor m ℓ ^ 2
    rw [← hpr]
    field_simp

end JointEntropy.Cov
