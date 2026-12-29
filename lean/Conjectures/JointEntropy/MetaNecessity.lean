import Conjectures.JointEntropy.MetaKinetic
import Conjectures.JointEntropy.MetaVacuum
import Conjectures.JointEntropy.CovMoments

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace ENNReal
noncomputable section
namespace JointEntropy.Cov
open Quantum

/-! The determinant obstruction for arbitrary finite ensembles of
differentiable wavefunctions with both quadratures in L². -/

variable {n : ℕ} (u : Ensemble n) (h : ∀ i, (u i).InDomain)
variable {w : ℝ × ℝ → ℝ} {μ ν X Y C : ℝ}

theorem density_trace (hd : IsDensity u.op) : u.tr = 1 := by
  obtain ⟨_,basis,_⟩ := exists_hilbertBasis ℂ H
  exact (u.trace_eq basis).unique (hd.2 basis)

theorem position_ae (hw : ∀ x p : ℝ, u.wigner x p = ↑(w (x,p))) (hi : Integrable w) :
    u.bornX =ᵐ[volume] posLaw w := by
  rw [Measure.volume_eq_prod] at hi
  filter_upwards [hi.prod_right_ae] with x hx
  have he : Integrable (u.wigner x) :=
    (hx.ofReal (𝕜 := ℂ)).congr (ae_of_all _ fun p => (hw x p).symm)
  apply Complex.ofReal_injective
  rw [← Ensemble.position_marginal _ x he, posLaw, ← integral_complex_ofReal]
  exact integral_congr_ae (ae_of_all _ (hw x))

include h in
theorem momentum_eq (hw : ∀ x p : ℝ, u.wigner x p = ↑(w (x,p))) :
    u.bornP = momLaw w := by
  funext p
  apply Complex.ofReal_injective
  rw [← Ensemble.momentum_marginal _ (fun i => domain_L1 (h i)) p,
    momLaw, ← integral_complex_ofReal]
  exact integral_congr_ae (ae_of_all _ fun x => hw x p)

theorem form_moments (hw : ∀ x p : ℝ, u.wigner x p = ↑(w (x,p)))
    (hm : Moments w μ ν X Y C) :
    formXX u h = X ∧ formPP u h = Y ∧ u.symMoment h = C := by
  have hx := raw_position hm.xx
  have hp := raw_momentum hm.pp
  rw [← momentum_eq u h hw] at hp
  refine ⟨?_,(formPP_eq_raw u h hp.1).trans hp.2,?_⟩
  · rw [formXX_eq_raw]
    refine Eq.trans ?_ hx.2
    exact integral_congr_ae ((position_ae u hw hm.mass.1).mul (Filter.EventuallyEq.rfl))
  · rw [Ensemble.symMoment_eq]
    exact (u.symXP_moment (fun i => (h i).1) hw hm.mass.1 hm.mom.1 hm.xp).2

theorem Moments.center (hm : Moments w μ ν X Y C) :
    Moments (fun z => w (z-(-μ,-ν))) 0 0 (X-μ^2) (Y-ν^2) (C-μ*ν) := by
  let d := (-μ,-ν)
  refine ⟨hm.mass.translate d, ?_, ?_, ?_, ?_, ?_⟩
  · have hh := (hm.pos.sub (hm.mass.const_mul μ)).translate d
    rw [mul_one, sub_self] at hh
    exact hh.congr (by intro z; simp only [d, Prod.fst_sub]; ring)
  · have hh := (hm.mom.sub (hm.mass.const_mul ν)).translate d
    rw [mul_one, sub_self] at hh
    exact hh.congr (by intro z; simp only [d, Prod.snd_sub]; ring)
  · have hh := ((hm.xx.sub (hm.pos.const_mul (2*μ))).add (hm.mass.const_mul (μ^2))).translate d
    rw [show X-2*μ*μ+μ^2*1 = X-μ^2 by ring] at hh
    exact hh.congr (by intro z; simp only [d, Prod.fst_sub]; ring)
  · have hh := ((hm.pp.sub (hm.mom.const_mul (2*ν))).add (hm.mass.const_mul (ν^2))).translate d
    rw [show Y-2*ν*ν+ν^2*1 = Y-ν^2 by ring] at hh
    exact hh.congr (by intro z; simp only [d, Prod.snd_sub]; ring)
  · have hh := (((hm.xp.sub (hm.pos.const_mul ν)).sub (hm.mom.const_mul μ)).add
      (hm.mass.const_mul (μ*ν))).translate d
    rw [show C-ν*μ-μ*ν+μ*ν*1 = C-μ*ν by ring] at hh
    exact hh.congr (by intro z; simp only [d, Prod.fst_sub, Prod.snd_sub]; ring)


