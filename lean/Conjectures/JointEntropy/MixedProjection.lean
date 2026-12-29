import Conjectures.JointEntropy.MixedTraceMeasure
import Conjectures.JointEntropy.MixedEntropy

/-!
# Projection onto levels zero through n followed by vacuum mixing

The compression is applied to the operator. At the level of a rank-one
expansion every column is projected and the column index is unrestricted.
The retained probability tends to one. In the initial segment where it
vanishes, the total sequence takes the value of the vacuum state.
-/

open MeasureTheory InnerProductSpace Filter Topology Real
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.Quantum
open High (level level_zero)
open Mixed

variable {ρ : Operator} {u : ℕ → H}

namespace Mixed

/-- Two-sided compression by the inclusive photon projection. -/
def compression (ρ : Operator) (n : ℕ) : Operator :=
  (Fock.proj n).comp (ρ.comp (Fock.proj n))

theorem compression_apply (ρ : Operator) (n : ℕ) (x : H) :
    compression ρ n x = Fock.proj n (ρ (Fock.proj n x)) := rfl

/-- Retained probability, calculated from the original occupations. -/
def photonMass (ρ : Operator) (n : ℕ) : ℝ :=
  ∑ k ∈ Finset.range (n+1), occupation ρ k

/-- Prescribed vacuum weight. -/
def vacuumWeight (n : ℕ) : ℝ := ((n : ℝ) + 1)⁻¹

/-- Coefficient of the unnormalized compression. -/
def photonScale (ρ : Operator) (n : ℕ) : ℝ :=
  (1 - vacuumWeight n) / photonMass ρ n

/-- Actual vacuum weight, equal to one if there is no retained mass. -/
def photonVacuum (ρ : Operator) (n : ℕ) : ℝ :=
  1 - photonScale ρ n * photonMass ρ n

/-- Normalized approximation from the photon cutoff alone. -/
def projected (ρ : Operator) (n : ℕ) : Operator :=
  photonScale ρ n • compression ρ n + photonVacuum ρ n • rankOne ℂ vacuum.ket vacuum.ket

theorem vacuumWeight_bounds (n : ℕ) : 0 < vacuumWeight n ∧ vacuumWeight n ≤ 1 :=
  ⟨by unfold vacuumWeight; positivity, inv_le_one_of_one_le₀ (by simp)⟩

theorem vacuumWeight_tendsto : Tendsto vacuumWeight atTop (𝓝 0) := by
  simpa only [Function.comp_def, Nat.cast_add, Nat.cast_one] using!
    (tendsto_inv_atTop_nhds_zero_nat.comp (tendsto_add_atTop_nat 1))

theorem photonVacuum_eq {n : ℕ} (hm : photonMass ρ n ≠ 0) :
    photonVacuum ρ n = vacuumWeight n := by
  rw [photonVacuum, photonScale, div_mul_cancel₀ _ hm, sub_sub_cancel]

theorem photonVacuum_pos (ρ : Operator) (n : ℕ) : 0 < photonVacuum ρ n := by
  by_cases hm : photonMass ρ n = 0
  · simp [photonVacuum, hm]
  · rw [photonVacuum_eq hm]
    exact (vacuumWeight_bounds n).1

theorem projected_of_zero {n : ℕ} (hm : photonMass ρ n = 0) :
    projected ρ n = rankOne ℂ vacuum.ket vacuum.ket := by
  simp [projected, photonVacuum, photonScale, hm]
  exact zero_smul ℝ (compression ρ n)

