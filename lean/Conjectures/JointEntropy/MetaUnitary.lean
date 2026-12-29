import Conjectures.JointEntropy.CovTransform
import Conjectures.JointEntropy.QuantumUnitary

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace ENNReal
noncomputable section
namespace JointEntropy.Cov
open Quantum

/-!
Unitary implementation of S = [[a⁻¹, 0],[b, a]], a > 0.
The induced action on Wave and Ensemble agrees with CovTransform.lean.
-/

def triangularAction (a b : ℝ) (ψ : ℝ → ℂ) (x : ℝ) :=
  (↑(√a):ℂ) * phase a b x * ψ (a*x)

lemma dilation_quasi {a : ℝ} (ha : 0 < a) :
    QuasiMeasurePreserving (fun x : ℝ => a*x) volume volume := by
  refine ⟨by fun_prop, ?_⟩
  change Measure.map (fun x : ℝ => a • x) volume ≪ volume
  rw [Measure.map_addHaar_smul _ ha.ne']
  exact Measure.smul_absolutelyContinuous

lemma triangularAction_L2 {a : ℝ} (ha : 0 < a) (b : ℝ) {ψ : ℝ → ℂ}
    (hψ : MemLp ψ 2 volume) : MemLp (triangularAction a b ψ) 2 volume := by
  have hc : Continuous (fun x : ℝ => (↑(√a):ℂ) * phase a b x) := by unfold phase; fun_prop
  have hm := hc.aestronglyMeasurable.mul
    (hψ.aestronglyMeasurable.comp_quasiMeasurePreserving (dilation_quasi ha))
  apply (memLp_two_iff_integrable_sq_norm hm).mpr
  simp only [Pi.mul_apply, Function.comp_apply, norm_mul, phase_norm, mul_one, mul_pow]
  exact (((memLp_two_iff_integrable_sq_norm hψ.aestronglyMeasurable).mp
    hψ).comp_mul_left' ha.ne').const_mul _

lemma triangularAction_comp {a c : ℝ} (ha : 0 < a) (hc : 0 < c) (b d : ℝ)
    (ψ : ℝ → ℂ) (x : ℝ) :
    triangularAction a b (triangularAction c d ψ) x =
      triangularAction (a*c) (b/c+a*d) ψ x := by
  unfold triangularAction phase
  rw [Real.sqrt_mul ha.le, Complex.ofReal_mul, ← mul_assoc, mul_mul_mul_comm,
    ← Complex.exp_add, show c * (a*x) = a*c*x by ring]
  have h : (c:ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr hc.ne'
  push_cast
  congr 3
  field_simp

lemma triangularAction_left {a : ℝ} (ha : 0 < a) (b : ℝ) (ψ : ℝ → ℂ) (x : ℝ) :
    triangularAction a⁻¹ (-b) (triangularAction a b ψ) x = ψ x := by
  rw [triangularAction_comp (inv_pos.mpr ha) ha, inv_mul_cancel₀ ha.ne',
    show -b / a + a⁻¹*b = 0 by ring]
  simp [triangularAction, phase]

private def Tmap {a : ℝ} (ha : 0 < a) (b : ℝ) (f : H) : H :=
  (triangularAction_L2 ha b (Lp.memLp f)).toLp _

private lemma Tmap_ae {a : ℝ} (ha : 0 < a) (b : ℝ) (f : H) :
    (Tmap ha b f : ℝ → ℂ) =ᵐ[volume] triangularAction a b f :=
  (triangularAction_L2 ha b (Lp.memLp f)).coeFn_toLp

private lemma Tmap_left {a : ℝ} (ha : 0 < a) (b : ℝ) (f : H) :
    Tmap (inv_pos.mpr ha) (-b) (Tmap ha b f) = f := by
  apply Lp.ext
  filter_upwards [Tmap_ae (inv_pos.mpr ha) (-b) (Tmap ha b f),
    (dilation_quasi (inv_pos.mpr ha)).ae_eq_comp (Tmap_ae ha b f)] with x hx hy
  rw [hx, ← triangularAction_left ha b (f : ℝ → ℂ) x]
  dsimp only [triangularAction, Function.comp_apply] at hy ⊢
  rw [hy]

private lemma Tmap_norm {a : ℝ} (ha : 0 < a) (b : ℝ) (f : H) :
    ‖Tmap ha b f‖ = ‖f‖ := by
  have h : ⟪Tmap ha b f,Tmap ha b f⟫_ℂ = ⟪f,f⟫_ℂ := by
    rw [L2.inner_def, L2.inner_def]
    calc
      _ = ∫ x : ℝ, (a:ℂ) * ⟪f (a*x),f (a*x)⟫_ℂ := by
        apply integral_congr_ae
        filter_upwards [Tmap_ae ha b f] with x hx
        rw [hx, triangularAction, inner_self_eq_norm_sq_to_K, inner_self_eq_norm_sq_to_K]
        simp only [norm_mul, phase_norm, mul_one, Complex.norm_real, Real.norm_eq_abs,
          abs_of_nonneg (Real.sqrt_nonneg a), RCLike.ofReal_mul, mul_pow]
        rw [← RCLike.ofReal_pow, Real.sq_sqrt ha.le]
        rfl
      _ = _ := by
        rw [integral_const_mul, Measure.integral_comp_mul_left
          (fun x => ⟪f x,f x⟫_ℂ) a, abs_of_pos (inv_pos.mpr ha),
          Complex.real_smul, Complex.ofReal_inv, ← mul_assoc,
          mul_inv_cancel₀ (Complex.ofReal_ne_zero.mpr ha.ne'), one_mul]
  have h' := congrArg Complex.re h
  change RCLike.re ⟪Tmap ha b f,Tmap ha b f⟫_ℂ = RCLike.re ⟪f,f⟫_ℂ at h'
  rw [inner_self_eq_norm_sq, inner_self_eq_norm_sq] at h'
  exact (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).mp h'

/-- The unitary U(a,b) with Uf(x) = √a exp(iabx²/2) f(ax). -/
def triangularUnitary {a : ℝ} (ha : 0 < a) (b : ℝ) : H ≃ₗᵢ[ℂ] H where
  toFun := Tmap ha b
  invFun := Tmap (inv_pos.mpr ha) (-b)
  left_inv f := Tmap_left ha b f
  right_inv f := by simpa using Tmap_left (inv_pos.mpr ha) (-b) f
  map_add' f g := by
    apply Lp.ext
    filter_upwards [Tmap_ae ha b (f+g), Lp.coeFn_add (Tmap ha b f) (Tmap ha b g),
      Tmap_ae ha b f, Tmap_ae ha b g, (dilation_quasi ha).ae_eq_comp
        (Lp.coeFn_add f g)] with x hx hsum hf hg hfg
    dsimp only [Function.comp_apply, Pi.add_apply] at hfg
    simp only [hx, hsum, Pi.add_apply, hf, hg, triangularAction, hfg, mul_add]
  map_smul' c f := by
    apply Lp.ext
    filter_upwards [Tmap_ae ha b (c • f), Lp.coeFn_smul c (Tmap ha b f),
      Tmap_ae ha b f, (dilation_quasi ha).ae_eq_comp (Lp.coeFn_smul c f)]
      with x hx hsm hf hcf
    dsimp only [Function.comp_apply, Pi.smul_apply] at hcf
    simp only [hx, hsm, Pi.smul_apply, hf, triangularAction, hcf,
      RingHom.id_apply, smul_eq_mul]
    ring
  norm_map' f := Tmap_norm ha b f

variable {a : ℝ} (ha : 0 < a) (b : ℝ)

theorem triangularUnitary_ae (f : H) :
    (triangularUnitary ha b f : ℝ → ℂ) =ᵐ[volume] triangularAction a b f :=
  Tmap_ae ha b f

theorem liftWave_ket (f : Wave) :
    (liftWave ha b f).ket = triangularUnitary ha b f.ket := by
  apply Lp.ext
  filter_upwards [(liftWave ha b f).ae_ket, triangularUnitary_ae ha b f.ket,
    (dilation_quasi ha).ae_eq_comp f.ae_ket] with x hx hT h
  dsimp only [Function.comp_apply] at h
  rw [hx, hT, triangularAction, h]
  rfl

theorem triangularUnitary_comp {c : ℝ} (hc : 0 < c) (d : ℝ) (f : H) :
    triangularUnitary ha b (triangularUnitary hc d f) =
      triangularUnitary (mul_pos ha hc) (b/c+a*d) f := by
  apply Lp.ext
  filter_upwards [triangularUnitary_ae ha b (triangularUnitary hc d f),
    triangularUnitary_ae (mul_pos ha hc) (b/c+a*d) f,
    (dilation_quasi ha).ae_eq_comp (triangularUnitary_ae hc d f)] with x hx hy hz
  rw [hx, hy, ← triangularAction_comp ha hc]
  dsimp only [Function.comp_apply, triangularAction] at hz ⊢
  rw [hz]

theorem liftWave_inner (f g : Wave) :
    ⟪(liftWave ha b f).ket,(liftWave ha b g).ket⟫_ℂ = ⟪f.ket,g.ket⟫_ℂ := by
  rw [liftWave_ket, liftWave_ket, LinearIsometryEquiv.inner_map_map]

variable {n : ℕ} (u : Ensemble n)

/-- Conjugate the original density operator by the unitary on the entire space. -/
theorem lift_op (g : H) :
    (lift ha b u).op g = triangularUnitary ha b (u.op ((triangularUnitary ha b).symm g)) := by
  simp only [Ensemble.op_apply, lift, liftWave_ket, LinearIsometryEquiv.inner_map_eq_flip,
    map_sum, map_smul]

theorem lift_range :
    LinearMap.range (lift ha b u).op.toLinearMap =
      (LinearMap.range u.op.toLinearMap).map (triangularUnitary ha b).toLinearEquiv.toLinearMap := by
  ext f
  constructor
  · rintro ⟨g, rfl⟩
    exact ⟨_, ⟨(triangularUnitary ha b).symm g, rfl⟩, (lift_op ha b u g).symm⟩
  · rintro ⟨_, ⟨g,rfl⟩, rfl⟩
    refine ⟨triangularUnitary ha b g, ?_⟩
    change (lift ha b u).op _ = triangularUnitary ha b (u.op g)
    rw [lift_op, LinearIsometryEquiv.symm_apply_apply]

theorem lift_finrank :
    Module.finrank ℂ (LinearMap.range (lift ha b u).op.toLinearMap) =
      Module.finrank ℂ (LinearMap.range u.op.toLinearMap) := by
  rw [lift_range, LinearEquiv.finrank_map_eq]

/-- Every trace-one ensemble remains normalized. -/
theorem lift_density (h : u.tr = 1) : IsDensity (lift ha b u).op :=
  Ensemble.isDensity _ ((lift_trace ha b u).trans h)

end JointEntropy.Cov
