import Conjectures.JointEntropy.MixedLimit
import Conjectures.JointEntropy.FockOperators

/-!
First and second moments of finite-energy density operators. The factors
are the identity, position and momentum on the joint form domain. We
derive a formula independent of the expansion by summing in the oscillator
basis. The double cutoffs converge in the squared column norms and in
all form pairings. The normalized Schwartz approximants have the same
limits, including the cross moment.
-/

open MeasureTheory InnerProductSpace Filter Topology
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.Quantum
open Fock (Factor X)
open High (level level_domain)

variable {ι : Type} {ρ : H →L[ℂ] H} {E : ℝ} {A B : H → H}

namespace Mixed

/-- The coefficient order corresponds to a conjugate-linear first
argument of the inner product. The real part gives symmetrized moments. -/
def moment (ρ : H →L[ℂ] H) (A B : H → H) : ℂ :=
  ∑' k, ⟪B (level k).ket, ρ (A (level k).ket)⟫_ℂ

/-- A common majorant for the diagonal and off-diagonal forms. -/
def bound (f : H) := 2 * Fock.energy f + ‖f‖ ^ 2

theorem bound_cut_le (u : ℕ → H) (n i : ℕ) (hf : Fock.FiniteEnergy (u i)) :
    bound (cut n u i) ≤ bound (u i) :=
  add_le_add (mul_le_mul_of_nonneg_left (cut_energy_le u n i hf) (by norm_num))
    (pow_le_pow_left₀ (norm_nonneg _) (norm_cut_le u n i) _)

theorem form_le (hA : Factor A) (hB : Factor B) {f : H} (hf : Fock.FiniteEnergy f) :
    ‖⟪A f, B f⟫_ℂ‖ ≤ bound f := by
  refine (norm_inner_le_norm _ _).trans ?_
  unfold bound
  nlinarith only [hA.norm_bound hf, hB.norm_bound hf, sq_nonneg (‖A f‖ - ‖B f‖)]

theorem factor_cut_tendsto (hA : Factor A) {u : ℕ → H} {i : ℕ}
    (hf : Fock.FiniteEnergy (u i)) :
    Tendsto (fun n => A (cut n u i)) atTop (𝓝 (A (u i))) := by
  refine (hA.proj_tendsto hf).congr' ?_
  filter_upwards [eventually_ge_atTop i] with n hn
  simp [cut, hn]

private theorem summable_coeff_sq {v : ι → H}
    (hv : Summable (fun i => ‖v i‖ ^ 2)) :
    Summable (fun p : ι × ℕ => ‖Fock.coeff (v p.1) p.2‖ ^ 2) := by
  apply (summable_prod_of_nonneg (fun _ => sq_nonneg _)).mpr
  exact ⟨fun i => (Fock.parseval (v i)).summable,
    hv.congr fun i => (Fock.parseval (v i)).tsum_eq.symm⟩

private theorem summable_entry {v w : ι → H}
    (hv : Summable (fun i => ‖v i‖ ^ 2)) (hw : Summable (fun i => ‖w i‖ ^ 2)) :
    Summable (fun p : ι × ℕ =>
      ⟪v p.1, (level p.2).ket⟫_ℂ * ⟪(level p.2).ket, w p.1⟫_ℂ) := by
  apply ((summable_coeff_sq hv).add (summable_coeff_sq hw)).of_norm_bounded
  intro p
  simp only [Fock.coeff, norm_mul, norm_inner_symm (v p.1)]
  nlinarith only [sq_nonneg (‖⟪(level p.2).ket, v p.1⟫_ℂ‖ -
    ‖⟪(level p.2).ket, w p.1⟫_ℂ‖), sq_nonneg ‖⟪(level p.2).ket, v p.1⟫_ℂ‖,
    sq_nonneg ‖⟪(level p.2).ket, w p.1⟫_ℂ‖]

end Mixed

open Mixed

namespace IsExpansion

variable {u : ι → H}

