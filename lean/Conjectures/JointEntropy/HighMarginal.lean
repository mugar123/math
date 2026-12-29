import Conjectures.JointEntropy.HighSlices
import Conjectures.JointEntropy.CovFinite

/-! Marginal entropy via a general estimate. A positive bounded joint density
with finite second moments has square-integrable marginals. -/

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.High
open Quantum

open Cov

private lemma line_pos {f : ℝ → ℝ} (hf : ∀ x, 0 < f x) (hi : Integrable f) :
    0 < (∫ x, f x) := by
  have hu : Function.support f = Set.univ := Set.eq_univ_of_forall (fun x => (hf x).ne')
  rw [integral_pos_iff_support_of_nonneg (fun x => (hf x).le) hi, hu]
  simp

private def L := ∫ y : ℝ, (1+y^2)⁻¹

private lemma line_square {f : ℝ → ℝ} {M : ℝ} (hf : ∀ y, 0 < f y)
    (hi : Integrable f) (hi' : Integrable fun y => f y * y^2) (hb : ∀ y, f y ≤ M) :
    (∫ y, f y)^2 ≤ L*M*((∫ y, f y) + ∫ y, f y * y^2) := by
  have hL : 0 < L := line_pos (fun y => by positivity) integrable_inv_one_add_sq
  let m := ∫ y, f y
  have hp (y : ℝ) : 2*m*f y ≤ m^2/L*(1+y^2)⁻¹ + L*M*(f y + f y*y^2) := by
    have hg : 0 < 1+y^2 := by positivity
    have hh := mul_le_mul_of_nonneg_left (hb y) (show 0 ≤ L^2*(1+y^2)^2*f y by
      have := hf y
      positivity)
    field_simp
    linarith only [sq_nonneg (m-L*(1+y^2)*f y),hh]
  have h₁ := integrable_inv_one_add_sq.const_mul (m^2/L)
  have h₂ := (hi.add hi').const_mul (L*M)
  have he := integral_mono (hi.const_mul (2*m)) (h₁.add h₂) hp
  erw [integral_add h₁ h₂, integral_const_mul, integral_const_mul, integral_const_mul,
    integral_add hi hi', ← L, div_mul_cancel₀ _ hL.ne'] at he
  unfold m at he
  linarith only [he]

theorem marginal_bound {s M : ℝ} {w : ℝ × ℝ → ℝ} (hs : 0 < s)
    (hw : ∀ z, 0 < w z) (hb : ∀ z, w z ≤ M) (hi : ∀ x, Integrable (fun y => w (x,y)))
    (hm : HasMoment w 1) (hx : HasMoment (fun z => w z * z.1^2) (s/2))
    (hy : Integrable fun z => w z * z.2^2) :
    MarginalBound (posLaw w) s := by
  have hp (x : ℝ) : 0 < posLaw w x := line_pos (fun y => hw (x,y)) (hi x)
  obtain ⟨Iw, mw⟩ := hm
  obtain ⟨Ix, mx⟩ := hx
  rw [Measure.volume_eq_prod] at Iw mw Ix mx hy
  have Im : Integrable (posLaw w) := Iw.integral_prod_left
  have mm : (∫ x, posLaw w x) = 1 := (integral_prod w Iw).symm.trans mw
  have Imx : Integrable (fun x => posLaw w x * x^2) := by
    simpa only [posLaw, integral_mul_const] using Ix.integral_prod_left
  have mmx : (∫ x, posLaw w x * x^2) = s / 2 := by
    rw [integral_prod _ Ix] at mx
    simpa only [posLaw, integral_mul_const] using mx
  have Im2 : Integrable (fun x => posLaw w x ^ 2) := by
    refine ((Im.add hy.integral_prod_left).const_mul (L*M)).mono_nonneg ?_
      (ae_of_all _ fun x => sq_nonneg _) ?_
    · simpa only [sq, Pi.mul_def] using Im.aestronglyMeasurable.mul Im.aestronglyMeasurable
    · filter_upwards [hy.prod_right_ae] with x hx
      exact line_square (fun y => hw (x,y)) (hi x) hx (fun y => hb (x,y))
  have he := entropy_gaussian hs hp Im mm Im2 Imx mmx
  exact ⟨hp,Im,mm,he.1,he.2⟩

theorem high_ceiling {n : ℕ} (hn : 3 ≤ n) {t : ℝ} (ht : 0 < t) (h : t ≤ T) (z : ℝ × ℝ) :
    highW n t z ≤ 1/π := by
  let u := highState n t
  have ht' : t ≤ 1/8 := sub_nonneg.mp (admissible h).le
  have hb : Integrable u.bornX := by
    unfold Ensemble.bornX
    exact integrable_finsetSum _ fun i _ =>
      (memLp_two_iff_integrable_sq_norm (u i).mem.aestronglyMeasurable).mp (u i).mem
  have hm : (∫ x, u.bornX x) = 1 := by
    apply Complex.ofReal_injective
    have hh : u.tr = 1 := high_trace (by omega) ht ht'
    rw [← integral_complex_ofReal,Complex.ofReal_one,← hh,Ensemble.trace_integral]
    simp_rw [Ensemble.kernel_self]
  have hc := wigner_ceiling u hb hm z.1 z.2
  rw [show u = highState n t from rfl, high_wigner n ht ht',Prod.mk.eta,Complex.norm_real,
    Real.norm_eq_abs] at hc
  exact (le_abs_self _).trans hc

end JointEntropy.High
