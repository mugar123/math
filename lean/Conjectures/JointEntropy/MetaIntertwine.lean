import Conjectures.JointEntropy.MetaUnitary
import Conjectures.JointEntropy.CovQuantum

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace ENNReal
noncomputable section
namespace JointEntropy.Cov
open Quantum

/-! Intertwining phase-space displacements with the common unitary.
The extra phase cancels on density operators. -/

variable {a : ℝ} (ha : 0 < a) (b : ℝ) (d : ℝ × ℝ)

include ha in
lemma phase_displace (x : ℝ) :
    phase a b x * Complex.exp (I * (body a b d).2 * ↑(a*x : ℝ)) =
    conj (phase a b d.1) * (Complex.exp (I * d.2 * x) * phase a b (x-d.1)) := by
  simp only [body, phase, ← Complex.exp_conj, map_div₀, map_mul, map_pow,
    Complex.conj_I, Complex.conj_ofReal, map_ofNat, ← Complex.exp_add]
  apply congrArg Complex.exp
  have hn := Complex.ofReal_ne_zero.mpr ha.ne'
  push_cast
  field_simp
  ring

theorem unitary_displace (f : H) :
    triangularUnitary ha b (displacement (body a b d).1 (body a b d).2 f) =
    conj (phase a b d.1) • displacement d.1 d.2 (triangularUnitary ha b f) := by
  apply Lp.ext
  filter_upwards [
    triangularUnitary_ae ha b (displacement (body a b d).1 (body a b d).2 f),
    (dilation_quasi ha).ae_eq_comp (displacement_apply (body a b d).1 (body a b d).2 f),
    Lp.coeFn_smul (conj (phase a b d.1)) (displacement d.1 d.2 (triangularUnitary ha b f)),
    displacement_apply d.1 d.2 (triangularUnitary ha b f),
    (measurePreserving_sub_right volume d.1).quasiMeasurePreserving.ae_eq_comp
      (triangularUnitary_ae ha b f)] with x hu hd hs he ht
  dsimp only [Function.comp_apply] at hd ht
  rw [hu, hs, Pi.smul_apply, smul_eq_mul, he, ht, triangularAction, hd, triangularAction,
    ← mul_assoc, mul_assoc (↑(√a):ℂ), phase_displace ha b d,
    show (body a b d).1 = a*d.1 by rfl, mul_sub]
  ring

theorem lift_displaced_ket (f : Wave) :
    (liftWave ha b (f.shift (body a b d).1 (body a b d).2)).ket =
      conj (phase a b d.1) • ((liftWave ha b f).shift d.1 d.2).ket := by
  rw [liftWave_ket, Wave.shift_ket, unitary_displace, Wave.shift_ket, liftWave_ket]

theorem lift_displaced_op {n : ℕ} (u : Ensemble n) :
    (lift ha b (u.shift (body a b d).1 (body a b d).2)).op =
      ((lift ha b u).shift d.1 d.2).op := by
  ext1 g
  simp only [Ensemble.op_apply, lift, Ensemble.shift, lift_displaced_ket, inner_smul_left,
    Complex.conj_conj, smul_smul]
  apply Finset.sum_congr rfl
  intro i _
  rw [mul_right_comm, Complex.mul_conj, ← Complex.sq_norm, phase_norm, one_pow,
    Complex.ofReal_one, one_mul]

lemma lift_mix_op {ε : ℝ} (he : 0 < ε) (he' : ε < 1)
    (u : Ensemble 2) (v : Ensemble 1) :
    (lift ha b (mix u v ε)).op = (mix (lift ha b u) (lift ha b v) ε).op := by
  ext1 g
  rw [lift_op, mix_op _ _ he he', mix_op _ _ he he', lift_op, lift_op,
    map_add, map_smul, map_smul]

/-- Equality as operators between the implementation used in CovQuantum
and the construction with a common triangular unitary before the shifts. -/
theorem state_after_common_unitary {t : ℝ} (ht : 0 < t) (h : t ≤ T) (e : ℝ × ℝ) :
    (state ha b t d e).op =
    (mix ((lift ha b (seed t)).shift d.1 d.2) ((lift ha b ground).shift e.1 e.2) (t^2)).op := by
  rw [state, witness, lift_mix_op ha b (sq_pos_of_pos ht) (weight_lt ht h)]
  ext1 g
  rw [mix_op _ _ (sq_pos_of_pos ht) (weight_lt ht h), lift_displaced_op ha b d,
    lift_displaced_op ha b e, mix_op _ _ (sq_pos_of_pos ht) (weight_lt ht h)]

end JointEntropy.Cov
