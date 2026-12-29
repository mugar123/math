import Conjectures.JointEntropy.MixedProjectionFinite

/-!
# Number forms along the normalized photon projection

Normalization on the event k ≤ n lowers the mean photon number, since
each retained level is below all discarded levels. Vacuum mixing lowers
it further. We use this uniform bound for both quadrature entropies.
-/

open MeasureTheory InnerProductSpace Filter Topology Real
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.Quantum
open High (level level_zero)
open Mixed

variable {ρ : Operator} {u : ℕ → H} {E : ℝ}

namespace Mixed

/-- Mean photon number before normalization and vacuum mixing. -/
def retainedEnergy (ρ : Operator) (n : ℕ) : ℝ :=
  ∑ k ∈ Finset.range (n+1), (k : ℝ) * occupation ρ k

/-- Mean after normalization and vacuum mixing. -/
def projectedEnergy (ρ : Operator) (n : ℕ) := photonScale ρ n * retainedEnergy ρ n

theorem photonColumns_support (ρ : Operator) (u : ℕ → H) (n i : ℕ) :
    Fock.proj n (photonColumns ρ u n i) = photonColumns ρ u n i := by
  cases i with
  | zero => rw [photonColumns, map_smul, vacuum_project]
  | succ i => rw [photonColumns, map_smul, Fock.proj_idem]

theorem photonColumns_finite (ρ : Operator) (u : ℕ → H) (n i : ℕ) :
    Fock.FiniteEnergy (photonColumns ρ u n i) := by
  have hh := Fock.proj_finite n (photonColumns ρ u n i)
  rwa [photonColumns_support] at hh

theorem retainedEnergy_tendsto (he : HasEnergy ρ E) :
    Tendsto (retainedEnergy ρ) atTop (𝓝 E) :=
  he.tendsto_sum_nat.comp (tendsto_add_atTop_nat 1)

end Mixed

namespace IsExpansion

theorem retained_energy (h : IsExpansion ρ u) (n : ℕ) :
    HasSum (fun i => Fock.energy (Fock.proj n (u i))) (retainedEnergy ρ n) := by
  simp_rw [Fock.energy_proj]
  exact hasSum_sum (fun k _ => (h.diagonal_re (level k).ket).mul_left (k : ℝ))

theorem photon_energy (h : IsExpansion ρ u) (n : ℕ) :
    HasSum (fun i => Fock.energy (photonColumns ρ u n i)) (projectedEnergy ρ n) := by
  have hs (c : ℝ) (f : H) : Fock.energy ((c : ℂ) • f) = c^2 • Fock.energy f := by
    rw [Fock.energy, Fock.energy, smul_eq_mul, ← tsum_mul_left]
    apply tsum_congr
    intro k
    rw [Fock.coeff, Fock.coeff, inner_smul_right, norm_mul, mul_pow,
      Complex.norm_real, Real.norm_eq_abs, sq_abs, mul_left_comm]
  simpa only [vacuum_occupation_energy, mul_zero, add_zero, smul_eq_mul, projectedEnergy] using
    h.photon_sum n Fock.energy hs (h.retained_energy n)

end IsExpansion

namespace IsDensity

theorem projected_hasEnergy (h : IsDensity ρ) (n : ℕ) :
    HasEnergy (projected ρ n) (projectedEnergy ρ n) :=
  (h.columns_expansion.projected_expansion n).hasEnergy_iff.mpr
    ⟨photonColumns_finite _ _ n, h.columns_expansion.photon_energy n⟩

theorem photonEnsemble_energy (h : IsDensity ρ) (n : ℕ) :
    ∑ i, Fock.energy (photonEnsemble ρ n i).ket = projectedEnergy ρ n := by
  have hs := (photonEnsemble ρ n).hasEnergy (h.photonEnsemble_density n) (photonEnsemble_domain ρ n)
  rw [h.photonEnsemble_op] at hs
  exact hs.unique (h.projected_hasEnergy n)

theorem projectedEnergy_tendsto (h : IsDensity ρ) (he : HasEnergy ρ E) :
    Tendsto (projectedEnergy ρ) atTop (𝓝 E) := by
  simpa only [one_mul] using! (h.photonScale_tendsto.mul (retainedEnergy_tendsto he))

theorem photonMass_le_one (h : IsDensity ρ) (n : ℕ) : photonMass ρ n ≤ 1 :=
  sum_le_hasSum _ (fun k _ => occupation_nonneg h k) (occupation_mass h)

theorem retainedEnergy_nonneg (h : IsDensity ρ) (n : ℕ) : 0 ≤ retainedEnergy ρ n :=
  Finset.sum_nonneg fun k _ => mul_nonneg (Nat.cast_nonneg k) (occupation_nonneg h k)

theorem retainedEnergy_le_mass (h : IsDensity ρ) (he : HasEnergy ρ E) (n : ℕ) :
    retainedEnergy ρ n ≤ E * photonMass ρ n := by
  have h₁ : retainedEnergy ρ n ≤ n * photonMass ρ n := by
    rw [photonMass, Finset.mul_sum]
    refine Finset.sum_le_sum fun k hk => mul_le_mul_of_nonneg_right ?_ (occupation_nonneg h _)
    exact_mod_cast Nat.le_of_lt_succ (Finset.mem_range.mp hk)
  have h₂ : retainedEnergy ρ n - n * photonMass ρ n ≤ E - (n : ℝ) := by
    have ht := he.sub ((occupation_mass h).mul_left (n : ℝ))
    rw [mul_one] at ht
    rw [retainedEnergy, photonMass, Finset.mul_sum, ← Finset.sum_sub_distrib]
    apply sum_le_hasSum _ _ ht
    intro k hk
    have hnk : n ≤ k := by simp only [Finset.mem_range] at hk; omega
    exact sub_nonneg.mpr (mul_le_mul_of_nonneg_right (by exact_mod_cast hnk)
      (occupation_nonneg h k))
  have h₃ := mul_le_mul_of_nonneg_right h₁ (sub_nonneg.mpr (h.photonMass_le_one n))
  have h₄ := mul_le_mul_of_nonneg_right h₂ (h.photonMass_nonneg n)
  linarith only [h₃, h₄]

/-- Every mixed approximation obeys the original energy cap. -/
theorem projectedEnergy_le (h : IsDensity ρ) (he : HasEnergy ρ E) (n : ℕ) :
    projectedEnergy ρ n ≤ E := by
  have hE : 0 ≤ E := by
    rw [← he.tsum_eq]
    exact tsum_nonneg fun k => mul_nonneg (Nat.cast_nonneg k) (occupation_nonneg h k)
  rcases (h.photonMass_nonneg n).eq_or_lt with hm | hm
  · simpa only [projectedEnergy, photonScale, ← hm, div_zero, zero_mul] using hE
  · rw [projectedEnergy, photonScale, div_mul_eq_mul_div, div_le_iff₀ hm]
    exact (mul_le_of_le_one_left (h.retainedEnergy_nonneg n)
      (sub_le_self _ (vacuumWeight_bounds n).1.le)).trans (h.retainedEnergy_le_mass he n)

end IsDensity







end JointEntropy.Quantum
