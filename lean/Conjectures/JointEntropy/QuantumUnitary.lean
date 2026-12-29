import Conjectures.JointEntropy.Quantum

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.Quantum

/-! Unitary phase-space displacements on all of complex L². -/

private theorem displace_L2 (q k r : ℝ) (f : H) :
    MemLp (fun x : ℝ => Complex.exp (I * k * ↑(x+r)) * f (x-q)) 2 volume := by
  have he := (Lp.memLp f).comp_measurePreserving (measurePreserving_sub_right volume q)
  have hc : Continuous (fun x : ℝ => Complex.exp (I * k * ↑(x+r))) := by fun_prop
  refine he.congr_norm (hc.aestronglyMeasurable.mul he.aestronglyMeasurable)
    (ae_of_all _ fun x => ?_)
  simp [Complex.norm_exp]

private def D (q k r : ℝ) (f : H) : H := (displace_L2 q k r f).toLp _

private lemma D_ae (q k r : ℝ) (f : H) :
    (D q k r f : ℝ → ℂ) =ᵐ[volume]
      (fun x : ℝ => Complex.exp (I * k * ↑(x+r)) * f (x-q)) :=
  (displace_L2 q k r f).coeFn_toLp

private lemma D_left (q k r : ℝ) (f : H) :
    D (-q) (-k) (r+q) (D q k r f) = f := by
  apply Lp.ext
  filter_upwards [D_ae (-q) (-k) (r+q) (D q k r f),
    (measurePreserving_sub_right volume (-q)).quasiMeasurePreserving.ae_eq_comp
      (D_ae q k r f)] with x hx hy
  dsimp only [Function.comp_apply] at hy
  rw [hx, hy, ← mul_assoc, ← Complex.exp_add, show x - -q - q = x by ring]
  push_cast
  ring_nf
  simp

private lemma D_norm (q k r : ℝ) (f : H) : ‖D q k r f‖ = ‖f‖ := by
  have h : ⟪D q k r f,D q k r f⟫_ℂ = ⟪f,f⟫_ℂ := by
    rw [L2.inner_def, L2.inner_def,
      ← integral_sub_right_eq_self (fun x => ⟪f x,f x⟫_ℂ) q]
    apply integral_congr_ae
    filter_upwards [D_ae q k r f] with x hx
    rw [hx, inner_self_eq_norm_sq_to_K, inner_self_eq_norm_sq_to_K]
    simp [Complex.norm_exp]
  have h' := congrArg Complex.re h
  change RCLike.re ⟪D q k r f,D q k r f⟫_ℂ = RCLike.re ⟪f,f⟫_ℂ at h'
  rw [inner_self_eq_norm_sq, inner_self_eq_norm_sq] at h'
  exact (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).mp h'

/-- The unitary which implements translation by q and modulation by k. -/
def displacement (q k : ℝ) : H ≃ₗᵢ[ℂ] H where
  toFun := D q k 0
  invFun := D (-q) (-k) q
  left_inv f := by simpa using D_left q k 0 f
  right_inv f := by simpa using D_left (-q) (-k) q f
  map_add' f g := by
    apply Lp.ext
    filter_upwards [D_ae q k 0 (f+g), Lp.coeFn_add (D q k 0 f) (D q k 0 g),
      D_ae q k 0 f, D_ae q k 0 g,
      (measurePreserving_sub_right volume q).quasiMeasurePreserving.ae_eq_comp
        (Lp.coeFn_add f g)] with x hx hsum hf hg hfg
    dsimp only [Function.comp_apply, Pi.add_apply] at hfg
    rw [hx, hsum, Pi.add_apply, hf, hg, hfg, mul_add]
  map_smul' c f := by
    apply Lp.ext
    filter_upwards [D_ae q k 0 (c • f), Lp.coeFn_smul c (D q k 0 f),
      D_ae q k 0 f, (measurePreserving_sub_right volume q).quasiMeasurePreserving.ae_eq_comp
        (Lp.coeFn_smul c f)] with x hx hsm hf hcf
    dsimp only [Function.comp_apply, Pi.smul_apply] at hcf
    simp only [hx, hsm, Pi.smul_apply, hf, hcf, RingHom.id_apply, smul_eq_mul]
    ring
  norm_map' f := D_norm q k 0 f

theorem displacement_apply (q k : ℝ) (f : H) :
    (displacement q k f : ℝ → ℂ) =ᵐ[volume]
      (fun x : ℝ => Complex.exp (I * k * x) * f (x-q)) := by
  simpa only [add_zero] using! D_ae q k 0 f

theorem Wave.shift_ket (f : Wave) (q k : ℝ) :
    (f.shift q k).ket = displacement q k f.ket := by
  apply Lp.ext
  filter_upwards [(f.shift q k).ae_ket, displacement_apply q k f.ket,
    (measurePreserving_sub_right volume q).quasiMeasurePreserving.ae_eq_comp
      f.ae_ket] with x hx hD h
  dsimp only [Function.comp_apply] at h
  rw [hx, hD, h]
  rfl

theorem Ensemble.shift_op {n : ℕ} (u : Ensemble n) (q k : ℝ) (g : H) :
    (u.shift q k).op g = displacement q k (u.op ((displacement q k).symm g)) := by
  simp only [op_apply, shift, Wave.shift_ket, LinearIsometryEquiv.inner_map_eq_flip,
    map_sum, map_smul]


lemma scaled_rank_apply (f : Wave) (a : ℝ) (g : H) :
    ⟪(f.scale a).ket, g⟫_ℂ • (f.scale a).ket =
      ((a:ℂ)^2) • (⟪f.ket, g⟫_ℂ • f.ket) := by
  rw [Wave.scale_ket, inner_smul_left, Complex.conj_ofReal, smul_smul, smul_smul]
  congr 1
  ring

theorem mix_op (u : Ensemble 2) (v : Ensemble 1) {ε : ℝ} (he : 0 < ε) (he' : ε < 1)
    (g : H) :
    (mix u v ε).op g = (↑(1-ε):ℂ) • u.op g + (ε:ℂ) • v.op g := by
  simp only [Ensemble.op_apply, mix, Fin.sum_univ_three, Fin.sum_univ_two, Fin.sum_univ_one,
    Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
    Matrix.head_cons, Matrix.tail_cons, scaled_rank_apply,
    c_sqrt_sq he.le, c_sqrt_sq (sub_nonneg.mpr he'.le), smul_add]

/-- Every input sees the convex combination of the two unitary conjugates. -/
theorem witness_op (t : ℝ) {ε : ℝ} (he : 0 < ε) (he' : ε < 1)
    (q₀ k₀ q₁ k₁ : ℝ) (g : H) :
    (witness t ε q₀ k₀ q₁ k₁).op g =
      (↑(1-ε):ℂ) • displacement q₀ k₀ ((seed t).op ((displacement q₀ k₀).symm g)) +
      (ε:ℂ) • displacement q₁ k₁ (ground.op ((displacement q₁ k₁).symm g)) := by
  rw [witness, mix_op _ _ he he', Ensemble.shift_op, Ensemble.shift_op]

end JointEntropy.Quantum
