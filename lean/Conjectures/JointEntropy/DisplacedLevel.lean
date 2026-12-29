import Conjectures.JointEntropy.MixedSaturationGraph
import Conjectures.JointEntropy.MetaIntertwine

/-! A nontrivial phase-space displacement of the vacuum has nonzero
projection onto the one-photon level. In fact every oscillator coefficient
is then nonzero. We use the lowering relation and completeness, including
the case of a pure momentum displacement. -/

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped InnerProductSpace SchwartzMap ComplexConjugate
noncomputable section
namespace JointEntropy.Fock
open Quantum High

variable {q p : ℝ}

/-- The eigenvalue is p − iq for the lowering operator P − iX. -/
theorem displaced_vacuum_eigen (q p : ℝ) :
    let v := displacement q p vacuum.ket
    P v - I • X v = ((p:ℂ) - I*q) • v := by
  let g := Path.displace q p (levelSchwartz 0)
  have he : Path.P g - I • Path.X g = ((p:ℂ) - I*q) • g := by
    unfold g
    rw [Path.P_displace, Path.X_displace, Path.vacuum_annihilation]
    simp only [map_add, map_smul]
    module
  have hh := congrArg (SchwartzMap.toLpCLM ℂ ℂ 2 volume) he
  rw [map_sub, map_smul, map_smul] at hh
  simpa only [SchwartzMap.toLpCLM_apply, Path.P_toLp, Path.X_toLp, g,
    Path.displace_toLp, levelSchwartz_ket, level_zero] using hh

theorem displaced_vacuum_recurrence (q p : ℝ) (n : ℕ) :
    let v := displacement q p vacuum.ket
    ((p:ℂ) - I*q) * coeff v n = -I * ↑(√(2*(n+1:ℝ))) * coeff v (n+1) := by
  have hd := (wave_forms (Wave.vacuum_domain.shift q p)).finiteEnergy
  rw [Wave.shift_ket] at hd
  have h := hd.graph.lower_coeff n
  rw [displaced_vacuum_eigen, coeff, inner_smul_right] at h
  exact h

private lemma lowering_factor_ne (n : ℕ) : -I * ↑(√(2*(n+1:ℝ))) ≠ (0:ℂ) :=
  mul_ne_zero (neg_ne_zero.mpr Complex.I_ne_zero)
    (Complex.ofReal_ne_zero.mpr (by positivity))

/-- If the zeroth coefficient vanished, the recurrence would kill every
coefficient, contradicting unitarity of the displacement. -/
theorem displaced_vacuum_ground_ne (q p : ℝ) :
    coeff (displacement q p vacuum.ket) 0 ≠ 0 := by
  intro h0
  have hz : displacement q p vacuum.ket = 0 := by
    apply eq_zero_of_inner_zero
    intro n
    change coeff _ n = 0
    induction n with
    | zero => exact h0
    | succ n ih =>
      have h := displaced_vacuum_recurrence q p n
      dsimp only at h
      rw [ih, mul_zero] at h
      exact (mul_eq_zero.mp h.symm).resolve_left (lowering_factor_ne n)
  have he := (displacement q p).injective (hz.trans (map_zero _).symm)
  have hv := vacuum_norm
  rw [he, inner_zero_right] at hv
  exact zero_ne_one hv

theorem displaced_vacuum_coeff_ne (h : (q,p) ≠ (0,0)) (n : ℕ) :
    coeff (displacement q p vacuum.ket) n ≠ 0 := by
  have ha : (p:ℂ) - I*q ≠ 0 := by
    intro he
    apply h
    apply Prod.ext
    · simpa [Complex.I_mul_im] using congrArg Complex.im he
    · simpa [Complex.I_mul_re] using congrArg Complex.re he
  induction n with
  | zero => exact displaced_vacuum_ground_ne q p
  | succ n ih =>
    intro hz
    have he := displaced_vacuum_recurrence q p n
    dsimp only at he
    rw [hz, mul_zero] at he
    exact mul_ne_zero ha ih he

/-- The one-photon amplitude vanishes precisely at zero displacement. -/
theorem displaced_vacuum_one_iff :
    ⟪(level 1).ket, (vacuum.shift q p).ket⟫_ℂ ≠ 0 ↔ (q,p) ≠ (0,0) := by
  rw [Wave.shift_ket]
  refine ⟨?_, fun h => displaced_vacuum_coeff_ne h 1⟩
  intro hn h
  obtain ⟨rfl, rfl⟩ := Prod.mk.inj h
  have he := displaced_vacuum_recurrence 0 0 0
  simp only [Complex.ofReal_zero, mul_zero, sub_zero, zero_mul] at he
  exact hn ((mul_eq_zero.mp he.symm).resolve_left (lowering_factor_ne 0))

