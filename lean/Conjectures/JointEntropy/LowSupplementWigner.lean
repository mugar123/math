import Conjectures.JointEntropy.LowSupplementPhysical

/-!
Comparison in the conclusions. A single level-three seed at exact energy
gives a linear Wigner deficit. This separates the Wigner-only optimization
from the joint scale without claiming an optimal Wigner-only asymptotic.
-/

open Filter Topology Real
noncomputable section
namespace JointEntropy.Physical
open Quantum High

def wignerOnlyValues (E : ℝ) : Set ℝ :=
  {r | ∃ (ρ : StateOp) (e : ℝ), IsDensity ρ ∧ Mixed.HasEnergy ρ e ∧ e ≤ E ∧
    positive ρ ∧ wignerDeficit (Mixed.wigner ρ) = r}

def wignerOnly (E : ℝ) := sSup (wignerOnlyValues E)

theorem wignerOnly_bounded (E : ℝ) : BddAbove (wignerOnlyValues E) := by
  refine ⟨1,?_⟩
  rintro r ⟨ρ,e,hd,he,_,hp,rfl⟩
  unfold wignerDeficit vacEntropy
  linarith only [(hd.wigner_entropy he hp).2.1]

def levelThree (E : ℝ) := (highState 3 (E/3)).op

private theorem t3_limit : Tendsto (fun E : ℝ => E/3) (𝓝[>] 0) (𝓝[>] 0) := by
  have ht : Tendsto (fun E : ℝ => E) (𝓝[>] 0) (𝓝 0) := nhdsWithin_le_nhds
  refine tendsto_nhdsWithin_iff.mpr ⟨by simpa using ht.div_const 3, ?_⟩
  filter_upwards [self_mem_nhdsWithin] with E hE
  exact div_pos (show 0 < E from hE) (by norm_num : (0:ℝ) < 3)

theorem levelThree_eligible :
    ∀ᶠ E : ℝ in 𝓝[>] 0, IsDensity (levelThree E) ∧ Mixed.HasEnergy (levelThree E) E ∧
      (∀ z, 0 < Mixed.wigner (levelThree E) z) ∧
      Mixed.wigner (levelThree E) = highW 3 (E/3) := by
  filter_upwards [t3_limit.eventually (Ioc_mem_nhdsGT (show (0:ℝ) < 1/8 by norm_num)),
    t3_limit.eventually (high_positive (n := 3) (by decide))] with E ht hp
  have hd := high_density (n := 3) (by decide) ht.1 ht.2
  have he := (highState 3 (E/3)).hasEnergy hd (high_domain 3 (E/3))
  have hw := (highState 3 (E/3)).wigner_eq_real hd (high_wigner 3 ht.1 ht.2)
  have hz : ∀ z, 0 < Mixed.wigner (highState 3 (E/3)).op z := hw.symm ▸ hp
  have h := hd.wigner_energy he (fun z => (hz z).le)
  rw [hw] at h
  have heq := h.2.symm.trans (high_energy (n := 3) le_rfl (E/3)).2
  rw [heq, Nat.cast_ofNat, show 3*(E/3) = E by ring] at he
  exact ⟨hd,he,hz,hw⟩

/-- An eligible Wigner-only value is asymptotic to E/3. -/
theorem levelThree_rate :
    Tendsto (fun E => wignerDeficit (Mixed.wigner (levelThree E)) / E)
      (𝓝[>] 0) (𝓝 (1/3)) := by
  have h := ((tendsto_high_deficit (n := 3) le_rfl).comp t3_limit).div_const 3
  norm_num only [Nat.cast_ofNat, show (7/8*2^3-2*3:ℝ) = 1 by norm_num] at h
  apply h.congr'
  filter_upwards [levelThree_eligible] with E he
  rw [he.2.2.2,Function.comp_apply,div_div,div_mul_cancel₀ _ (by norm_num : (3:ℝ) ≠ 0)]

theorem wignerOnly_scale :
    Tendsto (fun E => wignerOnly E / E^(3/2:ℝ)) (𝓝[>] 0) atTop := by
  have ht : Tendsto (fun E : ℝ => E) (𝓝[>] 0) (𝓝 0) := nhdsWithin_le_nhds
  have hs : Tendsto (fun E : ℝ => √E) (𝓝[>] 0) (𝓝[>] 0) := by
    refine tendsto_nhdsWithin_iff.mpr ⟨by simpa using ht.sqrt, ?_⟩
    filter_upwards [self_mem_nhdsWithin] with E hE
    exact sqrt_pos_of_pos hE
  refine tendsto_atTop_mono' _ ?_
    (levelThree_rate.pos_mul_atTop (by norm_num) (tendsto_inv_nhdsGT_zero.comp hs))
  filter_upwards [self_mem_nhdsWithin,levelThree_eligible] with E hE he
  have hp : 0 < E := hE
  have hh : wignerDeficit (Mixed.wigner (levelThree E)) ∈ wignerOnlyValues E :=
    ⟨levelThree E,E,he.1,he.2.1,le_rfl,fun z => (he.2.2.1 z).le,rfl⟩
  rw [Low.power_scale hp,Function.comp_apply,← div_eq_mul_inv,div_div]
  exact div_le_div_of_nonneg_right (le_csSup (wignerOnly_bounded E) hh) (by positivity)

/-- The Wigner-only optimum divided by the joint optimum tends to infinity. -/
theorem scale_separation : Tendsto (fun E => wignerOnly E / B E) (𝓝[>] 0) atTop := by
  have hh := (both_limits Path.smooth_revised).1
  have hi := hh.inv₀ (by positivity)
  refine (wignerOnly_scale.atTop_mul_pos (by positivity) hi).congr' ?_
  filter_upwards [self_mem_nhdsWithin] with E hE
  have hp : 0 < E := hE
  rw [Low.power_scale hp,← div_eq_mul_inv,div_div_div_cancel_right₀ (by positivity)]

end JointEntropy.Physical
