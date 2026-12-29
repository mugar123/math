import Conjectures.JointEntropy.MixedBounds
import Conjectures.JointEntropy.MixedRaw

/-! The actual Born entropies of all finite-energy density operators are
finite. The common finite oscillator approximants have no higher energy and
converge in both entropies. -/
open Real MeasureTheory Filter Topology Set
open scoped InnerProductSpace
noncomputable section
namespace JointEntropy.Quantum
open Mixed

variable {ρ : H →L[ℂ] H} {E : ℝ} {u : ℕ → H}

theorem vacuum_occupation_energy : Fock.energy vacuum.ket = 0 := by
  rw [← High.level_zero, Fock.energy]
  refine Eq.trans (tsum_congr (g := fun _ : ℕ => (0 : ℝ)) ?_) (by simp)
  intro k
  by_cases hk : k = 0
  · simp [hk]
  · simp [Fock.coeff, High.level_orthogonal hk]

theorem IsExpansion.approx_energy_le (h : IsExpansion ρ u) (he : HasEnergy ρ E) (n : ℕ) :
    ∑ i, Fock.energy (approx u n i).ket ≤ E := by
  have hs (c : ℝ) (f : H) : Fock.energy ((c : ℂ) • f) = c^2 • Fock.energy f := by
    rw [Fock.energy,Fock.energy,smul_eq_mul,← tsum_mul_left]
    apply tsum_congr
    intro k
    rw [Fock.coeff,Fock.coeff,inner_smul_right,norm_mul,mul_pow,
      Complex.norm_real, Real.norm_eq_abs,sq_abs,mul_left_comm]
  rw [h.approx_sum n Fock.energy (by simp [Fock.energy,Fock.coeff]) hs,
    vacuum_occupation_energy,smul_zero,zero_add,smul_eq_mul]
  obtain ⟨hf,hu⟩ := h.hasEnergy_iff.mp he
  have hcut (i : ℕ) := cut_energy_le u n i (hf i)
  have ht := hu.summable.of_nonneg_of_le (fun i => Fock.energy_nonneg (cut n u i)) hcut
  obtain ⟨hp,hq⟩ := attenuation_bounds n
  exact (mul_le_of_le_one_left (tsum_nonneg fun i => Fock.energy_nonneg (cut n u i))
    (by nlinarith : attenuation n ^ 2 ≤ 1)).trans (hasSum_le hcut ht.hasSum hu)

theorem IsExpansion.approx_bounds (h : IsExpansion ρ u) (he : HasEnergy ρ E) (n : ℕ) :
    EnergyBounds (approx u n).bornX E ∧ EnergyBounds (approx u n).bornP E := by
  obtain ⟨hx,hp⟩ := (approx u n).energy_bounds (approx_domain u n)
    (h.approx_density n) (h.approx_hasEnergy n)
  exact ⟨hx.mono (h.approx_energy_le he n),hp.mono (h.approx_energy_le he n)⟩

variable {F : ℕ → ℝ → ℝ} {f : ℝ → ℝ}

theorem EnergyBounds.of_tendsto (h : ∀ n, EnergyBounds (F n) E)
    (hi : Integrable f) (ht : Tendsto (fun n => ∫ x, |F n x - f x|) atTop (𝓝 0)) :
    EnergyBounds f E := by
  obtain ⟨hb,hj,hk⟩ := bounded_second_moment_of_tendsto_L1 (fun n => (h n).density)
    (fun n => (h n).integrable) (fun n => (h n).second) (fun n => (h n).bound) hi ht
  exact ⟨hb,hi,hj,hk⟩

theorem EnergyBounds.entropy (h : EnergyBounds f E) : EntropyIntegrable f :=
  entropyIntegrable_of_bounded_second_moment h.density h.integrable h.second

theorem entropy_of_energy_limit (h : ∀ n, EnergyBounds (F n) E)
    (hi : Integrable f) (ht : Tendsto (fun n => ∫ x, |F n x - f x|) atTop (𝓝 0)) :
    Tendsto (fun n => entropy (F n)) atTop (𝓝 (entropy f)) :=
  (tendsto_entropy_of_tendsto_L1 (fun n => (h n).density)
    (fun n => (h n).integrable) (fun n => (h n).second)
    (fun n => (h n).bound) hi ht).2.2.2

theorem IsDensity.energy_bounds (h : IsDensity ρ) (he : HasEnergy ρ E) :
    EnergyBounds (born ρ positionRep) E ∧ EnergyBounds (born ρ momentumRep) E := by
  have h' := h.columns_expansion
  exact ⟨EnergyBounds.of_tendsto (fun n => (h'.approx_bounds he n).1)
      (h.born_integrable _) h'.approx_position_tendsto,
    EnergyBounds.of_tendsto (fun n => (h'.approx_bounds he n).2)
      (h.born_integrable _) h'.approx_momentum_tendsto⟩

theorem IsDensity.finite_entropies (h : IsDensity ρ) (he : HasEnergy ρ E) :
    EntropyIntegrable (born ρ positionRep) ∧ EntropyIntegrable (born ρ momentumRep) :=
  ⟨(h.energy_bounds he).1.entropy,(h.energy_bounds he).2.entropy⟩

theorem IsExpansion.approx_entropies (h : IsExpansion ρ u) (he : HasEnergy ρ E) :
    Tendsto (fun n => entropy (approx u n).bornX) atTop (𝓝 (entropy (born ρ positionRep))) ∧
    Tendsto (fun n => entropy (approx u n).bornP) atTop (𝓝 (entropy (born ρ momentumRep))) :=
  ⟨entropy_of_energy_limit (fun n => (h.approx_bounds he n).1)
    (h.isDensity.born_integrable _) h.approx_position_tendsto,
   entropy_of_energy_limit (fun n => (h.approx_bounds he n).2)
    (h.isDensity.born_integrable _) h.approx_momentum_tendsto⟩

end JointEntropy.Quantum
