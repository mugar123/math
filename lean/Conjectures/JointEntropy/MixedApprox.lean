import Conjectures.JointEntropy.MixedEnergy
import Conjectures.JointEntropy.FockSchwartz

/-!
Finite Schwartz ensembles with a strictly positive vacuum component.
After a simultaneous cutoff in the number basis and the ensemble, shrink
the retained amplitudes slightly and put all missing mass in the vacuum.
The construction is normalized even if the entire cutoff vanishes.
-/

open MeasureTheory InnerProductSpace Filter Topology Real
open scoped ComplexConjugate InnerProductSpace SchwartzMap
noncomputable section
namespace JointEntropy.Quantum
open High

variable {ρ : H →L[ℂ] H} {u : ℕ → H} {E : ℝ}

namespace Mixed

def attenuation (n : ℕ) : ℝ := 1 - (↑(n+2) : ℝ)⁻¹

theorem attenuation_bounds (n : ℕ) : 0 < attenuation n ∧ attenuation n < 1 := by
  have hp : 1 < (↑(n+2) : ℝ) := by exact_mod_cast (by omega : 1 < n+2)
  exact ⟨sub_pos.mpr (inv_lt_one_of_one_lt₀ hp),
    sub_lt_self _ (inv_pos.mpr (zero_lt_one.trans hp))⟩

theorem attenuation_tendsto : Tendsto attenuation atTop (𝓝 1) := by
  have ht : Tendsto (fun n : ℕ => (↑(n+2) : ℝ)⁻¹) atTop (𝓝 0) :=
    tendsto_inv_atTop_nhds_zero_nat.comp (tendsto_add_atTop_nat 2)
  unfold attenuation
  simpa only [sub_zero] using (tendsto_const_nhds (x := (1:ℝ))).sub ht

/-- The probability assigned to the vacuum. -/
def residual (u : ℕ → H) (n : ℕ) : ℝ :=
  1 - attenuation n ^ 2 * ∑' i, ‖cut n u i‖ ^ 2

