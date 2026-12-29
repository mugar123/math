import Conjectures.JointEntropy.HighEntropy

/-!
The scalar response and radial envelope in the fixed-level expansion.
Evaluate the phase-plane bound on the positive position axis to get the
polynomial estimate on the whole nonnegative ray.
-/

open Real MeasureTheory Filter Topology
noncomputable section
namespace JointEntropy.High

theorem scalar_response_limit :
    Tendsto (fun u : ℝ => response u / u^2) (𝓝[≠] 0) (𝓝 (1/2)) := by
  have ht : Tendsto (fun u : ℝ => u) (𝓝[≠] 0) (𝓝 0) := nhdsWithin_le_nhds
  have hp := (ht.const_add 1).eventually_const_lt (show (0:ℝ) < 1+0 by norm_num)
  have hl := (ht.div_const 6).const_sub (1/2)
  have hu := (ht.div ((ht.const_add 1).const_mul 6) (by norm_num)).const_sub (1/2)
  simp only [zero_div, sub_zero] at hl hu
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' hl hu ?_ ?_
  · filter_upwards [hp, self_mem_nhdsWithin] with u hu hn
    rw [le_div_iff₀ (sq_pos_of_ne_zero (show u ≠ 0 from hn)),mul_comm]
    exact (response_bounds hu).1
  · filter_upwards [hp, self_mem_nhdsWithin] with u hu hn
    rw [div_le_iff₀ (sq_pos_of_ne_zero (show u ≠ 0 from hn)),mul_comm]
    exact (response_bounds hu).2

def window (K : ℝ) := 1/(30*(K+1))

