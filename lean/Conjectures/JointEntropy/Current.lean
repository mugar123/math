import Conjectures.JointEntropy.MetaDomain
import Conjectures.JointEntropy.Comparison

/-! Section 3. The velocity and score in this module are multiplied by
the square root of the measured density. The resulting real L² vectors
give all the moments in the comparison by unweighted inner products. -/

open Real MeasureTheory InnerProductSpace
open scoped InnerProductSpace
noncomputable section
namespace JointEntropy.Current

/-- Project the current and score off the position coordinate. The pair
`(p,z)` gives the scaled derivative and Fisher excess in Section 3. -/
theorem semicircle {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H]
    (y b s : H) {V u A z p : ℝ} (hV : 0 < V)
    (hyy : ⟪y,y⟫_ℝ = V) (hyb : ⟪y,b⟫_ℝ = u) (hys : ⟪y,s⟫_ℝ = -1)
    (hk : ⟪b,b⟫_ℝ + ⟪s,s⟫_ℝ/4 ≤ V) (hA : A = V^2-u^2-1/4)
    (hz : z = (V * ⟪s,s⟫_ℝ-1)/2) (hp : p = V * ⟪b,s⟫_ℝ+u) :
    0 ≤ z ∧ z ≤ 2*A ∧ p^2 + (z-A)^2 ≤ A^2 := by
  let B := V • b - u • y
  let S := V • s + y
  have hb := real_inner_comm y b
  have hs := real_inner_comm y s
  have hB : ⟪B,B⟫_ℝ ≤ V*(A-z/2) := by
    unfold B
    simp only [inner_sub_left, inner_sub_right, real_inner_smul_left,
      real_inner_smul_right, hb, hyy, hyb, hA, hz]
    linear_combination V^2 * hk
  have hS : ⟪S,S⟫_ℝ = 2*V*z := by
    unfold S
    simp only [inner_add_left, inner_add_right, real_inner_smul_left,
      real_inner_smul_right, hs, hyy, hys, hz]
    ring
  have hBS : ⟪B,S⟫_ℝ = V*p := by
    unfold B S
    simp only [inner_sub_left, inner_add_right, real_inner_smul_left,
      real_inner_smul_right, hb, hyy, hys, hyb, hp]
    ring
  have nn (x : H) : 0 ≤ ⟪x,x⟫_ℝ := by rw [real_inner_self_eq_norm_sq]; positivity
  have hc := (real_inner_mul_inner_self_le B S).trans (mul_le_mul_of_nonneg_right hB (nn S))
  rw [hBS,hS] at hc
  refine ⟨nonneg_of_mul_nonneg_right (hS ▸ nn S) (by positivity : 0 < 2*V), ?_, ?_⟩
  · linarith [nonneg_of_mul_nonneg_right ((nn B).trans hB) hV]
  · apply le_of_mul_le_mul_left _ (by positivity : 0 < V^2)
    linarith only [hc]

section Pointwise
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

def velocity (σ : ℝ) (f g : E) := σ * (⟪f,g⟫_ℂ).im / ‖f‖
def score (f g : E) := 2 * (⟪f,g⟫_ℂ).re / ‖f‖

/-- Pointwise complex Cauchy-Schwarz, for either choice of sign. -/
theorem pointwise {σ : ℝ} (hσ : σ^2 = 1) (f g : E) :
    (velocity σ f g)^2 + (score f g)^2/4 ≤ ‖g‖^2 := by
  by_cases hf : ‖f‖ = 0
  · simp only [velocity,score,hf,div_zero]
    nlinarith [sq_nonneg ‖g‖]
  have hh := (sq_le_sq₀ (by positivity) (by positivity)).mpr
    (norm_inner_le_norm (𝕜 := ℂ) f g)
  rw [Complex.sq_norm, Complex.normSq_apply, mul_pow] at hh
  rw [velocity, score, div_pow, mul_pow, hσ, div_pow]
  field_simp
  linarith only [hh]

variable {F : ℝ → E} {G : E} {x : ℝ}

theorem density_deriv (h : HasDerivAt F G x) :
    HasDerivAt (fun t => ‖F t‖^2) (2 * (⟪F x,G⟫_ℂ).re) x := by
  let : InnerProductSpace ℝ E := InnerProductSpace.rclikeToReal ℂ E
  exact h.norm_sq

