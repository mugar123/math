import Conjectures.JointEntropy.BarrierPath
import Conjectures.JointEntropy.BBMSplitLimit
import Mathlib.Analysis.Calculus.ParametricIntegral

/-! Entropy differentiation for amplitude paths. Near a small density
the amplitude factor absorbs the logarithmic singularity. -/
open Real MeasureTheory Filter Topology Set
open scoped InnerProductSpace
noncomputable section
namespace JointEntropy.Transport
open Current Barrier
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

def slope (a : E) := log (‖a‖^2)+1
def change (a b : E) := (2*(⟪a,b⟫_ℂ).re) * slope a
def current (σ : ℝ) (a b : E) := σ * (⟪a,b⟫_ℂ).im

omit [InnerProductSpace ℂ E] in
lemma slope_bound {a : E} {M : ℝ} (ha : 0 < ‖a‖) (hM : ‖a‖ ≤ M) :
    ‖a‖ * |slope a| ≤ 3*(1+M^2) := by
  rw [slope, log_pow, Nat.cast_ofNat, show ‖a‖ * |2 * log ‖a‖ + 1| = |‖a‖ * (2 * log ‖a‖ + 1)| by rw [abs_mul,abs_of_pos ha], abs_le]
  have hu := log_le_sub_one_of_pos ha
  have hl := log_le_sub_one_of_pos (inv_pos.mpr ha)
  rw [log_inv] at hl
  have hh := mul_le_mul_of_nonneg_left hl ha.le
  rw [mul_sub,mul_inv_cancel₀ ha.ne',mul_one] at hh
  constructor
  · nlinarith only [hh,ha,sq_nonneg M]
  · nlinarith only [mul_le_mul_of_nonneg_left hu ha.le, ha,
      pow_le_pow_left₀ ha.le hM 2]

lemma change_bound {a : E} {M : ℝ} (ha : 0 < ‖a‖) (hM : ‖a‖ ≤ M) (b : E) :
    ‖change a b‖ ≤ (6*(1+M^2))*‖b‖ := by
  rw [change,Real.norm_eq_abs,abs_mul,abs_mul,abs_of_pos (by norm_num : (0:ℝ)<2)]
  have hr := (Complex.abs_re_le_norm (⟪a,b⟫_ℂ)).trans (norm_inner_le_norm a b)
  calc
    _ ≤ 2*(‖a‖*‖b‖)*|slope a| := by gcongr
    _ = 2*(‖a‖ * |slope a|)*‖b‖ := by ring
    _ ≤ 2*(3*(1+M^2))*‖b‖ := mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left (slope_bound ha hM) (by positivity)) (norm_nonneg _)
    _ = _ := by ring

lemma current_bound {a : E} {M σ : ℝ} (ha : 0 < ‖a‖) (hM : ‖a‖ ≤ M) (b : E) :
    ‖current σ a b * slope a‖ ≤ (|σ| *(3*(1+M^2)))*‖b‖ := by
  rw [current,Real.norm_eq_abs,abs_mul,abs_mul]
  have hr := (Complex.abs_im_le_norm (⟪a,b⟫_ℂ)).trans (norm_inner_le_norm a b)
  calc
    _ ≤ |σ| *(‖a‖*‖b‖)*|slope a| := by gcongr
    _ = |σ| *(‖a‖ * |slope a|)*‖b‖ := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left (slope_bound ha hM) (by positivity)) (norm_nonneg _)

variable {F G : ℝ → E} {x σ k : ℝ} {v : E}

lemma derivative {a : ℝ → E} (h : HasDerivAt a v x) (ha : 0 < ‖a x‖) :
    HasDerivAt (fun y => -(‖a y‖^2 * log (‖a y‖^2))) (-change (a x) v) x := by
  have d := density_deriv h
  refine ((d.fun_mul (d.log (by positivity))).neg).congr_deriv ?_
  unfold change slope
  field_simp

