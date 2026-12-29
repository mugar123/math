import Conjectures.JointEntropy.EntropySeed

/-! Marginal integrals of the positive Wigner seed, evaluated on every slice. -/

open Real MeasureTheory

namespace JointEntropy
noncomputable section

theorem gauss_slice_x (x : ℝ) : Integrable (fun p => gauss (x,p)) := by
  simp_rw [gauss_eq_g1_mul_g1]
  exact g1_integrable.const_mul _

theorem gauss_slice_p (p : ℝ) : Integrable (fun x => gauss (x,p)) := by
  simp_rw [gauss_eq_g1_mul_g1]
  exact g1_integrable.mul_const _

theorem gauss_marginal_x (x : ℝ) : (∫ p : ℝ, gauss (x,p)) = g1 x := by
  simp only [gauss_eq_g1_mul_g1, integral_const_mul, g1_integral, mul_one]

theorem gauss_marginal_p (p : ℝ) : (∫ x : ℝ, gauss (x,p)) = g1 p := by
  simp only [gauss_eq_g1_mul_g1, integral_mul_const, g1_integral, one_mul]

private theorem radial_integrable (k t : ℝ) :
    Integrable (fun y => g1 y * (1 + t * A (k + y^2))) := by
  have h := (((g1_integrable.const_mul (1 + t * A k)).add
    ((g1_monomial_integrable 2).const_mul (t*(6 - 12*k + 4*k^2)))).add
    ((g1_monomial_integrable 4).const_mul (t*(-6 + 4*k)))).add
    ((g1_monomial_integrable 6).const_mul (t*(4/3)))
  refine h.congr (ae_of_all _ ?_)
  intro y
  simp only [Pi.add_apply, A]
  ring

theorem seedW_slice_x (t x : ℝ) : Integrable (fun p => seedW t (x,p)) := by
  have h := ((radial_integrable (x^2) t).add
    (((g1_integrable.const_mul (x^3)).sub
      ((g1_monomial_integrable 2).const_mul (3*x))).const_mul (√(14/3*t)))).const_mul (g1 x)
  refine h.congr (ae_of_all _ ?_)
  intro p
  simp only [Pi.add_apply, Pi.sub_apply, seedW, seedZ, gauss_eq_g1_mul_g1]
  ring

theorem seedW_slice_p (t p : ℝ) : Integrable (fun x => seedW t (x,p)) := by
  have h := ((radial_integrable (p^2) t).add
    (((g1_monomial_integrable 3).sub
      ((g1_monomial_integrable 1).const_mul (3*p^2))).const_mul (√(14/3*t)))).const_mul (g1 p)
  refine h.congr (ae_of_all _ ?_)
  intro x
  simp only [Pi.add_apply, Pi.sub_apply, seedW, seedZ, gauss_eq_g1_mul_g1, add_comm (x^2) (p^2)]
  ring

/-- All data required to apply the entropy of mixing bound to a marginal. -/
structure MarginalBound (f : ℝ → ℝ) (s : ℝ) : Prop where
  pos : ∀ x, 0 < f x
  integrable : Integrable f
  mass : (∫ x, f x) = 1
  entropyInt : EntropyIntegrable f
  entropy_le : entropy f ≤ (log π + 1 + log s) / 2