/-- The L² score is the logarithmic derivative times the density amplitude. -/
theorem score_log (h : HasDerivAt F G x) (hx : 0 < ‖F x‖) :
    score (F x) G = ‖F x‖ * deriv (fun t => log (‖F t‖^2)) x := by
  rw [((density_deriv h).log (by positivity)).deriv, score]
  field_simp

end Pointwise

/-- A real L² inner product in terms of the original representatives. -/
lemma pairing {b s : ℝ → ℝ} (hb : MemLp b 2 volume) (hs : MemLp s 2 volume) :
    ⟪hb.toLp b, hs.toLp s⟫_ℝ = ∫ x, b x * s x := by
  rw [L2.inner_def]
  apply integral_congr_ae
  filter_upwards [hb.coeFn_toLp, hs.coeFn_toLp] with x hx hx'
  rw [hx, hx', Real.inner_apply]

lemma pair_sq {b : ℝ → ℝ} (hb : MemLp b 2 volume) :
    ⟪hb.toLp b,hb.toLp b⟫_ℝ = ∫ x, (b x)^2 := by
  simp only [pairing, sq]

/-- A pointwise bound by kinetic energy both ensures square integrability
and gives the sharp integrated estimate. -/
lemma integrated {b s k : ℝ → ℝ} {V : ℝ}
    (hb : AEStronglyMeasurable b volume) (hs : AEStronglyMeasurable s volume)
    (hk : Integrable k) (hle : (∫ x, k x) ≤ V)
    (h : ∀ x, (b x)^2+(s x)^2/4 ≤ k x) :
    MemLp b 2 volume ∧ MemLp s 2 volume ∧
      (∫ x, (b x)^2) + (∫ x, (s x)^2)/4 ≤ V := by
  have hB : Integrable fun x => (b x)^2 := by
    apply hk.mono' (hb.pow 2)
    filter_upwards with x
    rw [Real.norm_eq_abs, abs_of_nonneg (sq_nonneg _), Pi.pow_apply]
    linarith [h x, sq_nonneg (s x)]
  have hS : Integrable fun x => (s x)^2 := by
    apply (hk.const_mul 4).mono' (hs.pow 2)
    filter_upwards with x
    rw [Real.norm_eq_abs, abs_of_nonneg (sq_nonneg _), Pi.pow_apply]
    linarith [h x, sq_nonneg (b x)]
  refine ⟨(memLp_two_iff_integrable_sq hb).mpr hB,
    (memLp_two_iff_integrable_sq hs).mpr hS, ?_⟩
  have hh := (integral_mono (hB.add (hS.div_const 4)) hk h).trans hle
  erw [integral_add hB (hS.div_const 4), integral_div] at hh
  exact hh

/-- The score moment follows by an integration by parts on the line.
The product of coordinate and density is integrable by the two L² hypotheses. -/
lemma score_moment {a y s : ℝ → ℝ} (ha : MemLp a 2 volume)
    (hy : MemLp y 2 volume) (hs : MemLp s 2 volume) (hm : (∫ x, (a x)^2) = 1)
    (h : ∀ x, HasDerivAt (fun x => y x * a x) ((a x)^2 + y x*s x) x) :
    (∫ x, y x * s x) = -1 := by
  have hi := (memLp_two_iff_integrable_sq ha.aestronglyMeasurable).mp ha
  have hh := integral_eq_zero_of_hasDerivAt_of_integrable h
    (hi.add (hy.integrable_mul hs)) (hy.integrable_mul ha)
  erw [integral_add hi (hy.integrable_mul hs),hm] at hh
  simp only [Pi.mul_apply] at hh
  linarith

/-- The scaled semicircle bound in Section 3 from the actual current,
score and coordinate integrals. The entropy derivative is treated below. -/
theorem integral_semicircle {y b s k : ℝ → ℝ} {V u A z p : ℝ}
    (hy : MemLp y 2 volume)
    (hb : AEStronglyMeasurable b volume) (hs : AEStronglyMeasurable s volume)
    (hk : Integrable k) (hle : (∫ x, k x) ≤ V)
    (h : ∀ x, (b x)^2+(s x)^2/4 ≤ k x) (hV : 0 < V)
    (hyy : (∫ x, (y x)^2) = V) (hyb : (∫ x, y x*b x) = u) (hys : (∫ x, y x*s x) = -1)
    (hA : A = V^2-u^2-1/4) (hz : z = (V * (∫ x, (s x)^2)-1)/2)
    (hp : p = V * (∫ x, b x*s x)+u) :
    Integrable (fun x => b x*s x) ∧ 0 ≤ z ∧ z ≤ 2*A ∧ p^2 + (z-A)^2 ≤ A^2 := by
  obtain ⟨hB,hS,hK⟩ := integrated hb hs hk hle h
  refine ⟨hB.integrable_mul hS, ?_⟩
  exact semicircle (hy.toLp y) (hB.toLp b) (hS.toLp s) hV
    ((pair_sq hy).trans hyy) ((pairing hy hB).trans hyb) ((pairing hy hS).trans hys)
    (by rw [pair_sq,pair_sq]; exact hK) hA (by rw [pair_sq]; exact hz)
    (by rw [pairing]; exact hp)

/-- The hypotheses left on a single measured density are its normalization,
second moment, integrated current and kinetic bound. All current and score
integrability and the score integration-by-parts identity are consequences. -/
theorem wave_semicircle {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    {F G : ℝ → E} {σ V u A z p : ℝ}
    (hσ : σ^2 = 1) (hd : ∀ x, HasDerivAt F (G x) x) (hg : Continuous G)
    (hf : ∀ x, 0 < ‖F x‖)
    (ha : MemLp (fun x => ‖F x‖) 2 volume)
    (hy : MemLp (fun x => x*‖F x‖) 2 volume)
    (hm : (∫ x, ‖F x‖^2) = 1) (hV : 0 < V)
    (hyy : (∫ x, (x*‖F x‖)^2) = V)
    (hyb : (∫ x, x*(σ*(⟪F x,G x⟫_ℂ).im)) = u)
    (hk : Integrable (fun x => ‖G x‖^2)) (hle : (∫ x, ‖G x‖^2) ≤ V)
    (hA : A = V^2-u^2-1/4)
    (hz : z = (V*(∫ x, (score (F x) (G x))^2)-1)/2)
    (hp : p = V*(∫ x, velocity σ (F x) (G x)*score (F x) (G x))+u) :
    Integrable (fun x => velocity σ (F x) (G x)*score (F x) (G x)) ∧
      0 ≤ z ∧ z ≤ 2*A ∧ p^2 + (z-A)^2 ≤ A^2 := by
  let b := fun x => velocity σ (F x) (G x)
  let s := fun x => score (F x) (G x)
  have hc : Continuous F := continuous_iff_continuousAt.mpr fun x => (hd x).continuousAt
  have cb : Continuous b := by
    unfold b velocity
    exact ((continuous_const (y:=σ)).mul (Complex.continuous_im.comp (hc.inner (𝕜 := ℂ) hg))).div hc.norm (fun x => (hf x).ne')
  have cs : Continuous s := by
    unfold s score
    exact ((continuous_const (y:=(2:ℝ))).mul (Complex.continuous_re.comp (hc.inner (𝕜 := ℂ) hg))).div hc.norm (fun x => (hf x).ne')
  have hi : ∀ x, (b x)^2 + (s x)^2/4 ≤ ‖G x‖^2 := fun x => pointwise hσ _ _
  obtain ⟨_,hs,_⟩ := integrated cb.aestronglyMeasurable cs.aestronglyMeasurable hk hle hi
  refine integral_semicircle hy cb.aestronglyMeasurable cs.aestronglyMeasurable
    hk hle hi hV hyy ?_ ?_ hA hz hp
  · refine Eq.trans (integral_congr_ae (ae_of_all _ fun x => ?_)) hyb
    have hx := hf x
    unfold velocity
    field_simp
  · apply score_moment ha hy hs hm
    intro x
    have hx := hf x
    have h := (hasDerivAt_id' x).fun_mul (density_deriv (hd x))
    simp only [mul_assoc, ← sq]
    refine h.congr_deriv ?_
    unfold s score
    field_simp

/-- Convert the entropy derivative identity and the variance derivative
to the scaled derivative in the semicircle estimate. -/
theorem deficit_deriv {v h : ℝ → ℝ} {u K p : ℝ} (hv : 0 < v u)
    (dv : HasDerivAt v (u/v u) u) (dh : HasDerivAt h (-K/(2*v u)) u)
    (hp : p = v u*K+u) :
    HasDerivAt (fun r => log (2*π*exp 1*v r)/2 - h r) (p/(2*(v u)^2)) u := by
  refine ((((dv.const_mul (2*π*exp 1)).log (by positivity)).div_const 2).sub dh).congr_deriv ?_
  rw [hp]
  field_simp
  ring




end JointEntropy.Current