/-- Divide the projected operator by the retained trace, then mix in vacuum. -/
theorem projected_formula {n : ℕ} (hm : 0 < photonMass ρ n) :
    projected ρ n = (1 - vacuumWeight n) • ((photonMass ρ n)⁻¹ • compression ρ n) +
      vacuumWeight n • rankOne ℂ vacuum.ket vacuum.ket := by
  rw [projected, photonVacuum_eq hm.ne', photonScale, div_eq_mul_inv, mul_smul]

theorem vacuum_project (n : ℕ) : Fock.proj n vacuum.ket = vacuum.ket := by
  simp [← level_zero, Fock.proj_level]

/-- The state is supported on the span of the first n+1 number levels. -/
theorem projected_support (ρ : Operator) (n : ℕ) :
    compression (projected ρ n) n = projected ρ n := by
  apply ContinuousLinearMap.ext
  intro x
  simp only [compression_apply, projected, _root_.add_apply, _root_.smul_apply, rankOne_apply,
    ← Fock.proj_inner n vacuum.ket, vacuum_project, map_add, Fock.proj_idem]
  have hp (a : ℝ) (v : H) : Fock.proj n (a • v) = a • Fock.proj n v := by
    exact (Fock.proj n).map_smul_of_tower a v
  rw [hp,hp,map_smul,vacuum_project,Fock.proj_idem]

theorem projection_outer_scale (c : ℝ) (f : H) :
    rankOne ℂ ((c : ℂ) • f) ((c : ℂ) • f) = c^2 • rankOne ℂ f f := by
  rw [map_smulₛₗ, Complex.conj_ofReal, map_smul, _root_.smul_apply,
    smul_smul, ← Complex.ofReal_mul, Complex.coe_smul, sq]
  rfl

/-- A vacuum column followed by all projected columns of the original expansion. -/
def photonColumns (ρ : Operator) (u : ℕ → H) (n : ℕ) : ℕ → H
  | 0 => (↑(√(photonVacuum ρ n)) : ℂ) • vacuum.ket
  | i+1 => (↑(√(photonScale ρ n)) : ℂ) • Fock.proj n (u i)

end Mixed

namespace IsDensity

theorem compression_positive (h : IsDensity ρ) (n : ℕ) :
    (compression ρ n).IsPositive := by
  rw [ContinuousLinearMap.isPositive_iff_complex]
  intro x
  rw [compression_apply, Fock.proj_inner]
  exact (ContinuousLinearMap.isPositive_iff_complex ρ).mp h.1 _

theorem photonMass_nonneg (h : IsDensity ρ) (n : ℕ) : 0 ≤ photonMass ρ n :=
  Finset.sum_nonneg fun _ _ => occupation_nonneg h _

theorem photonMass_tendsto (h : IsDensity ρ) : Tendsto (photonMass ρ) atTop (𝓝 1) :=
  (occupation_mass h).tendsto_sum_nat.comp (tendsto_add_atTop_nat 1)

theorem photonMass_eventually (h : IsDensity ρ) : ∀ᶠ n in atTop, 0 < photonMass ρ n :=
  h.photonMass_tendsto.eventually (lt_mem_nhds zero_lt_one)

theorem photonScale_nonneg (h : IsDensity ρ) (n : ℕ) : 0 ≤ photonScale ρ n :=
  div_nonneg (sub_nonneg.mpr (vacuumWeight_bounds n).2) (h.photonMass_nonneg n)

theorem photonScale_tendsto (h : IsDensity ρ) : Tendsto (photonScale ρ) atTop (𝓝 1) := by
  simpa only [sub_zero, div_one] using!
    ((tendsto_const_nhds (x := (1:ℝ))).sub vacuumWeight_tendsto).div
      h.photonMass_tendsto one_ne_zero

theorem photonVacuum_tendsto (h : IsDensity ρ) : Tendsto (photonVacuum ρ) atTop (𝓝 0) :=
  vacuumWeight_tendsto.congr' (h.photonMass_eventually.mono fun _ hm => (photonVacuum_eq hm.ne').symm)

end IsDensity

namespace IsExpansion

theorem projected_mass (h : IsExpansion ρ u) (n : ℕ) :
    HasSum (fun i => ‖Fock.proj n (u i)‖^2) (photonMass ρ n) := by
  simp_rw [Fock.norm_sq_proj]
  exact hasSum_sum (fun k _ => h.diagonal_re (level k).ket)

theorem compression_sum (h : IsExpansion ρ u) (n : ℕ) :
    HasSum (fun i => rankOne ℂ (Fock.proj n (u i)) (Fock.proj n (u i))) (compression ρ n) := by
  let c := ContinuousLinearMap.compL ℂ H H H
  refine (h.op.mapL ((c (Fock.proj n)).comp (c.flip (Fock.proj n)))).congr_fun ?_
  intro i
  apply ContinuousLinearMap.ext
  intro x
  change _ = Fock.proj n (rankOne ℂ (u i) (u i) (Fock.proj n x))
  rw [rankOne_apply, rankOne_apply, Fock.proj_inner, map_smul]

/-- Transfer a quadratic sum on the projected vectors to the normalized
columns with vacuum. -/
theorem photon_sum {V : Type} [NormedAddCommGroup V] [NormedSpace ℝ V]
    (h : IsExpansion ρ u) (n : ℕ) (F : H → V)
    (hs : ∀ (c : ℝ) (f : H), F ((c : ℂ) • f) = c^2 • F f)
    {a : V} (ha : HasSum (fun i => F (Fock.proj n (u i))) a) :
    HasSum (fun i => F (photonColumns ρ u n i))
      (photonScale ρ n • a + photonVacuum ρ n • F vacuum.ket) := by
  rw [← hasSum_nat_add_iff' 1, Finset.sum_range_one, photonColumns, hs,
    sq_sqrt (photonVacuum_pos _ _).le, add_sub_cancel_right]
  refine (ha.const_smul _).congr_fun fun i => ?_
  rw [photonColumns, hs, sq_sqrt (h.isDensity.photonScale_nonneg n)]