lemma boundary_deriv (h : HasDerivAt F (G x) x) (ha : 0 < ‖F x‖)
    (hj : HasDerivAt (fun y => current σ (F y) (G y))
      (-k * (2*(⟪F x,v⟫_ℂ).re)) x) :
    HasDerivAt (fun y => current σ (F y) (G y) * slope (F y))
      (velocity σ (F x) (G x) * score (F x) (G x) - k * change (F x) v) x := by
  refine (hj.fun_mul (((density_deriv h).log (by positivity)).add_const 1)).congr_deriv ?_
  unfold change current slope score velocity
  field_simp
  ring

theorem score_integrable (hs : σ^2 = 1) (hf : Continuous F) (hg : Continuous G)
    (ha : ∀ x, 0 < ‖F x‖) (hi : Integrable (fun x => ‖G x‖^2)) :
    Integrable (fun x => velocity σ (F x) (G x) * score (F x) (G x)) := by
  have hn (x) := (ha x).ne'
  have hb : Continuous (fun x => velocity σ (F x) (G x)) :=
    ((continuous_const (y:=σ)).mul (Complex.continuous_im.comp (hf.inner (𝕜 := ℂ) hg))).div hf.norm hn
  have hc : Continuous (fun x => score (F x) (G x)) :=
    ((continuous_const (y:=(2:ℝ))).mul (Complex.continuous_re.comp (hf.inner (𝕜 := ℂ) hg))).div hf.norm hn
  refine hi.mono' (hb.mul hc).aestronglyMeasurable (ae_of_all _ fun x => ?_)
  rw [Real.norm_eq_abs, abs_le]
  have hh := pointwise hs (F x) (G x)
  set b := velocity σ (F x) (G x)
  set s := score (F x) (G x)
  constructor
  · nlinarith only [hh,sq_nonneg (b+s/2)]
  · nlinarith only [hh,sq_nonneg (b-s/2)]