private theorem positive_integral {f : ℝ → ℝ} (hf : ∀ x, 0 < f x) (hi : Integrable f) :
    0 < (∫ x, f x) := by
  have hu : Function.support f = Set.univ := Set.eq_univ_of_forall (fun x => (hf x).ne')
  rw [integral_pos_iff_support_of_nonneg (fun x => (hf x).le) hi, hu]
  simp

/-- Cauchy–Schwarz against the vacuum marginal, proved by integrating a square. -/
private theorem weighted_square_integral {f b : ℝ → ℝ} (hi : Integrable f)
    (hb : Integrable b) (h : ∀ y, f y ^ 2 ≤ g1 y * b y) :
    (∫ y, f y)^2 ≤ ∫ y, b y := by
  let m := ∫ y, f y
  have hp (y : ℝ) : 2*m*f y ≤ m^2*g1 y + b y := by
    apply le_of_mul_le_mul_left _ (g1_pos y)
    linarith only [h y, sq_nonneg (m*g1 y - f y)]
  have he := integral_mono (hi.const_mul (2*m))
    (show Integrable (fun y => m^2*g1 y + b y) from (g1_integrable.const_mul _).add hb) hp
  rw [integral_add (g1_integrable.const_mul _) hb, integral_const_mul, integral_const_mul,
    g1_integral] at he
  unfold m at he
  linarith only [he]

private theorem left_marginal_bound {s : ℝ} (hs : 0 < s) {w b : ℝ × ℝ → ℝ}
    (hw : ∀ z, 0 < w z) (hi : ∀ x, Integrable (fun y => w (x,y)))
    (hm : HasMoment w 1) (hx : HasMoment (fun z => w z * z.1^2) (s/2))
    (hb : Integrable b) (h : ∀ z, w z ^ 2 ≤ g1 z.2 * b z) :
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
      exact weighted_square_integral (hi x) hx (fun y => h (x,y))
  have he := entropy_gaussian hs hp Im mm Im2 Imx mmx
  exact ⟨hp, Im, mm, he.1, he.2⟩

private def majorant (t : ℝ) (z : ℝ × ℝ) : ℝ :=
  (1 / √π) * (gauss z * (1 + seedZ t z)^2)

private theorem majorant_integrable {t : ℝ} (ht : 0 < t) : Integrable (majorant t) := by
  have h := (gauss_integrable.add ((seedZ_first t).1.const_mul 2)).add (seedZ_second ht.le).1
  refine (h.const_mul (1 / √π)).congr (ae_of_all _ ?_)
  intro z
  simp only [Pi.add_apply, majorant]
  ring

private theorem majorant_bound (t : ℝ) (z : ℝ × ℝ) {a b : ℝ}
    (h : gauss z = g1 a * g1 b) : seedW t z ^ 2 ≤ g1 b * majorant t z := by
  have hu : g1 a ≤ 1 / √π := div_le_div_of_nonneg_right
    (exp_le_one_iff.mpr (neg_nonpos.mpr (sq_nonneg _))) (sqrt_nonneg _)
  have hlo := mul_nonneg (g1_pos b).le
    (mul_nonneg (gauss_pos z).le (sq_nonneg (1 + seedZ t z)))
  calc
    _ = g1 a * (g1 b * (gauss z * (1 + seedZ t z)^2)) := by
      unfold seedW
      rw [h]
      ring
    _ ≤ _ := by unfold majorant; linarith only [mul_le_mul_of_nonneg_right hu hlo]

private theorem flip_integrable {f : ℝ × ℝ → ℝ} (h : Integrable f) :
    Integrable (fun z : ℝ × ℝ => f z.swap) := by
  rw [Measure.volume_eq_prod] at h ⊢
  exact h.swap

private theorem flip_moment {f : ℝ × ℝ → ℝ} {a : ℝ} (h : HasMoment f a) :
    HasMoment (fun z : ℝ × ℝ => f z.swap) a := by
  refine ⟨flip_integrable h.1, ?_⟩
  rw [← h.2, Measure.volume_eq_prod, integral_prod_swap]

/-- Position marginal as an integral over the full momentum line. -/
theorem seed_marginal_x {t : ℝ} (ht : 0 < t) (h : t ≤ T) :
    MarginalBound (fun x => ∫ p : ℝ, seedW t (x,p)) (1 + 6*t) := by
  refine left_marginal_bound (by positivity) (seedW_pos ht h) (seedW_slice_x t) (seedW_mass t)
    ?_ (majorant_integrable ht) (fun z => majorant_bound t z (gauss_eq_g1_mul_g1 z))
  rw [show (1 + 6*t)/2 = 1/2 + 3*t by ring]
  exact seedW_xx t

/-- Momentum marginal as an integral over the full position line. -/
theorem seed_marginal_p {t : ℝ} (ht : 0 < t) (h : t ≤ T) :
    MarginalBound (fun p => ∫ x : ℝ, seedW t (x,p)) (1 + 6*t) := by
  refine left_marginal_bound (w := fun z => seedW t z.swap) (by positivity)
    (fun z => seedW_pos ht h z.swap) (seedW_slice_p t) (flip_moment (seedW_mass t))
    ?_ (flip_integrable (majorant_integrable ht)) ?_
  · rw [show (1 + 6*t)/2 = 1/2 + 3*t by ring]
    exact flip_moment (seedW_pp t)
  · intro z
    exact majorant_bound t z.swap ((gauss_eq_g1_mul_g1 z.swap).trans (mul_comm _ _))

end
end JointEntropy