theorem projected_expansion (h : IsExpansion ρ u) (n : ℕ) :
    IsExpansion (projected ρ n) (photonColumns ρ u n) := by
  refine ⟨?_, h.photon_sum n (fun f => rankOne ℂ f f) projection_outer_scale (h.compression_sum n)⟩
  have hs (c : ℝ) (f : H) : ‖(c : ℂ) • f‖^2 = c^2 • ‖f‖^2 := by
    rw [norm_smul, mul_pow, Complex.norm_real, Real.norm_eq_abs, sq_abs, smul_eq_mul]
  have hv : ‖vacuum.ket‖^2 = 1 := by
    rw [← inner_self_eq_norm_sq (𝕜 := ℂ), vacuum_norm, RCLike.one_re]
  simpa only [hv, smul_eq_mul, mul_one, photonVacuum, add_sub_cancel] using
    h.photon_sum n (fun f => ‖f‖^2) hs (h.projected_mass n)

end IsExpansion

theorem IsDensity.projected_density (h : IsDensity ρ) (n : ℕ) : IsDensity (projected ρ n) :=
  (h.columns_expansion.projected_expansion n).isDensity


namespace IsDensity

/-- The probability used to normalize the compression is its actual trace
in every Hilbert basis. -/
theorem compression_trace {ι : Type} (h : IsDensity ρ) (n : ℕ) (b : HilbertBasis ι ℂ H) :
    HasSum (fun j => ⟪b j, compression ρ n (b j)⟫_ℂ) (photonMass ρ n : ℂ) := by
  have ha := h.columns_expansion
  have hb (j) : HasSum (fun i => (↑(‖⟪b j, Fock.proj n (columns ρ i)⟫_ℂ‖^2) : ℂ))
      ⟪b j, compression ρ n (b j)⟫_ℂ := by
    rw [compression_apply, ← Fock.proj_inner]
    exact (ha.diagonal (Fock.proj n (b j))).congr_fun fun i => by rw [Fock.proj_inner]
  refine (Complex.hasSum_ofReal.mpr (trace_parseval (ha.projected_mass n) b)).congr_fun ?_
  intro j
  rw [Complex.ofReal_tsum]
  exact (hb j).tsum_eq.symm

theorem normalized_compression (h : IsDensity ρ) {n : ℕ} (hm : 0 < photonMass ρ n) :
    IsDensity ((photonMass ρ n)⁻¹ • compression ρ n) := by
  let c : ℝ := √((photonMass ρ n)⁻¹)
  have hc : c^2 = (photonMass ρ n)⁻¹ := sq_sqrt (inv_nonneg.mpr hm.le)
  let v (i) := (c : ℂ) • Fock.proj n (columns ρ i)
  have ha := h.columns_expansion
  suffices IsExpansion ((photonMass ρ n)⁻¹ • compression ρ n) v from this.isDensity
  constructor
  · have hs := (ha.projected_mass n).mul_left ((photonMass ρ n)⁻¹)
    rw [inv_mul_cancel₀ hm.ne'] at hs
    refine hs.congr_fun fun i => ?_
    dsimp only [v]
    rw [norm_smul, mul_pow, Complex.norm_real, Real.norm_eq_abs, sq_abs, hc]
  · refine ((ha.compression_sum n).const_smul ((photonMass ρ n)⁻¹)).congr_fun fun i => ?_
    dsimp only [v]
    rw [projection_outer_scale, hc]

theorem projected_eventually (h : IsDensity ρ) :
    ∀ᶠ n in atTop, 0 < photonMass ρ n ∧
      IsDensity ((photonMass ρ n)⁻¹ • compression ρ n) ∧
      projected ρ n = (1 - 1 / ((n : ℝ) + 1)) • ((photonMass ρ n)⁻¹ • compression ρ n) +
        (1 / ((n : ℝ) + 1)) • rankOne ℂ vacuum.ket vacuum.ket := by
  filter_upwards [h.photonMass_eventually] with n hn
  exact ⟨hn, h.normalized_compression hn, by rw [one_div]; exact projected_formula hn⟩

end IsDensity









end JointEntropy.Quantum
