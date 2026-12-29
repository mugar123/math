import Conjectures.JointEntropy.CovFinite

/-! A conditional Gaussian entropy estimate for any strictly positive joint
density. Applied after linear regression it supplies a matching limit for the
actual marginal deficit, independent of any entropic uncertainty theorem. -/

open Real MeasureTheory Measure Filter
noncomputable section
namespace JointEntropy.Cov

private def normal (s y : ℝ) := exp (-s⁻¹*y^2)/√(π/s⁻¹)

private theorem normal_data {s : ℝ} (hs : 0 < s) :
    (∀ y, 0 < normal s y) ∧ Integrable (normal s) ∧ (∫ y, normal s y) = 1 ∧
    ∀ y, log (normal s y) = -s⁻¹ * y^2 - (log π + log s)/2 := by
  have hn : 0 < π / s⁻¹ := div_pos Real.pi_pos (inv_pos.mpr hs)
  refine ⟨fun y => div_pos (exp_pos _) (sqrt_pos_of_pos hn),
    (integrable_exp_neg_mul_sq (inv_pos.mpr hs)).div_const _, ?_, ?_⟩
  · rw [show (∫ y, normal s y) = _ from integral_div _ _, integral_gaussian,
      div_self (sqrt_pos_of_pos hn).ne']
  · intro y
    rw [normal, log_div (exp_pos _).ne' (sqrt_pos_of_pos hn).ne', log_exp, log_sqrt hn.le,
      log_div pi_pos.ne' (inv_pos.mpr hs).ne', log_inv, sub_neg_eq_add]

private theorem reference_mass {w : ℝ × ℝ → ℝ} (hw : ∀ z, 0 < w z)
    (hm : HasMoment w 1) {s : ℝ} (hs : 0 < s) (β : ℝ) :
    HasMoment (fun z => posLaw w z.1 * normal s (z.2 - β*z.1)) 1 := by
  obtain ⟨hg,ig,mg,_⟩ := normal_data hs
  obtain ⟨hi,mi⟩ := hm
  rw [volume_eq_prod] at hi mi
  have hf : Integrable (posLaw w) := hi.integral_prod_left
  have mf : (∫ x, posLaw w x) = 1 := (integral_prod _ hi).symm.trans mi
  have hp (x : ℝ) : 0 ≤ posLaw w x := integral_nonneg (fun p => (hw (x,p)).le)
  have hc : Continuous (normal s) := by unfold normal; fun_prop
  have hj : Integrable (fun z : ℝ × ℝ => posLaw w z.1 * normal s (z.2 - β*z.1))
      (volume.prod volume) := by
    refine (integrable_prod_iff (f := fun z : ℝ × ℝ => posLaw w z.1 * normal s (z.2 - β*z.1))
      (hf.aestronglyMeasurable.comp_fst.mul (by fun_prop))).mpr ?_
    constructor
    · exact ae_of_all _ fun x => (ig.comp_sub_right (β*x)).const_mul (posLaw w x)
    · refine hf.congr (ae_of_all _ fun x => ?_)
      simp only [norm_mul, Real.norm_of_nonneg (hp x), Real.norm_of_nonneg (hg _).le,
        integral_const_mul, integral_sub_right_eq_self, mg, mul_one]
  unfold HasMoment
  rw [volume_eq_prod]
  refine ⟨hj, ?_⟩
  rw [integral_prod _ hj]
  simp only [integral_const_mul, integral_sub_right_eq_self, mg, mul_one, mf]

/-- Upper bound on joint entropy by the entropy of one coordinate and a
Gaussian reference for a linear residual in the other coordinate. -/
theorem conditional_gaussian {w : ℝ × ℝ → ℝ} (hw : ∀ z, 0 < w z)
    (hm : HasMoment w 1) (he : EntropyIntegrable w) (hx : EntropyIntegrable (posLaw w))
    {s β : ℝ} (hs : 0 < s)
    (hr : HasMoment (fun z => w z * (z.2 - β*z.1)^2) (s/2)) :
    entropy w ≤ entropy (posLaw w) + (vacEntropy + log s)/2 := by
  obtain ⟨hg,_,_,hl⟩ := normal_data hs
  have hn : HasMoment (fun z => -(w z * log (normal s (z.2-β*z.1)))) ((vacEntropy+log s)/2) := by
    have hc := (hr.const_mul s⁻¹).add (hm.const_mul ((log π + log s)/2))
    rw [show s⁻¹ * (s/2) + (log π + log s)/2 * 1 = (vacEntropy+log s)/2 by
      unfold vacEntropy; field_simp; ring] at hc
    exact hc.congr (by intro z; rw [hl]; ring)
  have h := ((cross_x hw hm.1 hx).add hn).add ((reference_mass hw hm hs β).sub hm)
  rw [sub_self,add_zero] at h
  have hi := hm.1
  rw [volume_eq_prod] at hi
  refine le_trans (integral_mono_ae he h.1 ?_) h.2.le
  rw [volume_eq_prod]
  filter_upwards [quasiMeasurePreserving_fst.ae hi.prod_right_ae] with z h₁
  have hpos : 0 < posLaw w z.1 := by
    have hu : Function.support (fun p => w (z.1,p)) = Set.univ :=
      Set.eq_univ_of_forall (fun p => (hw (z.1,p)).ne')
    rw [posLaw,integral_pos_iff_support_of_nonneg (fun p => (hw (z.1,p)).le) h₁, hu]
    simp
  have hh := gibbs_pointwise (hw z) (mul_pos hpos (hg (z.2-β*z.1)))
  rw [log_mul hpos.ne' (hg _).ne', mul_add,neg_add] at hh
  exact hh

theorem Moments.regression {w : ℝ × ℝ → ℝ} {x p X Y C s : ℝ}
    (m : Moments w x p X Y C) (hx : 0 < X) (h : X*Y-C^2 = X*s/2) :
    HasMoment (fun z => w z * (z.2 - C/X*z.1)^2) (s/2) := by
  have hr := (m.pp.sub (m.xp.const_mul (2*(C/X)))).add (m.xx.const_mul ((C/X)^2))
  have he : Y - 2*(C/X)*C + (C/X)^2*X = s/2 := by
    field_simp
    linarith only [h]
  rw [he] at hr
  exact hr.congr (by intro z; ring)

private theorem flip_integrable {f : ℝ × ℝ → ℝ} (h : Integrable f) :
    Integrable (fun z : ℝ × ℝ => f z.swap) := by
  rw [Measure.volume_eq_prod] at h ⊢
  exact h.swap

private theorem flip_moment {f : ℝ × ℝ → ℝ} {a : ℝ} (h : HasMoment f a) :
    HasMoment (fun z : ℝ × ℝ => f z.swap) a := by
  refine ⟨flip_integrable h.1, ?_⟩
  rw [← h.2, Measure.volume_eq_prod, integral_prod_swap]

theorem Moments.swap {w : ℝ × ℝ → ℝ} {x p X Y C : ℝ} (m : Moments w x p X Y C) :
    Moments (fun z => w z.swap) p x Y X C :=
  ⟨flip_moment m.mass, flip_moment m.mom, flip_moment m.pos, flip_moment m.pp,
    flip_moment m.xx, (flip_moment m.xp).congr (by intro z; simp [mul_comm])⟩

private theorem line_floor {w : ℝ × ℝ → ℝ} {v X Y C : ℝ}
    (hv : 0 < v) (hx : 0 < X) (hdet : X*Y-C^2 = 1)
    (hw : ∀ z, 0 < w z) (m : Moments w 0 0 (v*X) (v*Y) (v*C))
    (he : EntropyIntegrable w) (hf : EntropyIntegrable (posLaw w)) :
    entropy w - (vacEntropy + log (2*v) - log X)/2 ≤ entropy (posLaw w) := by
  have h : v*X*(v*Y) - (v*C)^2 = v*X*(2*v/X)/2 := by
    rw [show v*X*(2*v/X)/2 = v^2 by field_simp]
    linear_combination v^2*hdet
  have hl := conditional_gaussian hw m.mass he hf (show 0 < 2*v/X by positivity)
    (m.regression (mul_pos hv hx) h)
  rw [log_div (by positivity) hx.ne'] at hl
  linarith only [hl]

def lineLower (s t : ℝ) :=
  entropy (seedW t) - (vacEntropy + log (1+6*t) - log s)/2

theorem component_lower {a t : ℝ} (ha : 0 < a) (ht : 0 ≤ t) (h : t ≤ T) (b : ℝ) :
    lineLower (sx a) t ≤ entropy (posLaw (component a b t)) ∧
    lineLower (sy a b) t ≤ entropy (momLaw (component a b t)) := by
  have hm := component_moments ha b t
  have hp := component_pos ht h a b
  have hv : 0 < 1/2+3*t := by positivity
  have hi : EntropyIntegrable (seedW t) := by
    rcases ht.eq_or_lt with he|ht'
    · rw [← he,seed_zero]
      exact entropy_gauss.1
    · exact (entropy_seed ht' h).1
  have he : EntropyIntegrable (component a b t) ∧ entropy (component a b t) = entropy (seedW t) :=
    body_entropy ha b hi
  have he' : HasMoment (fun z => -(component a b t z * log (component a b t z)))
      (entropy (seedW t)) := he
  have hd : sy a b * sx a - sc a b ^ 2 = 1 := by rw [mul_comm]; exact symplectic_det ha b
  have hx := line_floor hv (sx_pos ha) (symplectic_det ha b) hp hm he.1
    (component_bound_x ha ht h b).entropyInt
  have hf : EntropyIntegrable (fun z : ℝ × ℝ => component a b t z.swap) ∧
      entropy (fun z : ℝ × ℝ => component a b t z.swap) = entropy (seedW t) := flip_moment he'
  have hy := line_floor hv (sy_pos ha b) hd (fun z => hp z.swap) hm.swap hf.1
    (component_bound_p ha ht h b).entropyInt
  rw [he.2,show 2*(1/2+3*t) = 1+6*t by ring] at hx
  rw [hf.2,show 2*(1/2+3*t) = 1+6*t by ring] at hy
  exact ⟨hx,hy⟩

end JointEntropy.Cov