omit [InnerProductSpace ℂ E] in
theorem continuous_slope (hf : Continuous F) (ha : ∀ x, 0 < ‖F x‖) :
    Continuous (fun x => slope (F x)) :=
  ((hf.norm.pow 2).log (fun x => (pow_pos (ha x) 2).ne')).add continuous_const

theorem integral_current {T : ℝ → E} {M : ℝ}
    (hs : σ^2 = 1) (hd : ∀ x, HasDerivAt F (G x) x) (hg : Continuous G)
    (ha : ∀ x, 0 < ‖F x‖) (hM : ∀ x, ‖F x‖ ≤ M)
    (ig : Integrable (fun x => ‖G x‖)) (ih : Integrable (fun x => ‖G x‖^2))
    (hj : ∀ x, HasDerivAt (fun y => current σ (F y) (G y))
      (-k * (2*(⟪F x,T x⟫_ℂ).re)) x)
    (it : Integrable (fun x => change (F x) (T x))) :
    currentScore σ F G = k * ∫ x, change (F x) (T x) := by
  have hf : Continuous F := continuous_iff_continuousAt.mpr fun x => (hd x).continuousAt
  have hc : Continuous (fun x => current σ (F x) (G x)) :=
    continuous_const.mul (Complex.continuous_im.comp (hf.inner (𝕜 := ℂ) hg))
  have ib : Integrable (fun x => current σ (F x) (G x) * slope (F x)) := by
    refine (ig.const_mul (|σ| * (3*(1+M^2)))).mono'
      (hc.mul (continuous_slope hf ha)).aestronglyMeasurable ?_
    exact ae_of_all _ fun x => current_bound (ha x) (hM x) _
  have hi := score_integrable hs hf hg ha ih
  have he := integral_eq_zero_of_hasDerivAt_of_integrable
    (fun x => boundary_deriv (hd x) (ha x) (hj x)) (hi.sub (it.const_mul k)) ib
  rw [integral_sub hi (it.const_mul k),sub_eq_zero,integral_const_mul] at he
  exact he

/-- Local L¹ domination of the time derivative of the amplitude
suffices. No uniform lower bound for the densities is required. -/
theorem entropy_deriv {u M : ℝ} {Y T : ℝ → ℝ → E} {s : Set ℝ} {b : ℝ → ℝ}
    (hs : s ∈ 𝓝 u) (hi : Integrable b)
    (hc : ∀ t ∈ s, Continuous (Y t)) (hp : ∀ t ∈ s, ∀ x, 0 < ‖Y t x‖)
    (hb : ∀ t ∈ s, ∀ x, ‖Y t x‖ ≤ M)
    (ht : ∀ t ∈ s, ∀ x, HasDerivAt (fun r => Y r x) (T t x) t)
    (he : EntropyIntegrable (law Y u)) (hc' : Continuous (T u))
    (hd : ∀ t ∈ s, ∀ x, ‖T t x‖ ≤ b x) :
    Integrable (fun x => change (Y u x) (T u x)) ∧
    HasDerivAt (H Y) (-(∫ x, change (Y u x) (T u x))) u := by
  let L := fun t x => -(‖Y t x‖^2 * log (‖Y t x‖^2))
  let d := fun t x => -change (Y t x) (T t x)
  have h0 := mem_of_mem_nhds hs
  have hL : ∀ᶠ t in 𝓝 u, AEStronglyMeasurable (L t) volume := by
    filter_upwards [hs] with t hu
    have h := (hc t hu).norm.pow 2
    exact (h.mul (h.log (fun x => (pow_pos (hp t hu x) 2).ne'))).neg.aestronglyMeasurable
  have hD : AEStronglyMeasurable (d u) volume := by
    have h := (hc u h0).inner (𝕜 := ℂ) hc'
    exact (((continuous_const.mul (Complex.continuous_re.comp h)).mul
      (continuous_slope (hc u h0) (hp u h0))).neg).aestronglyMeasurable
  have hB : ∀ᵐ x, ∀ t ∈ s, ‖d t x‖ ≤ (6*(1+M^2))*b x := by
    refine ae_of_all _ fun x t hu => ?_
    rw [show d t x = -change (Y t x) (T t x) from rfl, norm_neg]
    exact (change_bound (hp t hu x) (hb t hu x) _).trans
      (mul_le_mul_of_nonneg_left (hd t hu x) (by positivity))
  have hder : ∀ᵐ x, ∀ t ∈ s, HasDerivAt (fun r => L r x) (d t x) t :=
    ae_of_all _ fun x t hu => derivative (ht t hu x) (hp t hu x)
  obtain ⟨i,g⟩ := hasDerivAt_integral_of_dominated_loc_of_deriv_le
    (F := L) (F' := d) hs hL he hD hB (hi.const_mul _) hder
  unfold d at i g
  rw [integral_neg] at g
  exact ⟨by simpa using i.neg,g⟩

theorem entropy_current {u A M : ℝ} {Y T : ℝ → ℝ → E} {s : Set ℝ} {b : ℝ → ℝ}
    (hA : 0 ≤ A) (hsign : σ^2 = 1) (q : Measurement A u σ (Y u) G)
    (hs : s ∈ 𝓝 u) (hi : Integrable b)
    (hc : ∀ t ∈ s, Continuous (Y t)) (hp : ∀ t ∈ s, ∀ x, 0 < ‖Y t x‖)
    (hb : ∀ t ∈ s, ∀ x, ‖Y t x‖ ≤ M)
    (ht : ∀ t ∈ s, ∀ x, HasDerivAt (fun r => Y r x) (T t x) t)
    (hc' : Continuous (T u)) (hd : ∀ t ∈ s, ∀ x, ‖T t x‖ ≤ b x)
    (ig : Integrable (fun x => ‖G x‖))
    (hj : ∀ x, HasDerivAt (fun y => current σ (Y u y) (G y))
      (-(2*V A u) * (2*(⟪Y u x,T u x⟫_ℂ).re)) x) :
    HasDerivAt (H Y) (-currentScore σ (Y u) G / (2*V A u)) u := by
  have he := q.endpoint hA
  have hI : EntropyIntegrable (law Y u) := entropyIntegrable_of_bounded_second_moment
    (ae_of_all _ he.range) he.integrable he.integrable₂
  obtain ⟨it,hh⟩ := entropy_deriv hs hi hc hp hb ht hI hc' hd
  have hv := V_pos hA u
  rw [integral_current hsign q.derivative q.regular q.positive (hb u (mem_of_mem_nhds hs))
    ig q.kinetic hj it, neg_div, mul_div_cancel_left₀ _ (by positivity)]
  exact hh

/-- The continuity equation in either representation. The sign is +1
for the position wave and -1 for its physical Fourier transform. -/
theorem current_pde {D : ℝ → E} {T : E} {v₀ : ℝ} (hv : 0 < v₀)
    (hf : HasDerivAt F (G x) x) (hg : HasDerivAt G (D x) x)
    (ht : T = ((σ : ℂ) * Complex.I / (4 * (v₀ : ℂ))) • (D x + (x : ℂ)^2 • F x)) :
    HasDerivAt (fun y => current σ (F y) (G y)) (-(2*v₀) * (2*(⟪F x,T⟫_ℂ).re)) x := by
  have hd := (Complex.imCLM.hasFDerivAt.comp_hasDerivAt x (hf.inner ℂ hg)).const_mul σ
  refine hd.congr_deriv ?_
  rw [ht, inner_smul_right, inner_add_right, inner_smul_right,
    inner_self_eq_norm_sq_to_K, inner_self_eq_norm_sq_to_K]
  simp [pow_two, div_eq_mul_inv, Complex.mul_re, Complex.mul_im]
  field_simp
  ring

/-- Local domination for the wave and its time derivative. -/
def Dominated (F T : ℝ → ℝ → E) (u : ℝ) : Prop :=
  ∃ (s : Set ℝ) (M : ℝ) (b : ℝ → ℝ), s ∈ 𝓝 u ∧ Integrable b ∧
    (∀ t ∈ s, ∀ x, ‖F t x‖ ≤ M) ∧ (∀ t ∈ s, ∀ x, ‖T t x‖ ≤ b x)

/-- Classical Schrödinger evolution after parametrization by covariance.
The measurements fix the variance and kinetic integral at each time. -/
structure Evolution (A σ : ℝ) (Y G D T : ℝ → ℝ → E) : Prop where
  measured : ∀ u, Measurement A u σ (Y u) (G u)
  gradient : ∀ u, Integrable (fun x => ‖G u x‖)
  second : ∀ u x, HasDerivAt (G u) (D u x) x
  time : ∀ u x, HasDerivAt (fun t => Y t x) (T u x) u
  continuous : ∀ u, Continuous (T u)
  equation : ∀ u x, T u x = ((σ : ℂ) * Complex.I / (4 * (V A u : ℂ))) •
    (D u x + (x : ℂ)^2 • Y u x)
  dominated : ∀ u, Dominated Y T u

variable {A : ℝ} {Y Z G₁ G₂ D₁ D₂ T₁ T₂ : ℝ → ℝ → E}

theorem Evolution.derivative (h : Evolution A σ Y G₁ D₁ T₁)
    (ha : 0 ≤ A) (hs : σ^2 = 1) (u : ℝ) :
    HasDerivAt (H Y) (-currentScore σ (Y u) (G₁ u) / (2 * V A u)) u := by
  obtain ⟨s, M, b, hn, hi, hb, hd⟩ := h.dominated u
  refine entropy_current ha hs (h.measured u) hn hi (fun t _ => ?_)
    (fun t _ => (h.measured t).positive) hb (fun t _ => h.time t) (h.continuous u) hd
    (h.gradient u) (fun x => ?_)
  · exact continuous_iff_continuousAt.mpr fun x => ((h.measured t).derivative x).continuousAt
  · exact current_pde (V_pos ha u) ((h.measured u).derivative x) (h.second u x) (h.equation u x)

/-- The differential comparison including the two endpoint limits. -/
theorem sharp (ha : 0 ≤ A) (c : ℝ) (hx : Evolution A 1 Y G₁ D₁ T₁)
    (hp : Evolution A (-1) Z G₂ D₂ T₂)
    (hu : vacEntropy ≤ H Y (min A c) + H Z (min A c)) :
    vacEntropy + Cov.G (m A c) ≤ H Y c + H Z c := by
  have dx := hx.derivative ha (by norm_num)
  have dp := hp.derivative ha (by norm_num)
  have path : WavePath A c Y Z G₁ G₂ :=
    ⟨fun u _ => ((dx u).add (dp u)).continuousAt.continuousWithinAt,
      hu, fun u _ => hx.measured u, fun u _ => hp.measured u,
      fun u _ => dx u, fun u _ => dp u⟩
  exact path.sharp ha BBM.positiveBBM

end JointEntropy.Transport