theorem radial_polynomial_bound {n : ℕ} (hn : 0 < n) :
    ∃ K : ℝ, 0 ≤ K ∧ ∀ r : ℝ, 0 ≤ r →
      -K ≤ (-1)^n * laguerre n (2*r) - 1 - 15/16 * (q n r)^2 := by
  obtain ⟨K,hK,hb⟩ := radial_bound hn
  refine ⟨K,hK,?_⟩
  intro r hr
  have hr' : R (√r,0) = r := by simp [R,Real.sq_sqrt hr]
  have ha : angle (√r,0) = 0 := by
    simp [angle,Complex.arg_ofReal_of_nonneg (sqrt_nonneg r)]
  have he := hb (√r,0)
  rw [interference_eq, hr', ha, mul_zero, cos_zero, mul_one] at he
  change _ ≤ diag n (2*R (√r,0))-1 at he
  rw [hr',diag] at he
  linarith only [he]

/-- The same K controls every radius and the positivity window for every angle. -/
theorem uniform_window {n : ℕ} (hn : 0 < n) :
    ∃ K : ℝ, 0 ≤ K ∧
      (∀ r : ℝ, 0 ≤ r → -K ≤ (-1)^n * laguerre n (2*r) - 1 - 15/16*(q n r)^2) ∧
      0 < window K ∧ window K < 1/8 ∧ window K * K < 1/15 ∧
      ∀ t : ℝ, 0 < t → t < window K → ∀ z,
        0 < 1/15-t*K ∧ 1/15-t*K ≤ 1 + highZ n t z ∧ 0 < highW n t z := by
  obtain ⟨K,hK,hb⟩ := radial_polynomial_bound hn
  have hw : 0 < window K := by unfold window; positivity
  have hp : window K * K < 1/15 := by
    rw [window,div_mul_eq_mul_div,div_lt_div_iff₀ (by positivity) (by norm_num)]
    linarith only [hK]
  refine ⟨K,hK,hb,hw,?_,hp,?_⟩
  · rw [window,div_lt_div_iff₀ (by positivity) (by norm_num)]
    linarith only [hK]
  intro t ht hs z
  have hl : 0 < 1/15-t*K :=
    sub_pos.mpr ((mul_le_mul_of_nonneg_right hs.le hK).trans_lt hp)
  have hr : 15/16*(interference n z)^2 - K ≤ radial n z := by
    have hu := hb (R z) (R_nonneg _)
    rw [q_sq n (R_nonneg _)] at hu
    change _ ≤ (-1)^n * laguerre n (2*R z)-1
    linarith only [hu,interference_sq_le n z]
  have he : 1/15-t*K ≤ 1 + highZ n t z := by
    have ha := sq_nonneg (√(7*t/8)*interference n z + 14/15)
    rw [add_sq, mul_pow, Real.sq_sqrt (by positivity : 0 ≤ 7*t/8)] at ha
    unfold highZ
    linarith only [ha, mul_le_mul_of_nonneg_left hr ht.le]
  exact ⟨hl,he,mul_pos (gauss_pos _) (hl.trans_le he)⟩

/-- A polynomial of the squared radius alone, including the worst angle. -/
def radialEnvelope (n : ℕ) (r : ℝ) :=
  2 * ((diag n (2*r)-1)^2 + 4*(7/8)*((2*r)^n / (n.factorial:ℝ)))

theorem envelope_poly (n : ℕ) : RadPoly (radialEnvelope n) := by
  have h : RadPoly (fun r : ℝ => (2*r)^n / (n.factorial:ℝ)) := by
    have hp : RadPoly (fun r : ℝ => (2*r)^n) := by
      induction n with
      | zero => simpa only [pow_zero] using RadPoly.const 1
      | succ k ih => simpa only [pow_succ', mul_assoc] using ih.shift.scale 2
    simpa only [div_eq_mul_inv, mul_comm _ (n.factorial:ℝ)⁻¹] using hp.scale (n.factorial:ℝ)⁻¹
  have hd := (diag_poly n).sub (RadPoly.const 1)
  unfold radialEnvelope
  simpa only [sq] using ((hd.mul hd).add (h.scale (4*(7/8)))).scale 2

theorem envelope_integrable (n : ℕ) :
    Integrable (fun z => gauss z * radialEnvelope n (R z)) :=
  (envelope_poly n).integral

theorem envelope_bound (n : ℕ) {t : ℝ} (ht : 0 < t) (ht1 : t ≤ 1)
    (z : ℝ × ℝ) (hz : 0 < 1 + highZ n t z) :
    ‖gauss z * response (highZ n t z) / t‖ ≤ gauss z * radialEnvelope n (R z) := by
  have hg := gauss_pos z
  obtain ⟨hl,hu⟩ := response_dom hz
  have hb : (highZ n t z)^2 ≤ radialEnvelope n (R z) * t := by
    have hr : (t*radial n z)^2 ≤ t * (radial n z)^2 := by
      rw [mul_pow]
      exact mul_le_mul_of_nonneg_right (by nlinarith) (sq_nonneg _)
    have hi : (2*√(7*t/8)*interference n z)^2 ≤
        4*(7/8)*((2*R z)^n / (n.factorial:ℝ)) * t := by
      rw [mul_pow, mul_pow, Real.sq_sqrt (by positivity : 0 ≤ 7*t/8)]
      linarith only [mul_le_mul_of_nonneg_left (interference_sq_le n z) ht.le]
    change (t*radial n z + 2*√(7*t/8)*interference n z)^2 ≤
      2*((radial n z)^2+4*(7/8)*((2*R z)^n / (n.factorial:ℝ))) * t
    linarith only [hr,hi,sq_nonneg (t*radial n z - 2*√(7*t/8)*interference n z)]
  rw [Real.norm_eq_abs,abs_of_nonneg (div_nonneg (mul_nonneg hg.le hl) ht.le),
    div_le_iff₀ ht, mul_assoc]
  exact mul_le_mul_of_nonneg_left (hu.trans hb) hg.le

/-- Dominated convergence with the radial polynomial above gives κ 2^n. -/
theorem radial_dominated_limit {n : ℕ} (hn : 0 < n) :
    Tendsto (fun t => (∫ z, gauss z * response (highZ n t z)) / t)
      (𝓝[>] 0) (𝓝 (7/8 * 2^n)) := by
  let f := fun (t : ℝ) (z : ℝ × ℝ) => gauss z * response (highZ n t z) / t
  have hc : Continuous response :=
    (continuous_mul_log.comp (continuous_const.add continuous_id')).sub continuous_id'
  have hm (t : ℝ) : AEStronglyMeasurable (f t) volume := by
    apply Continuous.aestronglyMeasurable
    simp only [f,gauss,highZ_split]
    fun_prop
  obtain ⟨K,_,_,hp,hq,_,hb⟩ := uniform_window hn
  have hv : ∀ᶠ t : ℝ in 𝓝[>] 0, ∀ᵐ z, ‖f t z‖ ≤ gauss z * radialEnvelope n (R z) := by
    filter_upwards [Ioo_mem_nhdsGT hp] with t ht
    refine ae_of_all _ fun z => envelope_bound n ht.1
      (ht.2.trans_le (hq.le.trans (by norm_num))).le z ?_
    have hi := hb t ht.1 ht.2 z
    exact hi.1.trans_le hi.2.1
  have hl (z : ℝ × ℝ) : Tendsto (fun t => f t z) (𝓝[>] 0) (𝓝 (gauss z * harmonic n z^2/2)) := by
    simpa only [f,highZ_split,← mul_div_assoc] using
      (tendsto_response (radial n z) (harmonic n z)).const_mul (gauss z)
  have he := tendsto_integral_filter_of_dominated_convergence (F := f)
    (f := fun z => gauss z * harmonic n z^2 / 2) (fun z => gauss z * radialEnvelope n (R z))
    (Eventually.of_forall hm) hv (envelope_integrable n) (ae_of_all _ hl)
  simpa only [f,integral_div,(harmonic_sq hn).2,show (7/8*2^(n+1):ℝ)/2 = 7/8*2^n by ring]
    using he

theorem coherence_ratio {t : ℝ} (ht : 0 < t) : (√(7*t/8))^2 / t = 7/8 := by
  rw [sq_sqrt (by positivity)]
  field_simp

/-- The fixed-level small-o statement follows using the radial domination. -/
theorem high_expansion {n : ℕ} (hn : 3 ≤ n) :
    (fun t => wignerDeficit (highW n t) - (7/8*2^n-2*n)*t)
      =o[𝓝[>] 0] (fun t : ℝ => t) := by
  have hn' : 0 < n := by omega
  have h := (radial_dominated_limit hn').sub_const (7/8*2^n)
  rw [sub_self] at h
  apply (Asymptotics.isLittleO_iff_tendsto' ?_).mpr
  · apply h.congr'
    filter_upwards [high_data hn,Ioc_mem_nhdsGT (show (0:ℝ) < 1 by norm_num)] with t hh ht
    have he := entropy_perturbation (continuous_radial n) (continuous_harmonic n)
      (radial_sq_integrable n) (harmonic_sq hn').1 ht.1 ht.2 hh.1 hh.2.1 hh.2.2
    have hp : 0 < t := ht.1
    rw [wignerDeficit,vacEntropy,← highW_split,he.2]
    simp_rw [highZ_split]
    field_simp
    ring
  · filter_upwards [self_mem_nhdsWithin] with t ht
    exact fun ht0 => ((show 0 < t from ht).ne' ht0).elim

end JointEntropy.High
