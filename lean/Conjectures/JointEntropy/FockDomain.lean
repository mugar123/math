import Conjectures.JointEntropy.FockSchwartz
import Mathlib.MeasureTheory.Function.ConvergenceInMeasure

/-!
# Density in the energy norm

The Hermite partial sums converge in the common graph of position and
momentum. In particular, finite spectral energy and finite quadrature
second moments impose exactly the same condition on an L² vector.
-/

open Real MeasureTheory InnerProductSpace Filter Topology FourierTransform
open Complex (I)
open scoped ComplexConjugate InnerProductSpace SchwartzMap
noncomputable section
namespace JointEntropy.Fock
open Quantum High

private theorem multiplier_closed {u v : ℕ → H} {f g : H} (a : ℝ → ℂ)
    (h : ∀ n, (⇑(v n)) =ᵐ[volume] fun t => a t * u n t)
    (hu : Tendsto u atTop (𝓝 f)) (hv : Tendsto v atTop (𝓝 g)) :
    (⇑g) =ᵐ[volume] fun t => a t * f t := by
  obtain ⟨r,hr,hr'⟩ := (tendstoInMeasure_of_tendsto_Lp hu).exists_seq_tendsto_ae
  obtain ⟨s,hs,hs'⟩ :=
    (tendstoInMeasure_of_tendsto_Lp (hv.comp hr.tendsto_atTop)).exists_seq_tendsto_ae
  filter_upwards [hr',hs',ae_all_iff.mpr h] with t ht ht' he
  refine tendsto_nhds_unique ht' ?_
  refine ((ht.comp hs.tendsto_atTop).const_mul (a t)).congr' ?_
  exact Eventually.of_forall fun n => (he (r (s n))).symm

theorem Quadratures.closed {u v w : ℕ → H} {f x p : H}
    (h : ∀ n, Quadratures (u n) (v n) (w n))
    (hu : Tendsto u atTop (𝓝 f)) (hv : Tendsto v atTop (𝓝 x))
    (hw : Tendsto w atTop (𝓝 p)) : Quadratures f x p := by
  have hc : Continuous (fun f : H => (𝓕 f : H)) := (Lp.fourierTransformₗᵢ ℝ ℂ).continuous
  exact ⟨multiplier_closed (fun t => ↑t) (fun n => (h n).position) hu hv,
    multiplier_closed (u := fun n => 𝓕 (u n)) (v := fun n => 𝓕 (w n))
      (fun ξ => ↑(2*π*ξ)) (fun n => (h n).momentum)
      ((hc.tendsto f).comp hu) ((hc.tendsto p).comp hw)⟩

/-- The two images of the inclusive partial sum. -/
def projX (n : ℕ) (f : H) := (asWave_domain (projSchwartz n f)).xKet
def projP (n : ℕ) (f : H) := (asWave_domain (projSchwartz n f)).pKet

theorem proj_energy_identity (n : ℕ) (f : H) :
    ‖projX n f‖^2 + ‖projP n f‖^2 = 2 * energy (proj n f) + ‖proj n f‖^2 := by
  have he := wave_energy (asWave_domain (projSchwartz n f))
  rw [asWave_ket,projSchwartz_ket] at he
  exact he

theorem proj_nested {m n : ℕ} (h : n ≤ m) (f : H) :
    proj m (proj n f) = proj n f := by
  apply ext
  intro k
  rw [coeff_proj,coeff_proj]
  split_ifs <;> first | rfl | omega

private theorem diff_energy_identity (m n : ℕ) (f : H) :
    ‖projX m f - projX n f‖^2 + ‖projP m f - projP n f‖^2 =
      2 * energy (proj m f - proj n f) + ‖proj m f - proj n f‖^2 := by
  let s := projSchwartz m f - projSchwartz n f
  have hs : (asWave s).ket = proj m f - proj n f := by
    rw [asWave_ket]
    change SchwartzMap.toLpCLM ℂ ℂ 2 volume s = _
    rw [show s = projSchwartz m f - projSchwartz n f from rfl, map_sub,SchwartzMap.toLpCLM_apply,SchwartzMap.toLpCLM_apply,
      projSchwartz_ket,projSchwartz_ket]
  have ht := wave_forms (asWave_domain s)
  have he := wave_energy (asWave_domain s)
  rw [hs] at ht he
  obtain ⟨hx,hp⟩ := ht.unique ((proj_forms m f).sub (proj_forms n f))
  rw [hx,hp] at he
  exact he

private def tailBound (f : H) (n : ℕ) := 2 * energy (f - proj n f) + ‖f - proj n f‖^2

variable {f x p : H}

private theorem tail_bound (h : FiniteEnergy f) {n m : ℕ} (hnm : n ≤ m) :
    ‖projX m f - projX n f‖^2 + ‖projP m f - projP n f‖^2 ≤ tailBound f n := by
  have hn : proj m f - proj n f = proj m (f - proj n f) := by
    rw [map_sub,proj_nested hnm]
  rw [diff_energy_identity,hn,tailBound]
  exact add_le_add (mul_le_mul_of_nonneg_left ((h.tail n).proj_le m) (by norm_num))
    (pow_le_pow_left₀ (norm_nonneg _) (proj_norm_le m _) _)

