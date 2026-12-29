import Conjectures.JointEntropy.EntropySeed
import Mathlib.MeasureTheory.Integral.DominatedConvergence

/-!
The small-coherence entropy integral. A reciprocal application of the cubic
inequality gives a matching upper bound. Only second moments of the two
perturbation coefficients are needed for the dominated convergence step.
-/

open Real MeasureTheory Filter Topology

namespace JointEntropy
noncomputable section

/-- Relative entropy integrand with its linear term removed. -/
def response (u : ℝ) : ℝ := (1+u) * log (1+u) - u

theorem response_bounds {u : ℝ} (hu : 0 < 1+u) :
    u^2 * (1/2 - u/6) ≤ response u ∧
    response u ≤ u^2 * (1/2 - u/(6*(1+u))) := by
  unfold response
  constructor
  · linarith only [cubic_entropy hu]
  · have h := cubic_entropy (inv_pos.mpr hu)
    rw [log_inv] at h
    field_simp at h ⊢
    linarith only [h]

theorem response_dom {u : ℝ} (hu : 0 < 1+u) : 0 ≤ response u ∧ response u ≤ u^2 := by
  unfold response
  have hl := mul_le_mul_of_nonneg_left (log_lower hu) hu.le
  rw [mul_sub, mul_one, mul_inv_cancel₀ hu.ne'] at hl
  have hh := mul_le_mul_of_nonneg_left (log_le_sub_one_of_pos hu) hu.le
  constructor <;> linarith only [hl, hh]

private theorem perturb_sq (a b : ℝ) {t : ℝ} (ht : 0 ≤ t) :
    (t*a + √t*b)^2 = t * (√t*a + b)^2 := by
  have he : t*a + √t*b = √t * (√t*a + b) := by
    rw [mul_add, ← mul_assoc, mul_self_sqrt ht]
  rw [he, mul_pow, sq_sqrt ht]

theorem tendsto_response (a b : ℝ) :
    Tendsto (fun t : ℝ => response (t*a + √t*b) / t) (𝓝[>] 0) (𝓝 (b^2 / 2)) := by
  let z := fun t : ℝ => t*a + √t*b
  let r := fun t : ℝ => √t*a + b
  have low : Tendsto (fun t => (r t)^2 * (1/2 - z t/6)) (𝓝[>] 0) (𝓝 (b^2 / 2)) := by
    have hc : ContinuousAt (fun t => (r t)^2 * (1/2 - z t/6)) 0 := by
      unfold r z
      fun_prop
    simpa [r, z, div_eq_mul_inv] using
      (tendsto_nhdsWithin_of_tendsto_nhds (s := Set.Ioi 0) hc.tendsto)
  have high : Tendsto (fun t => (r t)^2 * (1/2 - z t/(6*(1+z t))))
      (𝓝[>] 0) (𝓝 (b^2 / 2)) := by
    have hc : ContinuousAt (fun t => (r t)^2 * (1/2 - z t/(6*(1+z t)))) 0 := by
      unfold r z
      fun_prop (disch := norm_num)
    simpa [r, z, div_eq_mul_inv] using
      (tendsto_nhdsWithin_of_tendsto_nhds (s := Set.Ioi 0) hc.tendsto)
  have hz : ∀ᶠ t in 𝓝[>] (0:ℝ), 0 < 1 + z t := by
    have hc : ContinuousAt (fun t => 1 + z t) 0 := by unfold z; fun_prop
    exact (hc.tendsto.mono_left nhdsWithin_le_nhds).eventually_const_lt (by simp [z])
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' low high ?_ ?_
  · filter_upwards [hz, self_mem_nhdsWithin] with t hp ht
    have ht' : 0 < t := ht
    have h := (response_bounds hp).1
    rw [show (z t)^2 = t * (r t)^2 from perturb_sq a b ht'.le] at h
    apply (le_div_iff₀ ht').mpr
    change _ ≤ response (z t)
    linarith only [h]
  · filter_upwards [hz, self_mem_nhdsWithin] with t hp ht
    have ht' : 0 < t := ht
    have h := (response_bounds hp).2
    rw [show (z t)^2 = t * (r t)^2 from perturb_sq a b ht'.le] at h
    apply (div_le_iff₀ ht').mpr
    change response (z t) ≤ _
    linarith only [h]

private theorem scaled_response_bound (a b : ℝ) {g t : ℝ} (hg : 0 < g) (ht : 0 < t)
    (ht1 : t ≤ 1) (hz : 0 < 1 + (t*a + √t*b)) :
    ‖g * response (t*a + √t*b) / t‖ ≤ 2 * (g*a^2 + g*b^2) := by
  obtain ⟨hl, hh⟩ := response_dom hz
  rw [Real.norm_eq_abs, abs_of_nonneg (div_nonneg (mul_nonneg hg.le hl) ht.le)]
  calc
    _ ≤ g * (t*a + √t*b)^2 / t :=
      div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left hh hg.le) ht.le
    _ = g * (√t*a + b)^2 := by rw [perturb_sq a b ht.le]; field_simp
    _ ≤ _ := by
      have h : (√t*a + b)^2 ≤ 2*(a^2 + b^2) := by
        have hsq : (√t*a)^2 ≤ a^2 := by
          rw [mul_pow, sq_sqrt ht.le]
          exact mul_le_of_le_one_left (sq_nonneg a) ht1
        linarith only [hsq, sq_nonneg (√t*a - b)]
      linarith only [mul_le_mul_of_nonneg_left h hg.le]

/-- Dominated convergence for a Gaussian perturbation of orders t and √t.
The limit depends only on the √t term. -/
theorem tendsto_response_integral {a b : ℝ × ℝ → ℝ} (ca : Continuous a) (cb : Continuous b)
    (ia : Integrable (fun x => gauss x * a x ^ 2))
    (ib : Integrable (fun x => gauss x * b x ^ 2))
    (hz : ∀ᶠ t in 𝓝[>] (0:ℝ), ∀ x, 0 < 1 + (t*a x + √t*b x)) :
    Tendsto (fun t : ℝ => (∫ x, gauss x * response (t*a x + √t*b x)) / t)
      (𝓝[>] 0) (𝓝 ((∫ x, gauss x * b x ^ 2) / 2)) := by
  let f := fun (t : ℝ) (x : ℝ × ℝ) => gauss x * response (t*a x + √t*b x) / t
  let bound := fun x => 2 * (gauss x * a x ^ 2 + gauss x * b x ^ 2)
  have hc : Continuous response := by
    exact (continuous_mul_log.comp (continuous_const.add continuous_id')).sub continuous_id'
  have hm (t : ℝ) : AEStronglyMeasurable (f t) volume := by
    apply Continuous.aestronglyMeasurable
    unfold f gauss
    fun_prop
  have hb : ∀ᶠ t in 𝓝[>] (0:ℝ), ∀ᵐ x, ‖f t x‖ ≤ bound x := by
    filter_upwards [hz, Ioc_mem_nhdsGT (show (0:ℝ) < 1 by norm_num)] with t h ht
    exact ae_of_all _ fun x => scaled_response_bound _ _ (gauss_pos x) ht.1 ht.2 (h x)
  have hi : Integrable bound := (ia.add ib).const_mul 2
  have hl (x : ℝ × ℝ) : Tendsto (fun t => f t x) (𝓝[>] 0) (𝓝 (gauss x * b x ^ 2 / 2)) := by
    simpa only [f, ← mul_div_assoc] using (tendsto_response (a x) (b x)).const_mul (gauss x)
  have H := tendsto_integral_filter_of_dominated_convergence (F := f)
    (f := fun x => gauss x * b x ^ 2 / 2) bound (Eventually.of_forall hm) hb hi (ae_of_all _ hl)
  simpa only [f, integral_div] using H

/-- A perturbation of a Gaussian with a term of order t and a term of order √t. -/
def perturbedGauss (a b : ℝ × ℝ → ℝ) (t : ℝ) (x : ℝ × ℝ) : ℝ :=
  gauss x * (1 + (t*a x + √t*b x))

/-- The entropy identity, including absolute convergence, from two square moments. -/
theorem entropy_perturbation {a b : ℝ × ℝ → ℝ} (ca : Continuous a) (cb : Continuous b)
    (ia : Integrable (fun x => gauss x * a x ^ 2))
    (ib : Integrable (fun x => gauss x * b x ^ 2))
    {t r : ℝ} (ht : 0 < t) (ht1 : t ≤ 1) (hz : ∀ x, 0 < 1 + (t*a x + √t*b x))
    (hm : HasMoment (perturbedGauss a b t) 1)
    (hr : HasMoment (fun x => perturbedGauss a b t x * (x.1^2 + x.2^2)) r) :
    EntropyIntegrable (perturbedGauss a b t) ∧
    entropy (perturbedGauss a b t) =
      log π + r - (∫ x, gauss x * response (t*a x + √t*b x)) := by
  let z := fun x => t*a x + √t*b x
  have hc := cross_gauss hm hr
  have h1 : HasMoment (fun x => gauss x * z x) 0 := by
    have hg : HasMoment gauss 1 := ⟨gauss_integrable, gauss_integral⟩
    have h := hm.sub hg
    rw [sub_self] at h
    refine h.congr ?_
    intro x
    unfold z perturbedGauss
    ring
  have h2 : Integrable (fun x => gauss x * response (z x)) := by
    have cont : Continuous response :=
      (continuous_mul_log.comp (continuous_const.add continuous_id')).sub continuous_id'
    have hI : Integrable (fun x => t * (2 * (gauss x * a x ^ 2 + gauss x * b x ^ 2))) :=
      ((ia.add ib).const_mul 2).const_mul t
    refine hI.mono' ?_ (ae_of_all _ ?_)
    · apply Continuous.aestronglyMeasurable
      unfold z gauss
      fun_prop
    · intro x
      have hh := scaled_response_bound (a x) (b x) (gauss_pos x) ht ht1 (hz x)
      rw [norm_div, Real.norm_of_nonneg ht.le, div_le_iff₀ ht, mul_comm _ t] at hh
      exact hh
  have he : (fun x => -(perturbedGauss a b t x * log (perturbedGauss a b t x))) =
      fun x => -(perturbedGauss a b t x * log (gauss x)) -
        gauss x * z x - gauss x * response (z x) := by
    funext x
    unfold z perturbedGauss response
    rw [log_mul (gauss_pos _).ne' (hz _).ne']
    ring
  unfold EntropyIntegrable entropy
  rw [he]
  refine ⟨(hc.1.sub h1.1).sub h2, ?_⟩
  rw [integral_sub (hc.1.sub' h1.1) h2, integral_sub hc.1 h1.1, hc.2, h1.2, sub_zero]

/-- After normalization and the radial moment calculation, no entropy estimates
or integrability hypotheses beyond second moments of the coefficients remain. -/
theorem tendsto_entropy_perturbation {a b : ℝ × ℝ → ℝ} (ca : Continuous a) (cb : Continuous b)
    (ia : Integrable (fun x => gauss x * a x ^ 2))
    (ib : Integrable (fun x => gauss x * b x ^ 2)) {s : ℝ}
    (h : ∀ᶠ t in 𝓝[>] (0:ℝ), (∀ x, 0 < 1 + (t*a x + √t*b x)) ∧
      HasMoment (perturbedGauss a b t) 1 ∧
      HasMoment (fun x => perturbedGauss a b t x * (x.1^2 + x.2^2)) (1 + s*t)) :
    Tendsto (fun t => (log π + 1 - entropy (perturbedGauss a b t)) / t)
      (𝓝[>] 0) (𝓝 ((∫ x, gauss x * b x ^ 2) / 2 - s)) := by
  have hl := tendsto_response_integral ca cb ia ib (h.mono fun _ ht => ht.1)
  refine (hl.sub_const s).congr' ?_
  filter_upwards [h, Ioc_mem_nhdsGT (show (0:ℝ) < 1 by norm_num)] with t h₁ ht
  have he := entropy_perturbation ca cb ia ib ht.1 ht.2 h₁.1 h₁.2.1 h₁.2.2
  rw [he.2]
  have ht' : 0 < t := ht.1
  field_simp
  ring

private def seedA (x : ℝ × ℝ) : ℝ := A (x.1^2 + x.2^2)
private def seedB (x : ℝ × ℝ) : ℝ := √(14/3) * (x.1^3 - 3*x.1*x.2^2)

private theorem seedZ_split (t : ℝ) (x : ℝ × ℝ) :
    seedZ t x = t * seedA x + √t * seedB x := by
  unfold seedZ seedA seedB
  rw [Real.sqrt_mul (by norm_num : (0:ℝ) ≤ 14 / 3)]
  ring

private theorem seed_square_value {r : ℝ} (hr : 0 < r) :
    HasMoment (fun x => gauss x * (r * seedA x + seedB x)^2) (14 + 244*r^2) := by
  have h := (seedZ_second (sq_nonneg r)).const_mul ((r^2)⁻¹)
  have he : (r^2)⁻¹ * (14*r^2 + 244*(r^2)^2) = 14 + 244*r^2 := by field_simp
  rw [he] at h
  refine h.congr ?_
  intro x
  rw [seedZ_split, Real.sqrt_sq hr.le]
  field_simp

/-- Recover both coefficient moments by evaluating the quadratic at three
positive parameters. The polynomial moment formula holds for all t ≥ 0. -/
private theorem seed_coefficients :
    HasMoment (fun x => gauss x * seedA x ^ 2) 244 ∧
    HasMoment (fun x => gauss x * seedB x ^ 2) 14 := by
  have q1 := seed_square_value (show (0:ℝ) < 1 by norm_num)
  have q2 := seed_square_value (show (0:ℝ) < 2 by norm_num)
  have q3 := seed_square_value (show (0:ℝ) < 3 by norm_num)
  have ha := ((q3.sub (q2.const_mul 2)).add q1).const_mul (1/2)
  have hb := ((q1.sub q2).const_mul 3).add q3
  norm_num at ha hb
  exact ⟨ha.congr (by intro x; ring), hb.congr (by intro x; ring)⟩

/-- The undisplaced three-photon seed has joint entropy deficit t + o(t). -/
theorem tendsto_seed_deficit :
    Tendsto (fun t => (log π + 1 - entropy (seedW t)) / t) (𝓝[>] 0) (𝓝 1) := by
  have hw (t : ℝ) : perturbedGauss seedA seedB t = seedW t := by
    funext x
    unfold perturbedGauss seedW
    rw [seedZ_split]
  have h : ∀ᶠ t in 𝓝[>] (0:ℝ), (∀ x, 0 < 1 + (t*seedA x + √t*seedB x)) ∧
      HasMoment (perturbedGauss seedA seedB t) 1 ∧
      HasMoment (fun x => perturbedGauss seedA seedB t x * (x.1^2 + x.2^2)) (1 + 6*t) := by
    filter_upwards [Ioc_mem_nhdsGT (show 0 < T by norm_num [T])] with t ht
    rw [hw]
    refine ⟨?_, seedW_mass t, ?_⟩
    · intro x
      rw [← seedZ_split]
      exact seedZ_pos ht.1 ht.2 x
    · refine (gauss_radius.add (seedZ_radius t)).congr ?_
      intro x
      unfold seedW
      ring
  obtain ⟨ha, hb⟩ := seed_coefficients
  have hl := tendsto_entropy_perturbation (by unfold seedA A; fun_prop)
    (by unfold seedB; fun_prop) ha.1 hb.1 h
  simpa only [hw, hb.2, show (14:ℝ) / 2 - 6 = 1 by norm_num] using hl

/-- The entropy cost of the Bernoulli mixing weights t² and 1-t² is o(t). -/
theorem tendsto_binary_sq_div :
    Tendsto (fun t : ℝ => binary (t^2) / t) (𝓝[>] 0) (𝓝 0) := by
  have high : Tendsto (fun t : ℝ => t - 2*(t*log t)) (𝓝[>] 0) (𝓝 0) := by
    have hc : ContinuousAt (fun t : ℝ => t - 2*(t*log t)) 0 :=
      continuousAt_id.sub (continuousAt_const.mul continuous_mul_log.continuousAt)
    simpa using (tendsto_nhdsWithin_of_tendsto_nhds (s := Set.Ioi 0) hc.tendsto)
  have he : ∀ᶠ t : ℝ in 𝓝[>] 0, 0 < t ∧ t^2 < 1 := by
    filter_upwards [Ioc_mem_nhdsGT (show (0:ℝ) < 1/2 by norm_num)] with t ht
    exact ⟨ht.1, by nlinarith [ht.1, ht.2]⟩
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds high ?_ ?_
  · filter_upwards [he] with t ht
    have h := ht.2
    have hl := Real.log_nonpos (sq_nonneg t) h.le
    have hr := Real.log_nonpos (sub_pos.mpr h).le (sub_le_self 1 (sq_nonneg t))
    unfold binary
    exact div_nonneg (sub_nonneg.mpr (le_trans
      (mul_nonpos_of_nonneg_of_nonpos (sub_pos.mpr h).le hr)
      (mul_nonneg_of_nonpos_of_nonpos (neg_nonpos.mpr (sq_nonneg t)) hl))) ht.1.le
  · filter_upwards [he] with t ht
    have hx := sub_pos.mpr ht.2
    have h := mul_le_mul_of_nonneg_left (log_lower hx) hx.le
    rw [mul_sub, mul_one, mul_inv_cancel₀ hx.ne'] at h
    apply (div_le_iff₀ ht.1).mpr
    unfold binary
    rw [Real.log_pow, Nat.cast_ofNat]
    linarith only [h]

private theorem mixed_seed_bounds {t : ℝ} (ht : 0 < t) (h : t ≤ T) (d e : ℝ × ℝ) :
    let m := fun x => (1-t^2)*seedW t (x-d) + t^2*gauss (x-e)
    let v := log π + 1
    (1-t^2)*(v - entropy (seedW t)) - binary (t^2) ≤ v - entropy m ∧
    v - entropy m ≤ (1-t^2)*(v - entropy (seedW t)) := by
  have hp : 0 < t^2 := by positivity
  have hp1 : t^2 < 1 := by unfold T at h; nlinarith
  have ha := sub_pos.mpr hp1
  have Es := (entropy_seed ht h).1
  have Eg := entropy_gauss.1
  have hm := entropy_mix_shift hp hp1 (seedW_pos ht h) gauss_pos (seedW_mass t).1
    gauss_integrable (seedW_mass t).2 gauss_integral Es Eg d e
  rw [entropy_gauss.2] at hm
  let f := fun x => seedW t (x-d)
  let g := fun x => gauss (x-e)
  have Ef : EntropyIntegrable f := integrable_shift Es d
  have Eg' : EntropyIntegrable g := integrable_shift Eg e
  have hl (x : ℝ × ℝ) :
      (1-t^2)*(-(f x * log (f x))) + t^2 * (-(g x * log (g x))) ≤
        -(((1-t^2)*f x + t^2*g x) * log ((1-t^2)*f x + t^2*g x)) := by
    have hh := Real.concaveOn_negMulLog.2 (Set.mem_Ici.mpr (seedW_pos ht h (x-d)).le)
      (Set.mem_Ici.mpr (gauss_pos (x-e)).le) ha.le hp.le (sub_add_cancel 1 _)
    simpa only [smul_eq_mul, Real.negMulLog_eq_neg, f, g] using hh
  have hlow : (1-t^2)*entropy f + t^2*entropy g ≤
      entropy (fun x => (1-t^2)*seedW t (x-d) + t^2 * gauss (x-e)) := by
    unfold entropy
    rw [← integral_const_mul, ← integral_const_mul,
      ← integral_add (Ef.const_mul _) (Eg'.const_mul _)]
    exact integral_mono ((Ef.const_mul _).add (Eg'.const_mul _)) hm.1 hl
  unfold f g at hlow
  rw [entropy_shift, entropy_shift, entropy_gauss.2] at hlow
  dsimp only
  constructor <;> linarith only [hm.2, hlow]

/-- Arbitrary t-dependent displacements preserve the first-order joint deficit.
There is no uniform bound on the sizes of these displacements. -/
theorem tendsto_mixed_seed_deficit (d e : ℝ → ℝ × ℝ) :
    Tendsto (fun t => (log π + 1 -
      entropy (fun x => (1-t^2)*seedW t (x-d t) + t^2*gauss (x-e t))) / t)
      (𝓝[>] 0) (𝓝 1) := by
  have h1 : Tendsto (fun t : ℝ => 1 - t^2) (𝓝[>] 0) (𝓝 1) := by
    have hc : ContinuousAt (fun t : ℝ => 1 - t^2) 0 := by fun_prop
    simpa using (tendsto_nhdsWithin_of_tendsto_nhds (s := Set.Ioi 0) hc.tendsto)
  have high := h1.mul tendsto_seed_deficit
  rw [one_mul] at high
  have low := high.sub tendsto_binary_sq_div
  rw [sub_zero] at low
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' low high ?_ ?_
  · filter_upwards [Ioc_mem_nhdsGT (show 0 < T by norm_num [T])] with t ht
    rw [← mul_div_assoc, ← sub_div]
    exact div_le_div_of_nonneg_right (mixed_seed_bounds ht.1 ht.2 (d t) (e t)).1 ht.1.le
  · filter_upwards [Ioc_mem_nhdsGT (show 0 < T by norm_num [T])] with t ht
    rw [← mul_div_assoc]
    exact div_le_div_of_nonneg_right (mixed_seed_bounds ht.1 ht.2 (d t) (e t)).2 ht.1.le

end
end JointEntropy
