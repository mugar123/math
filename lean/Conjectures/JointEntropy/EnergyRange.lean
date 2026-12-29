import Conjectures.JointEntropy.PhysicalTheorems
import Conjectures.JointEntropy.MixedSaturation

/-! Realization of every allowed value of the smaller balanced variance
at the maximum common variance. The uncorrelated and pure endpoints are
included without imposing a violation there. -/
open Real MeasureTheory Set Filter Topology
noncomputable section
namespace JointEntropy.Physical
open Quantum Quantum.Mixed Cov

variable {S c : ℝ}

def attainable (S c : ℝ) : Prop :=
  ∃ ρ : StateOp, IsDensity ρ ∧ HasEnergy ρ (S-1/2) ∧
    mean ρ Fock.X = 0 ∧ mean ρ Fock.P = 0 ∧ entries ρ S S c ∧ ∀ z, 0 < Mixed.wigner ρ z

lemma measured_attainable {w : ℝ × ℝ → ℝ} {u : Ensemble 3} (g : Measured u w S S c)
    (hp : ∀ z, 0 < w z) : attainable S c := by
  have hw := u.wigner_eq_real g.density g.wigner
  exact ⟨_,g.density, (show (S+S-1)/2 = S-1/2 by ring) ▸ g.energy, g.centered.1,
    g.centered.2,g.entries, hw.symm ▸ hp⟩

lemma diagonal_attainable (hs : 1/2 < S) : attainable S 0 := by
  have hb : ∀ᶠ t : ℝ in 𝓝[>] 0, internal t < S ∧ 0 < t ∧ t ≤ T := by
    filter_upwards [internal_limit.eventually_lt_const hs, self_mem_nhdsWithin,
      (eventually_lt_nhds (by norm_num [T] : 0 < T)).filter_mono nhdsWithin_le_nhds]
      with t ht hp hu
    exact ⟨ht,hp,hu.le⟩
  obtain ⟨t, ht, hlo, hu⟩ := hb.exists
  have hl := internal_pos hlo hu
  have hv : 0 < S := hl.trans ht
  let a := √(S/internal t)
  have ha : 0 < a := sqrt_pos_of_pos (by positivity)
  have ha₂ : a^2 = S/internal t := sq_sqrt (by positivity)
  have hr : 0 < S - (internal t)^2/S :=
    sub_pos.mpr ((div_lt_iff₀ hv).mpr (by nlinarith))
  have hd : Split S S 0 S (internal t) a 0 (√(S-(internal t)^2/S)) 0 := by
    refine ⟨ha,sqrt_pos_of_pos hr,?_,?_,?_,?_⟩
    · rw [sx,inv_pow,ha₂,sq_sqrt hr.le]
      field_simp
      ring
    · rw [sy,ha₂]
      field_simp
      ring
    · simp [sc]
    · rw [sx,sy,inv_pow,ha₂,factor_high ht.le]
      field_simp
      ring
  obtain ⟨u,g⟩ := family_measured hlo hu hd
  exact measured_attainable g (family_pos hlo hu _ _ _ _)