private theorem tail_bound_zero (h : FiniteEnergy f) :
    Tendsto (fun n => √(tailBound f n)) atTop (𝓝 0) := by
  have ht := (tendsto_const_nhds (x := f)).sub (proj_tendsto f)
  simpa only [tailBound,sub_self,norm_zero,mul_zero,zero_pow (by decide : 2 ≠ 0),
    add_zero,Real.sqrt_zero] using
    ((h.tail_tendsto.const_mul 2).add (ht.norm.pow 2)).sqrt

theorem FiniteEnergy.approx (h : FiniteEnergy f) :
    ∃ x p : H, Quadratures f x p ∧
      Tendsto (fun n => projX n f) atTop (𝓝 x) ∧ Tendsto (fun n => projP n f) atTop (𝓝 p) := by
  have hx : CauchySeq fun n => projX n f := by
    refine cauchySeq_of_le_tendsto_0' _ ?_ (tail_bound_zero h)
    intro n m hnm
    rw [dist_comm,dist_eq_norm]
    exact Real.le_sqrt_of_sq_le ((le_add_of_nonneg_right (sq_nonneg _)).trans (tail_bound h hnm))
  have hp : CauchySeq fun n => projP n f := by
    refine cauchySeq_of_le_tendsto_0' _ ?_ (tail_bound_zero h)
    intro n m hnm
    rw [dist_comm,dist_eq_norm]
    exact Real.le_sqrt_of_sq_le ((le_add_of_nonneg_left (sq_nonneg _)).trans (tail_bound h hnm))
  obtain ⟨x,lx⟩ := cauchySeq_tendsto_of_complete hx
  obtain ⟨p,lp⟩ := cauchySeq_tendsto_of_complete hp
  exact ⟨x,p,Quadratures.closed (fun n => proj_forms n f) (Fock.proj_tendsto f) lx lp,lx,lp⟩

theorem finiteEnergy_iff (f : H) : FiniteEnergy f ↔ ∃ x p : H, Quadratures f x p := by
  refine ⟨fun hf => ?_,fun ⟨_,_,h⟩ => h.finiteEnergy⟩
  obtain ⟨x,p,h,_,_⟩ := hf.approx
  exact ⟨x,p,h⟩

theorem Quadratures.proj_tendsto (h : Quadratures f x p) :
    Tendsto (fun n => projX n f) atTop (𝓝 x) ∧ Tendsto (fun n => projP n f) atTop (𝓝 p) := by
  obtain ⟨y,q,hq,hy,hp⟩ := h.finiteEnergy.approx
  obtain ⟨rfl,rfl⟩ := h.unique hq
  exact ⟨hy,hp⟩

/-- Equality of quadratic forms on the entire finite-energy domain. -/
theorem Quadratures.energy_identity (h : Quadratures f x p) :
    ‖x‖^2 + ‖p‖^2 = 2 * energy f + ‖f‖^2 := by
  obtain ⟨hx,hp⟩ := h.proj_tendsto
  have ht := (h.finiteEnergy.proj_tendsto.const_mul 2).add ((Fock.proj_tendsto f).norm.pow 2)
  exact tendsto_nhds_unique ((hx.norm.pow 2).add (hp.norm.pow 2))
    (ht.congr' (Eventually.of_forall fun n => (proj_energy_identity n f).symm))

/-- Integrated canonical commutator on the common form domain. -/
theorem Quadratures.ccr (h : Quadratures f x p) :
    2 * (⟪x,p⟫_ℂ).im = ‖f‖^2 := by
  have he := h.energy_identity
  rw [h.energy_eq, norm_sub_sq (𝕜 := ℂ), norm_smul, Complex.norm_I, one_mul,
    RCLike.re_to_complex, inner_smul_right, ← inner_conj_symm p x,
    Complex.I_mul_re, Complex.conj_im, neg_neg] at he
  linarith

/-- Both measured second moments and the mixed moment follow by
continuity of the Hilbert norm and inner product. -/
theorem Quadratures.second_moments (h : Quadratures f x p) :
    Tendsto (fun n => ‖projX n f‖^2) atTop (𝓝 (‖x‖^2)) ∧
    Tendsto (fun n => ‖projP n f‖^2) atTop (𝓝 (‖p‖^2)) ∧
    Tendsto (fun n => ⟪projX n f, projP n f⟫_ℂ) atTop (𝓝 ⟪x,p⟫_ℂ) := by
  obtain ⟨hx,hp⟩ := h.proj_tendsto
  exact ⟨hx.norm.pow 2,hp.norm.pow 2,hx.inner (𝕜 := ℂ) hp⟩

theorem Quadratures.first_moments (h : Quadratures f x p) :
    Tendsto (fun n => ⟪proj n f, projX n f⟫_ℂ) atTop (𝓝 ⟪f,x⟫_ℂ) ∧
    Tendsto (fun n => ⟪proj n f, projP n f⟫_ℂ) atTop (𝓝 ⟪f,p⟫_ℂ) :=
  ⟨(Fock.proj_tendsto f).inner (𝕜 := ℂ) h.proj_tendsto.1,
    (Fock.proj_tendsto f).inner (𝕜 := ℂ) h.proj_tendsto.2⟩








end JointEntropy.Fock