theorem bound_sum (h : IsExpansion ρ u) (he : HasEnergy ρ E) :
    HasSum (fun i => bound (u i)) (2*E + 1) :=
  (((h.hasEnergy_iff.mp he).2).mul_left 2).add h.mass

theorem factor_summable (h : IsExpansion ρ u) (he : HasEnergy ρ E) (hA : Factor A) :
    Summable (fun i => ‖A (u i)‖ ^ 2) :=
  (h.bound_sum he).summable.of_nonneg_of_le (fun _ => sq_nonneg _)
    fun i => hA.norm_bound ((h.hasEnergy_iff.mp he).1 i)

private theorem entry_column (h : IsExpansion ρ u) (he : HasEnergy ρ E)
    (hA : Factor A) (hB : Factor B) (k : ℕ) :
    HasSum (fun i => ⟪A (u i), (level k).ket⟫_ℂ * ⟪(level k).ket, B (u i)⟫_ℂ)
      ⟪B (level k).ket, ρ (A (level k).ket)⟫_ℂ := by
  refine ((h.apply (A (level k).ket)).mapL (innerSL ℂ (B (level k).ket))).congr_fun ?_
  intro i
  have hk := (Fock.wave_forms (level_domain k)).finiteEnergy
  have hi := (h.hasEnergy_iff.mp he).1 i
  rw [innerSL_apply_apply, inner_smul_right, hA.symmetric hi hk, hB.symmetric hk hi]

/-- The oscillator-basis series is convergent. Its sum is the same
complex moment for every normalized expansion of the operator. -/
theorem moment_sums (h : IsExpansion ρ u) (he : HasEnergy ρ E)
    (hA : Factor A) (hB : Factor B) :
    HasSum (fun k => ⟪B (level k).ket, ρ (A (level k).ket)⟫_ℂ) (moment ρ A B) ∧
    HasSum (fun i => ⟪A (u i), B (u i)⟫_ℂ) (moment ρ A B) := by
  have hs := summable_entry (v := fun i => A (u i)) (w := fun i => B (u i))
    (h.factor_summable he hA) (h.factor_summable he hB)
  have hc := hs.prod_symm.hasSum.prod_fiberwise (h.entry_column he hA hB)
  have hr := hs.hasSum.prod_fiberwise (g := fun i => ⟪A (u i), B (u i)⟫_ℂ)
    fun i => by
      simpa only [Fock.basis_apply] using
        Fock.basis.hasSum_inner_mul_inner (A (u i)) (B (u i))
  refine ⟨hc.summable.hasSum, ?_⟩
  unfold moment
  apply hr.summable.hasSum_iff.mpr
  rw [hr.tsum_eq, hc.tsum_eq]
  exact ((Equiv.prodComm ℕ ι).tsum_eq (fun p : ι × ℕ =>
    ⟪A (u p.1), (level p.2).ket⟫_ℂ * ⟪(level p.2).ket, B (u p.1)⟫_ℂ)).symm

theorem real_moment (h : IsExpansion ρ u) (he : HasEnergy ρ E)
    (hA : Factor A) (hB : Factor B) :
    HasSum (fun i => (⟪A (u i), B (u i)⟫_ℂ).re) (moment ρ A B).re :=
  Complex.hasSum_re (h.moment_sums he hA hB).2

theorem square_moment (h : IsExpansion ρ u) (he : HasEnergy ρ E)
    (hA : Factor A) :
    HasSum (fun i => ‖A (u i)‖ ^ 2) (moment ρ A A).re :=
  (h.real_moment he hA hA).congr_fun fun i =>
    (inner_self_eq_norm_sq (𝕜 := ℂ) (A (u i))).symm

/-- The expected energy of the two uncentered quadratures. -/
theorem quadrature_energy (h : IsExpansion ρ u) (he : HasEnergy ρ E) :
    (moment ρ X X).re + (moment ρ Fock.P Fock.P).re = 2*E + 1 := by
  have hp := (h.square_moment he .position).add (h.square_moment he .momentum)
  exact hp.unique ((h.bound_sum he).congr_fun fun i => ((h.hasEnergy_iff.mp he).1 i).identity)