theorem centered_wigner (hw : ∀ x p : ℝ, u.wigner x p = ↑(w (x,p)))
    (μ ν x p : ℝ) : (u.shift (-μ) (-ν)).wigner x p = ↑(w ((x,p)-(-μ,-ν))) := by
  rw [Ensemble.wigner_shift, hw]
  rfl

theorem centered_form_det (hw : ∀ x p : ℝ, u.wigner x p = ↑(w (x,p)))
    (hm : Moments w μ ν X Y C) :
    formDet (u.shift (-μ) (-ν)) (fun i => (h i).shift (-μ) (-ν)) =
       (X-μ^2)*(Y-ν^2) - (C-μ*ν)^2 := by
  have hd : ∀ i,(u.shift (-μ) (-ν) i).InDomain := fun i => (h i).shift (-μ) (-ν)
  obtain ⟨xx,pp,xp⟩ := form_moments _ hd (centered_wigner u hw μ ν) hm.center
  unfold formDet
  rw [xx,pp,xp]

include h in
theorem determinant_bound (hd : IsDensity u.op)
    (hw : ∀ x p : ℝ, u.wigner x p = ↑(w (x,p))) (hm : Moments w μ ν X Y C) :
    1/4 ≤ (X-μ^2)*(Y-ν^2) - (C-μ*ν)^2 := by
  rw [← centered_form_det u h hw hm]
  exact form_determinant_bound _ _ ((u.trace_shift (-μ) (-ν)).trans (density_trace u hd))

include h in
theorem determinant_saturation (hd : IsDensity u.op)
    (hw : ∀ x p : ℝ, u.wigner x p = ↑(w (x,p))) (hm : Moments w μ ν X Y C)
    (he : (X-μ^2)*(Y-ν^2) - (C-μ*ν)^2 = 1/4) :
    ∃ (a b : ℝ), 0 < a ∧ ∀ z, w (z-(-μ,-ν)) = gauss (body a b z) := by
  rw [← centered_form_det u h hw hm] at he
  obtain ⟨c,d,hc,hg⟩ := form_saturation _ _
    ((u.trace_shift (-μ) (-ν)).trans (density_trace u hd)) he
  refine ⟨c⁻¹, -d, inv_pos.mpr hc, ?_⟩
  intro z
  have h₀ : body c d (body c⁻¹ (-d) z) = z := by
    ext <;> simp only [body,inv_inv] <;> field_simp
    ring
  have hh := hg (body c⁻¹ (-d) z).1 (body c⁻¹ (-d) z).2
  rw [lift_wigner, centered_wigner u hw μ ν] at hh
  change (↑(w (body c d (body c⁻¹ (-d) z) - (-μ,-ν))) : ℂ) = ↑(gauss (body c⁻¹ (-d) z)) at hh
  rw [h₀] at hh
  exact Complex.ofReal_injective hh

include h in
theorem saturation_entropy (hd : IsDensity u.op)
    (hw : ∀ x p : ℝ, u.wigner x p = ↑(w (x,p))) (hm : Moments w μ ν X Y C)
    (he : (X-μ^2)*(Y-ν^2) - (C-μ*ν)^2 = 1/4) : entropy w = vacEntropy := by
  obtain ⟨a,b,ha,hg⟩ := determinant_saturation u h hd hw hm he
  rw [← entropy_shift w (-μ,-ν), funext hg, (body_entropy ha b entropy_gauss.1).2]
  exact entropy_gauss.2

include h in
theorem determinant_necessary (hd : IsDensity u.op)
    (hw : ∀ x p : ℝ, u.wigner x p = ↑(w (x,p))) (hm : Moments w μ ν X Y C)
    (hv : 0 < wignerDeficit w) : 1/4 < (X-μ^2)*(Y-ν^2) - (C-μ*ν)^2 := by
  refine lt_of_le_of_ne (determinant_bound u h hd hw hm) ?_
  intro he
  rw [wignerDeficit, saturation_entropy u h hd hw hm he.symm, sub_self] at hv
  exact (lt_irrefl _) hv

include h in
theorem determinant_necessary_covariance (hd : IsDensity u.op)
    (hw : ∀ x p : ℝ, u.wigner x p = ↑(w (x,p))) (hm : Moments w μ ν X Y C)
    (hv : 0 < wignerDeficit w) :
    1/4 < varianceX w * varianceP w - (covariance w)^2 := by
  simpa only [varianceX,varianceP,covariance,hm.pos.2,hm.mom.2,hm.xx.2,hm.pp.2,hm.xp.2]
    using determinant_necessary u h hd hw hm hv

end JointEntropy.Cov