theorem cut_sum (u : ℕ → H) (n : ℕ) {A : Type} [NormedAddCommGroup A]
    (F : H → A) (h0 : F 0 = 0) :
    (∑' i, F (cut n u i)) = ∑ i : Fin (n+1), F (Fock.proj n (u i.val)) := by
  rw [tsum_eq_sum (s := Finset.range (n+1)) (fun i hi => ?_)]
  · rw [← Fin.sum_univ_eq_sum_range]
    exact Finset.sum_congr rfl fun i _ => by
      simp [cut, Nat.le_of_lt_succ i.isLt]
  · have hn : ¬ i ≤ n := by simpa [Finset.mem_range, Nat.lt_succ_iff] using hi
    simp [cut, hn, h0]

/-- Every approximant has n+2 columns including the pure Gaussian. -/
def approx (u : ℕ → H) (n : ℕ) : Ensemble (n+2) :=
  Fin.cons (α := fun _ => Wave) (vacuum.scale (√(residual u n)))
    (fun i : Fin (n+1) =>
      (Fock.asWave (Fock.projSchwartz n (u i.val))).scale (attenuation n))

theorem approx_zero (u : ℕ → H) (n : ℕ) :
    approx u n 0 = vacuum.scale (√(residual u n)) := Fin.cons_zero _ _

theorem approx_succ (u : ℕ → H) (n : ℕ) (i : Fin (n+1)) :
    approx u n i.succ =
      (Fock.asWave (Fock.projSchwartz n (u i.val))).scale (attenuation n) :=
  Fin.cons_succ _ _ _

theorem approx_domain (u : ℕ → H) (n : ℕ) (i : Fin (n+2)) :
    (approx u n i).InDomain := by
  cases i using Fin.cases with
  | zero =>
    rw [approx_zero]
    exact Wave.vacuum_domain.scale _
  | succ i =>
    rw [approx_succ]
    exact (Fock.asWave_domain _).scale _

theorem approx_schwartz (u : ℕ → H) (n : ℕ) (i : Fin (n+2)) :
    ∃ s : 𝓢(ℝ,ℂ), (approx u n i).ψ = ⇑s := by
  cases i using Fin.cases with
  | zero =>
    refine ⟨(↑(√(residual u n)) : ℂ) • Fock.levelSchwartz 0, ?_⟩
    funext x
    rw [approx_zero, smul_apply, Fock.levelSchwartz_apply, level_zero]
    rfl
  | succ i =>
    refine ⟨(↑(attenuation n) : ℂ) • Fock.projSchwartz n (u i.val), ?_⟩
    funext x
    rw [approx_succ, smul_apply]
    rfl

end Mixed

open Mixed

namespace IsExpansion

theorem cut_mass_le (h : IsExpansion ρ u) (n : ℕ) : (∑' i, ‖cut n u i‖ ^ 2) ≤ 1 := by
  have he (i) : ‖cut n u i‖ ^ 2 ≤ ‖u i‖ ^ 2 :=
    pow_le_pow_left₀ (norm_nonneg _) (norm_cut_le u n i) _
  have hs := h.mass.summable.of_nonneg_of_le (fun _ => sq_nonneg _) he
  exact hasSum_le he hs.hasSum h.mass

theorem residual_pos (h : IsExpansion ρ u) (n : ℕ) : 0 < residual u n := by
  have hp := attenuation_bounds n
  have hlt : attenuation n ^ 2 < 1 := by nlinarith [hp.1, hp.2]
  exact sub_pos.mpr ((mul_le_of_le_one_right (sq_nonneg _) (h.cut_mass_le n)).trans_lt hlt)

theorem residual_tendsto (h : IsExpansion ρ u) :
    Tendsto (residual u) atTop (𝓝 0) := by
  have ht := (tendsto_const_nhds (x := (1:ℝ))).sub
    ((attenuation_tendsto.pow 2).mul h.cut_mass_tendsto)
  unfold Mixed.residual
  simpa only [one_pow, one_mul, sub_self] using ht

variable {A : Type} [NormedAddCommGroup A] [NormedSpace ℝ A]

theorem approx_sum (h : IsExpansion ρ u) (n : ℕ) (F : H → A) (h0 : F 0 = 0)
    (hscale : ∀ (c : ℝ) (f : H), F ((c : ℂ) • f) = c^2 • F f) :
    (∑ i, F (approx u n i).ket) =
      residual u n • F vacuum.ket + attenuation n ^ 2 • ∑' i, F (cut n u i) := by
  rw [Fin.sum_univ_succ, approx_zero, Wave.scale_ket, hscale,
    Real.sq_sqrt (h.residual_pos n).le, cut_sum u n F h0, Finset.smul_sum]
  simp only [approx_succ, Wave.scale_ket, Fock.asWave_ket, Fock.projSchwartz_ket, hscale]

/-- A homogeneous quadratic observable has the same limit for the
normalized finite ensembles as for the unnormalized double cutoffs. -/
theorem approx_tendsto (h : IsExpansion ρ u) (F : H → A) (h0 : F 0 = 0)
    (hscale : ∀ (c : ℝ) (f : H), F ((c : ℂ) • f) = c^2 • F f) {a : A}
    (ht : Tendsto (fun n => ∑' i, F (cut n u i)) atTop (𝓝 a)) :
    Tendsto (fun n => ∑ i, F (approx u n i).ket) atTop (𝓝 a) := by
  simp_rw [h.approx_sum _ F h0 hscale]
  simpa only [one_pow, one_smul, zero_smul, zero_add] using
    (h.residual_tendsto.smul (tendsto_const_nhds (x := F vacuum.ket))).add
      ((attenuation_tendsto.pow 2).smul ht)

theorem approx_mass (h : IsExpansion ρ u) (n : ℕ) :
    (∑ i, ‖(approx u n i).ket‖ ^ 2) = 1 := by
  have hv : ‖vacuum.ket‖ ^ 2 = 1 := by
    rw [← inner_self_eq_norm_sq (𝕜 := ℂ), vacuum_norm, RCLike.one_re]
  rw [h.approx_sum n (fun f => ‖f‖ ^ 2) (by simp) ?_, hv, smul_eq_mul, smul_eq_mul,
    mul_one, Mixed.residual, sub_add_cancel]
  intro c f
  rw [norm_smul, mul_pow, Complex.norm_real, Real.norm_eq_abs, sq_abs, smul_eq_mul]

theorem approx_expansion (h : IsExpansion ρ u) (n : ℕ) :
    IsExpansion (approx u n).op (fun i => (approx u n i).ket) := by
  refine ⟨?_, hasSum_fintype _⟩
  rw [← h.approx_mass n]
  exact hasSum_fintype _

theorem approx_density (h : IsExpansion ρ u) (n : ℕ) :
    IsDensity (approx u n).op := (h.approx_expansion n).isDensity

theorem approx_trace (h : IsExpansion ρ u) (n : ℕ) : (approx u n).tr = 1 :=
  ((approx u n).trace_eq Fock.basis).unique ((h.approx_density n).2 Fock.basis)

theorem approx_energy_tendsto (h : IsExpansion ρ u) (he : HasEnergy ρ E) :
    Tendsto (fun n => ∑ i, Fock.energy (approx u n i).ket) atTop (𝓝 E) := by
  refine h.approx_tendsto Fock.energy (by simp [Fock.energy, Fock.coeff]) ?_
    (h.cut_energy_tendsto he)
  intro c f
  rw [Fock.energy, Fock.energy, smul_eq_mul, ← tsum_mul_left]
  apply tsum_congr
  intro k
  rw [Fock.coeff, Fock.coeff, inner_smul_right, norm_mul, mul_pow,
    Complex.norm_real, Real.norm_eq_abs, sq_abs, mul_left_comm]

theorem approx_hasEnergy (h : IsExpansion ρ u) (n : ℕ) :
    HasEnergy (approx u n).op (∑ i, Fock.energy (approx u n i).ket) :=
  (h.approx_expansion n).hasEnergy_iff.mpr
    ⟨fun i => (Fock.wave_forms (approx_domain u n i)).finiteEnergy, hasSum_fintype _⟩

end IsExpansion









end JointEntropy.Quantum