/-- The antisymmetric part is determined by the canonical commutator. -/
theorem mixed_ccr (h : IsExpansion ρ u) (he : HasEnergy ρ E) :
    2 * (moment ρ X Fock.P).im = 1 := by
  have hs := Complex.hasSum_im (h.moment_sums he .position .momentum).2
  exact (hs.mul_left 2).unique
    (h.mass.congr_fun fun i => ((h.hasEnergy_iff.mp he).1 i).graph.ccr)

end IsExpansion

namespace Mixed

variable {u : ℕ → H}

theorem factor_distance_le (hA : Factor A) {i : ℕ}
    (hi : Fock.FiniteEnergy (u i)) (n : ℕ) :
    ‖A (cut n u i) - A (u i)‖ ^ 2 ≤ 4 * bound (u i) := by
  have hc := (hA.norm_bound (cut_finite u n i)).trans (bound_cut_le u n i hi)
  have hb : ‖A (u i)‖ ^ 2 ≤ bound (u i) := hA.norm_bound hi
  refine (pow_le_pow_left₀ (norm_nonneg _) (norm_sub_le _ _) 2).trans ?_
  nlinarith only [hc, hb, sq_nonneg (‖A (cut n u i)‖ - ‖A (u i)‖)]

end Mixed

namespace IsExpansion

variable {u : ℕ → H}

theorem cut_distance_summable (h : IsExpansion ρ u) (he : HasEnergy ρ E)
    (hA : Factor A) (n : ℕ) :
    Summable (fun i => ‖A (cut n u i) - A (u i)‖ ^ 2) :=
  ((h.bound_sum he).summable.mul_left 4).of_nonneg_of_le
    (fun _ => sq_nonneg _) (fun i => factor_distance_le hA ((h.hasEnergy_iff.mp he).1 i) n)