lemma pure_attainable (hs : 0 < S) (hc : S^2 - c^2 = 1/4) : attainable S c := by
  let a := √((1/2)/S)
  let b := 2*a*c
  have ha : 0 < a := sqrt_pos_of_pos (by positivity)
  have ha₂ : a^2 = (1/2)/S := sq_sqrt (by positivity)
  let w := lift ha b ground
  have hd : IsDensity w.op := by
    apply Ensemble.isDensity
    rw [lift_trace, ground_trace]
  have he := w.hasEnergy hd (fun _ => lift_domain ha b Wave.vacuum_domain)
  have hw : Mixed.wigner w.op = component a b 0 := by
    refine w.wigner_eq_real hd ?_
    intro x p
    rw [component, seed_zero, lift_wigner, ground_wigner]
    rfl
  have hp : ∀ z, 0 < Mixed.wigner w.op z := by
    intro z
    rw [hw, component, seed_zero]
    exact gauss_pos _
  have h₁ : (1/2)*sx a = S := by rw [sx,inv_pow,ha₂]; field_simp
  have h₂ : (1/2)*sy a b = S := by
    rw [sy, show b^2 = 4*a^2*c^2 by unfold b; ring, ha₂]
    field_simp
    linarith only [hc]
  have h₃ : (1/2)*sc a b = c := by unfold sc b; field_simp
  have hm : Cov.Moments (Mixed.wigner w.op) 0 0 S S c := by
    have h := component_moments ha b 0
    rw [mul_zero,add_zero,h₁,h₂,h₃] at h
    rw [hw]
    exact h
  have hi := hd.wigner_moments he (fun z => (hp z).le)
  have hn := hd.wigner_energy he (fun z => (hp z).le)
  have hg := hd.wigner_covariance he (fun z => (hp z).le)
  have heq := hn.2.symm.trans hm.energy.2
  rw [show (S+S-1)/2 = S-1/2 by ring] at heq
  exact ⟨_,hd,heq ▸ he,hi.pos.2.symm.trans hm.pos.2,hi.mom.2.symm.trans hm.mom.2,
    ⟨hg.1.symm.trans hm.entries.1,hg.2.1.symm.trans hm.entries.2.1,
      hg.2.2.symm.trans hm.entries.2.2⟩,hp⟩

theorem balanced_attainable (hs : 1/2 < S) (hc : 1/4 ≤ S^2-c^2) : attainable S c := by
  rcases hc.eq_or_lt with h|h
  · exact pure_attainable (by linarith) h.symm
  by_cases hz : c = 0
  · rw [hz]
    exact diagonal_attainable hs
  rw [sq S] at h
  obtain ⟨ρ,hd,he,h3,_,hg,_,_⟩ := joint_witness (by linarith : 0 < S) hz h
    (optimum_pos hz h)
  exact ⟨ρ,hd,(show (S+S-1)/2 = S-1/2 by ring) ▸ he,h3.1,h3.2.1,hg,h3.2.2.2⟩

/-- Sharp feasible interval for m under a photon cap. Every value is
already attained at the largest possible common variance and at exact
energy, with zero means and a strictly positive Wigner law. -/
theorem energy_interval (hs : 1/2 < S) (m : ℝ) :
    m ∈ Icc (S-√(S^2-1/4)) S ↔
      (∃ ρ : StateOp, IsDensity ρ ∧ HasEnergy ρ (S-1/2) ∧ mean ρ Fock.X = 0 ∧
        mean ρ Fock.P = 0 ∧ entries ρ S S (S-m) ∧ (∀ z, 0 < Mixed.wigner ρ z) ∧
        small S S (S-m) = m) := by
  have hv : 0 < S := by linarith
  constructor
  · rintro ⟨h₁,h₂⟩
    have hu : S-m ≤ √(S^2-1/4) := by linarith
    have hd := sq_le_sq₀ (sub_nonneg.mpr h₂) (sqrt_nonneg _) |>.mpr hu
    rw [sq_sqrt (by nlinarith : 0 ≤ S^2-1/4)] at hd
    obtain ⟨ρ,hρ,he,hx,hp,hg,hw⟩ := balanced_attainable hs (c := S-m) (by linarith)
    refine ⟨ρ,hρ,he,hx,hp,hg,hw,?_⟩
    rw [small,← sq,sqrt_sq hv.le,abs_of_nonneg (sub_nonneg.mpr h₂)]
    ring
  · rintro ⟨ρ,hρ,he,_,_,⟨h₁,h₂,h₃⟩,_,hm⟩
    have h := hρ.small_range he le_rfl
    rw [h₁,h₂,h₃,hm,show 1/2+(S-1/2) = S by ring] at h
    exact h

end JointEntropy.Physical
