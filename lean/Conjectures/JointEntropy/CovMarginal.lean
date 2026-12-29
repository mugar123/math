import Conjectures.JointEntropy.CovQuantum

/-! All transformed components obey the fixed-variance entropy bound. The
dominating weights may depend on the fixed coordinate of a slice. -/

open Real MeasureTheory
noncomputable section
namespace JointEntropy.Cov

private theorem positive_integral {f : ℝ → ℝ} (hf : ∀ x, 0 < f x) (hi : Integrable f) :
    0 < (∫ x, f x) := by
  have hu : Function.support f = Set.univ := Set.eq_univ_of_forall (fun x => (hf x).ne')
  rw [integral_pos_iff_support_of_nonneg (fun x => (hf x).le) hi, hu]
  simp

/-- Cauchy–Schwarz against a conditional density, proved by integrating a square. -/
private theorem weighted_square_integral {f g b : ℝ → ℝ} (hi : Integrable f)
    (hg : ∀ y, 0 < g y) (ig : Integrable g) (mg : (∫ y, g y) = 1)
    (hb : Integrable b) (h : ∀ y, f y ^ 2 ≤ g y * b y) :
    (∫ y, f y)^2 ≤ ∫ y, b y := by
  let m := ∫ y, f y
  have hp (y : ℝ) : 2*m*f y ≤ m^2*g y + b y := by
    apply le_of_mul_le_mul_left _ (hg y)
    linarith only [h y, sq_nonneg (m*g y - f y)]
  have he := integral_mono (hi.const_mul (2*m))
    (show Integrable (fun y => m^2*g y + b y) from (ig.const_mul _).add hb) hp
  rw [integral_add (ig.const_mul _) hb, integral_const_mul, integral_const_mul,
    mg] at he
  unfold m at he
  linarith only [he]

private theorem left_bound {s : ℝ} (hs : 0 < s) {w b : ℝ × ℝ → ℝ} {g : ℝ → ℝ → ℝ}
    (hw : ∀ z, 0 < w z) (hi : ∀ x, Integrable (fun y => w (x,y)))
    (hm : HasMoment w 1) (hx : HasMoment (fun z => w z * z.1^2) (s/2))
    (hg : ∀ x y, 0 < g x y) (ig : ∀ x, Integrable (g x)) (mg : ∀ x, (∫ y, g x y) = 1)
    (hb : Integrable b) (h : ∀ z, w z ^ 2 ≤ g z.1 z.2 * b z) :
    MarginalBound (fun x => ∫ y, w (x,y)) s := by
  let m := fun x => ∫ y, w (x,y)
  have hp (x : ℝ) : 0 < m x := positive_integral (fun y => hw (x,y)) (hi x)
  obtain ⟨Iw, mw⟩ := hm
  obtain ⟨Ix, mx⟩ := hx
  rw [Measure.volume_eq_prod] at Iw mw Ix mx hb
  have Im : Integrable m := Iw.integral_prod_left
  have mm : (∫ x, m x) = 1 := (integral_prod w Iw).symm.trans mw
  have Imx : Integrable (fun x => m x * x^2) := by
    simpa only [m, integral_mul_const] using Ix.integral_prod_left
  have mmx : (∫ x, m x * x^2) = s / 2 := by
    rw [integral_prod _ Ix] at mx
    simpa only [m, integral_mul_const] using mx
  have Im2 : Integrable (fun x => m x ^ 2) := by
    refine hb.integral_prod_left.mono_nonneg ?_ (ae_of_all _ fun x => sq_nonneg _) ?_
    · simpa only [sq, Pi.mul_def] using Im.aestronglyMeasurable.mul Im.aestronglyMeasurable
    · filter_upwards [hb.prod_right_ae] with x hx
      exact weighted_square_integral (hi x) (hg x) (ig x) (mg x) hx (fun y => h (x,y))
  have he := entropy_gaussian hs hp Im mm Im2 Imx mmx
  exact ⟨hp, Im, mm, he.1, he.2⟩

private def major (t r : ℝ) (z : ℝ × ℝ) : ℝ :=
  (r⁻¹ / √π) * (gauss z * (1 + seedZ t z)^2)

private theorem major_int {a t : ℝ} (ha : 0 < a) (ht : 0 ≤ t) (b r : ℝ) :
    Integrable (fun z => major t r (body a b z)) := by
  have hi := (gauss_integrable.add ((seedZ_first t).1.const_mul 2)).add (seedZ_second ht).1
  have hj : Integrable (major t r) := by
    refine (hi.const_mul (r⁻¹ / √π)).congr (ae_of_all _ fun z => ?_)
    simp only [Pi.add_apply, major]
    ring
  exact ((body_preserving ha b).integrable_comp hj.aestronglyMeasurable).mpr hj

private theorem major_bound (t : ℝ) {r x y : ℝ} (hr : 0 < r) (z : ℝ × ℝ)
    (h : gauss z = g1 x * g1 y) : seedW t z ^ 2 ≤ r * g1 y * major t r z := by
  have hu : g1 x ≤ 1 / √π := div_le_div_of_nonneg_right
    (exp_le_one_iff.mpr (neg_nonpos.mpr (sq_nonneg _))) (sqrt_nonneg _)
  have hlo := mul_nonneg (g1_pos y).le
    (mul_nonneg (gauss_pos z).le (sq_nonneg (1 + seedZ t z)))
  calc
    _ = g1 x * (g1 y * (gauss z * (1 + seedZ t z)^2)) := by rw [seedW,h]; ring
    _ ≤ (1 / √π) * (g1 y * (gauss z * (1 + seedZ t z)^2)) :=
      mul_le_mul_of_nonneg_right hu hlo
    _ = _ := by unfold major; field_simp

private theorem flip_integrable {f : ℝ × ℝ → ℝ} (h : Integrable f) :
    Integrable (fun z : ℝ × ℝ => f z.swap) := by
  rw [Measure.volume_eq_prod] at h ⊢
  exact h.swap

private theorem flip_moment {f : ℝ × ℝ → ℝ} {a : ℝ} (h : HasMoment f a) :
    HasMoment (fun z : ℝ × ℝ => f z.swap) a := by
  refine ⟨flip_integrable h.1, ?_⟩
  rw [← h.2, Measure.volume_eq_prod, integral_prod_swap]

theorem component_bound_x {a t : ℝ} (ha : 0 < a) (ht : 0 ≤ t) (h : t ≤ T) (b : ℝ) :
    MarginalBound (posLaw (component a b t)) ((1+6*t)*sx a) := by
  let g (x p : ℝ) := a⁻¹*g1 (a⁻¹*p-b*x)
  have hm := component_moments ha b t
  have hp := sx_pos ha
  refine left_bound (g := g) (by positivity) (component_pos ht h a b) (component_slice_x ha b t)
    hm.mass ?_ (fun _ _ => mul_pos (inv_pos.mpr ha) (g1_pos _)) ?_ ?_
    (major_int ha ht b a⁻¹) (fun z => major_bound _ (inv_pos.mpr ha) _ (gauss_eq_g1_mul_g1 _))
  · rw [show (1+6*t)*sx a/2 = (1/2+3*t)*sx a by ring]
    exact hm.xx
  · intro x
    exact ((g1_integrable.comp_sub_right (b*x)).comp_mul_left' (inv_ne_zero ha.ne')).const_mul _
  · intro x
    unfold g
    rw [integral_const_mul, Measure.integral_comp_mul_left (fun y => g1 (y-b*x)),
      integral_sub_right_eq_self, g1_integral, inv_inv, abs_of_pos ha, smul_eq_mul, mul_one,
      inv_mul_cancel₀ ha.ne']

theorem component_bound_p {a t : ℝ} (ha : 0 < a) (ht : 0 ≤ t) (h : t ≤ T) (b : ℝ) :
    MarginalBound (momLaw (component a b t)) ((1+6*t)*sy a b) := by
  let g (_ x : ℝ) := a*g1 (a*x)
  have hm := component_moments ha b t
  have hp := sy_pos ha b
  refine left_bound (w := fun z => component a b t z.swap) (g := g) (by positivity)
    (fun z => component_pos ht h a b z.swap) (component_slice_p ha ht h b)
    (flip_moment hm.mass) ?_ (fun _ _ => mul_pos ha (g1_pos _))
    (fun _ => (g1_integrable.comp_mul_left' ha.ne').const_mul _) ?_
    (flip_integrable (major_int ha ht b a)) ?_
  · rw [show (1+6*t)*sy a b/2 = (1/2+3*t)*sy a b by ring]
    exact flip_moment hm.pp
  · intro p
    unfold g
    rw [integral_const_mul, Measure.integral_comp_mul_left, g1_integral,
      abs_of_pos (inv_pos.mpr ha), smul_eq_mul, mul_one, mul_inv_cancel₀ ha.ne']
  · intro z
    exact major_bound _ ha (body a b z.swap) ((gauss_eq_g1_mul_g1 _).trans (mul_comm _ _))

private lemma mix_line {f g : ℝ → ℝ} (hf : Integrable f) (hg : Integrable g) (p d e : ℝ) :
    (∫ x, ((1-p)*f (x-d) + p*g (x-e))) = (1-p)*(∫ x, f x) + p*(∫ x, g x) := by
  rw [integral_add ((integrable_shift hf d).const_mul _) ((integrable_shift hg e).const_mul _),
    integral_const_mul, integral_const_mul, integral_sub_right_eq_self, integral_sub_right_eq_self]

theorem mixture_x {a : ℝ} (ha : 0 < a) (b t : ℝ) (d e : ℝ × ℝ) :
    posLaw (mixture a b t d e) = fun x =>
      (1-t^2)*posLaw (component a b t) (x-d.1) + t^2*posLaw (component a b 0) (x-e.1) := by
  funext x
  exact mix_line (component_slice_x ha b t (x-d.1)) (component_slice_x ha b 0 (x-e.1))
    (t^2) d.2 e.2

theorem mixture_p {a t : ℝ} (ha : 0 < a) (ht : 0 ≤ t) (h : t ≤ T) (b : ℝ) (d e : ℝ × ℝ) :
    momLaw (mixture a b t d e) = fun p =>
      (1-t^2)*momLaw (component a b t) (p-d.2) + t^2*momLaw (component a b 0) (p-e.2) := by
  funext p
  exact mix_line (component_slice_p ha ht h b (p-d.2))
    (component_slice_p ha le_rfl (by norm_num [T]) b (p-e.2)) (t^2) d.1 e.1

end JointEntropy.Cov