/-- Hilbert–Schmidt convergence written as a sum over columns. -/
theorem cut_distance_tendsto (h : IsExpansion ρ u) (he : HasEnergy ρ E)
    (hA : Factor A) :
    Tendsto (fun n => ∑' i, ‖A (cut n u i) - A (u i)‖ ^ 2) atTop (𝓝 0) := by
  have hf := (h.hasEnergy_iff.mp he).1
  have ht (i : ℕ) : Tendsto (fun n => ‖A (cut n u i) - A (u i)‖ ^ 2) atTop (𝓝 0) := by
    simpa only [sub_self, norm_zero, zero_pow (by decide : 2 ≠ 0)] using
      (((factor_cut_tendsto hA (hf i)).sub_const (A (u i))).norm.pow 2)
  have hs := tendsto_tsum_of_dominated_convergence
    (f := fun n i => ‖A (cut n u i) - A (u i)‖ ^ 2)
    (g := fun _ => (0:ℝ)) ((h.bound_sum he).summable.mul_left 4) ht
    (Eventually.of_forall fun n i => (Real.norm_of_nonneg (sq_nonneg _)).trans_le
      (factor_distance_le hA (hf i) n))
  simpa only [tsum_zero] using hs

theorem cut_moment_tendsto (h : IsExpansion ρ u) (he : HasEnergy ρ E)
    (hA : Factor A) (hB : Factor B) :
    Tendsto (fun n => ∑' i, ⟪A (cut n u i), B (cut n u i)⟫_ℂ)
      atTop (𝓝 (moment ρ A B)) := by
  have hf := (h.hasEnergy_iff.mp he).1
  rw [← (h.moment_sums he hA hB).2.tsum_eq]
  refine tendsto_tsum_of_dominated_convergence (h.bound_sum he).summable ?_
    (Eventually.of_forall fun n i => ?_)
  · exact fun i => (factor_cut_tendsto hA (hf i)).inner (𝕜 := ℂ)
      (factor_cut_tendsto hB (hf i))
  · exact (form_le hA hB (cut_finite u n i)).trans (bound_cut_le u n i (hf i))

/-- The same limit for the normalized finite ensembles with a positive
vacuum component. -/
theorem approx_moment_tendsto (h : IsExpansion ρ u) (he : HasEnergy ρ E)
    (hA : Factor A) (hB : Factor B) :
    Tendsto (fun n => ∑ i, ⟪A (approx u n i).ket, B (approx u n i).ket⟫_ℂ)
      atTop (𝓝 (moment ρ A B)) := by
  refine h.approx_tendsto (fun f => ⟪A f, B f⟫_ℂ) (by simp [hA.zero, hB.zero]) ?_
    (h.cut_moment_tendsto he hA hB)
  intro c f
  rw [hA.smul, hB.smul, inner_smul_left, inner_smul_right, Complex.conj_ofReal,
    ← mul_assoc, ← Complex.ofReal_mul, sq, Complex.real_smul]

end IsExpansion

namespace Mixed

/-- First moment of a quadrature. -/
def mean (ρ : H →L[ℂ] H) (A : H → H) := (moment ρ id A).re

/-- Centered symmetrized covariance entry. -/
def covEntry (ρ : H →L[ℂ] H) (A B : H → H) :=
  (moment ρ A B).re - mean ρ A * mean ρ B

end Mixed

namespace Ensemble
variable {n : ℕ} (w : Ensemble n)

theorem moment_eq_sum (hd : IsDensity w.op) (he : HasEnergy w.op E)
    (hA : Factor A) (hB : Factor B) :
    moment w.op A B = ∑ i, ⟪A (w i).ket, B (w i).ket⟫_ℂ :=
  ((w.isExpansion hd).moment_sums he hA hB).2.unique (hasSum_fintype _)

/-- Agreement with the three differentiable quadratic forms. -/
theorem moment_eq_forms (hd : IsDensity w.op) (he : HasEnergy w.op E)
    (hw : ∀ i, (w i).InDomain) :
    (moment w.op X X).re = Cov.formXX w hw ∧
    (moment w.op Fock.P Fock.P).re = Cov.formPP w hw ∧
    (moment w.op X Fock.P).re = w.symMoment hw := by
  have h := w.isExpansion hd
  have hx := (h.square_moment he .position).unique (hasSum_fintype _)
  have hp := (h.square_moment he .momentum).unique (hasSum_fintype _)
  have hc := (h.real_moment he .position .momentum).unique (hasSum_fintype _)
  simp only [(Fock.wave_eval (hw _)).1, (Fock.wave_eval (hw _)).2] at hx hp hc
  exact ⟨hx, hp, hc⟩

end Ensemble

namespace IsExpansion
variable {u : ℕ → H}

theorem approx_operator_moment (h : IsExpansion ρ u) (he : HasEnergy ρ E)
    (hA : Factor A) (hB : Factor B) :
    Tendsto (fun n => moment (approx u n).op A B) atTop (𝓝 (moment ρ A B)) := by
  refine (h.approx_moment_tendsto he hA hB).congr' (Eventually.of_forall fun n => ?_)
  exact ((approx u n).moment_eq_sum (h.approx_density n) (h.approx_hasEnergy n) hA hB).symm

theorem approx_mean (h : IsExpansion ρ u) (he : HasEnergy ρ E) (hA : Factor A) :
    Tendsto (fun n => mean (approx u n).op A) atTop (𝓝 (mean ρ A)) :=
  (Complex.continuous_re.tendsto _).comp (h.approx_operator_moment he .identity hA)

theorem approx_covariance (h : IsExpansion ρ u) (he : HasEnergy ρ E)
    (hA : Factor A) (hB : Factor B) :
    Tendsto (fun n => covEntry (approx u n).op A B) atTop (𝓝 (covEntry ρ A B)) :=
  ((Complex.continuous_re.tendsto _).comp (h.approx_operator_moment he hA hB)).sub
    ((h.approx_mean he hA).mul (h.approx_mean he hB))

end IsExpansion










end JointEntropy.Quantum