/-- The orthogonal one-photon projector itself gives a nonzero vector. -/
theorem displaced_vacuum_one_projection (h : (q,p) ≠ (0,0)) :
    rankOne ℂ (level 1).ket (level 1).ket (vacuum.shift q p).ket ≠ 0 := by
  rw [rankOne_apply]
  refine smul_ne_zero (displaced_vacuum_one_iff.mpr h) ?_
  intro hz
  have he := level_norm 1
  rw [hz, inner_zero_right] at he
  exact zero_ne_one he

/-- The displaced vacuum therefore lies outside the span of levels zero
and n for every n ≥ 2, in particular the pair of seed levels zero and three. -/
theorem displaced_vacuum_not_mem_pair (h : (q,p) ≠ (0,0)) {n : ℕ} (hn : 2 ≤ n) :
    (vacuum.shift q p).ket ∉ Submodule.span ℂ {vacuum.ket, (level n).ket} := by
  intro hm
  obtain ⟨a, b, he⟩ := Submodule.mem_span_pair.mp hm
  apply displaced_vacuum_one_iff.mpr h
  rw [← he, inner_add_right, inner_smul_right, inner_smul_right, ← level_zero,
    level_orthogonal (show 1 ≠ 0 by decide), level_orthogonal (show 1 ≠ n by omega),
    mul_zero, mul_zero, add_zero]

private theorem compose_displacements (d e : ℝ × ℝ) (v : H) :
    displacement d.1 d.2 (displacement (e-d).1 (e-d).2 v) =
      Complex.exp (-I * (e-d).2 * d.1) • displacement e.1 e.2 v := by
  apply Lp.ext
  filter_upwards [displacement_apply d.1 d.2 (displacement (e-d).1 (e-d).2 v),
    (measurePreserving_sub_right volume d.1).quasiMeasurePreserving.ae_eq_comp
      (displacement_apply (e-d).1 (e-d).2 v),
    Lp.coeFn_smul (Complex.exp (-I * (e-d).2 * d.1)) (displacement e.1 e.2 v),
    displacement_apply e.1 e.2 v] with y hd he hs hy
  dsimp only [Function.comp_apply] at he
  rw [hd, he, hs, Pi.smul_apply, smul_eq_mul, hy, Prod.fst_sub, Prod.snd_sub,
    show y - d.1 - (e.1 - d.1) = y - e.1 by ring, ← mul_assoc, ← Complex.exp_add,
    ← mul_assoc, ← Complex.exp_add]
  push_cast
  ring_nf

/-- After undoing the first shift and the common triangular unitary, the
other shifted vacuum has a nonzero one-photon component for every pair
of distinct shifts. The phases in the displacement identities are retained. -/
theorem one_photon_after_undo {a : ℝ} (ha : 0 < a) (b : ℝ)
    {d e : ℝ × ℝ} (hne : d ≠ e) :
    let U := Cov.triangularUnitary ha b
    ⟪(level 1).ket, U.symm ((displacement d.1 d.2).symm
      (displacement e.1 e.2 (U vacuum.ket)))⟫_ℂ ≠ 0 := by
  intro U
  let s := Cov.body a b (e-d)
  have hs : (s.1, s.2) ≠ (0,0) := by
    intro hz
    obtain ⟨hx, hp⟩ := Prod.mk.inj hz
    have hu : (e-d).1 = 0 := (mul_eq_zero.mp hx).resolve_left ha.ne'
    change a⁻¹*(e-d).2 - b*(e-d).1 = 0 at hp
    rw [hu, mul_zero, sub_zero] at hp
    have hv : (e-d).2 = 0 := (mul_eq_zero.mp hp).resolve_left (inv_ne_zero ha.ne')
    exact hne (sub_eq_zero.mp (show e-d = 0 from Prod.ext hu hv)).symm
  have he : displacement d.1 d.2 (U (displacement s.1 s.2 vacuum.ket)) =
      conj (Cov.phase a b (e-d).1) •
        Complex.exp (-I * (e-d).2 * d.1) • displacement e.1 e.2 (U vacuum.ket) := by
    unfold U s
    rw [Cov.unitary_displace, map_smul, compose_displacements]
  intro hz
  apply displaced_vacuum_coeff_ne hs 1
  rw [coeff, ← U.inner_map_map, ← (displacement d.1 d.2).inner_map_map, he,
    inner_smul_right, inner_smul_right, LinearIsometryEquiv.inner_map_eq_flip,
    LinearIsometryEquiv.inner_map_eq_flip, hz, mul_zero, mul_zero]


end JointEntropy.Fock
