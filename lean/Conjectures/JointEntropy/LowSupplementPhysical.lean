import Conjectures.JointEntropy.LowSupplementPath
import Conjectures.JointEntropy.PhysicalBounds
import Conjectures.JointEntropy.PhysicalUpper
import Conjectures.JointEntropy.PathRevised

/-!
The fixed-level lower construction before passing to the supremum over n.
The operator has the stated spectral energy and the Wigner density of the
actual level-n family. The liminf proof uses the marginal ceiling solely to
ensure boundedness of the normalized supremum.
-/

open Filter Topology Real
noncomputable section
namespace JointEntropy.Low
open High Quantum Physical

/-- At each fixed photon level, both explicit floors hold on the same operator. -/
theorem fixed_witness {n : ℕ} (hn : 3 ≤ n) :
    ∀ᶠ E : ℝ in 𝓝[>] 0,
      ∃ (ρ : StateOp) (a b x y : ℝ),
        IsDensity ρ ∧ Mixed.HasEnergy ρ E ∧ three ρ ∧ simultaneous ρ ∧
        entries ρ (1/2+E) (1/2+E) (xE E) ∧
        Mixed.wigner ρ = family n a b (tE n E) x y ∧
        EntropyIntegrable (Mixed.wigner ρ) ∧
        jointFloor n E ≤ wignerDeficit (Mixed.wigner ρ) ∧
        marginalFloor n E ≤ measuredDeficit ρ := by
  filter_upwards [self_mem_nhdsWithin, xE_limit.eventually (path_feasible n),
    (tE_limit n).eventually (Ioc_mem_nhdsGT (show 0 < T by norm_num [T])),
    (tE_limit n).eventually (high_positive (n := n) (by omega)),
    (tE_limit n).eventually (entropy_high hn), marginalFloor_eq hn,
    (joint_per_weight hn).eventually_const_lt (deficit_rate_pos hn),
    (marginal_per_weight hn).eventually_const_lt (deficit_rate_pos hn)]
    with E hE hf ht hp hi hmf hj hm
  have hE' : 0 < E := hE
  have ht' : 0 < tE n E := ht.1
  obtain ⟨a,b,x,y,s⟩ := Cov.decompose (S_pos (xE E)) hf.1.ne'
    (internal_pos n ht' ht.2) hf.2.2
  obtain ⟨u,g⟩ := family_measured hn ht' ht.2 s
  obtain ⟨iw,_,_,bw,bm⟩ := family_bounds hn ht' ht.2 hp hi s
  have hpos := family_pos ht' ht.2 hp a b x y
  have hw := u.wigner_eq_real g.density g.wigner
  have hmom := family_moments hn ht' ht.2 s
  have hd := g.mixed_deficit hmom
  have hw' : jointFloor n E ≤ wignerDeficit (Mixed.wigner u.op) := hw.symm ▸ bw
  have hm' : marginalFloor n E ≤ measuredDeficit u.op := by rw [hmf,hd]; exact bm
  have he := g.energy
  rw [S_eq hE', show (1/2+E+(1/2+E)-1)/2 = E by ring] at he
  have hk : three u.op := ⟨g.centered.1,g.centered.2,g.rank,hw.symm ▸ hpos⟩
  have hv : simultaneous u.op := ⟨hk.positive,
    ((div_pos_iff_of_pos_right ht').mp hj).trans_le hw',
    ((div_pos_iff_of_pos_right ht').mp hm).trans_le hm'⟩
  refine ⟨u.op,a,b,x,y,g.density,he,hk,hv,?_,hw,hw.symm ▸ iw,hw',hm'⟩
  rw [← S_eq hE']
  exact g.entries

theorem fixed_lower {n : ℕ} (hn : 3 ≤ n) :
    ∀ᶠ E : ℝ in 𝓝[>] 0,
      min (jointFloor n E / E^(3/2:ℝ)) (marginalFloor n E / E^(3/2:ℝ)) ≤
        B₃ E / E^(3/2:ℝ) := by
  filter_upwards [self_mem_nhdsWithin, fixed_witness hn] with E hE hv
  obtain ⟨ρ,_,_,_,_,hd,he,h3,_,_,_,_,hw,hm⟩ := hv
  have hE' : 0 < E := hE
  have hs : smaller ρ ∈ exactThree E := ⟨ρ,hd,he,h3,rfl⟩
  have hh : min (jointFloor n E) (marginalFloor n E) ≤ smaller ρ := min_le_min hw hm
  rw [min_div_div_right (by positivity : 0 ≤ E^(3/2:ℝ))]
  exact div_le_div_of_nonneg_right (hh.trans (le_csSup (exact_bounded E) hs)) (by positivity)

private theorem normalized_bounded :
    IsBoundedUnder (· ≤ ·) (𝓝[>] 0) (fun E : ℝ => B₃ E / E^(3/2:ℝ)) := by
  apply Energy.envelope_limit.isBoundedUnder_le.mono_le
  filter_upwards [self_mem_nhdsWithin] with E hE
  have he : 0 < E := hE
  obtain ⟨r, hr, _⟩ := exact_positive he
  have hB : B₃ E ≤ Energy.best E :=
    csSup_le ⟨r,hr⟩ (fun _ hz => capped_ceiling Path.smooth_revised he (exact_subset E hz))
  rw [power_scale he]
  exact div_le_div_of_nonneg_right hB (by positivity)

/-- The displayed fixed-n liminf uses the physical supremum at exact energy. -/
theorem fixed_liminf {n : ℕ} (hn : 3 ≤ n) :
    8/(3*√3) * (1 - 2*n/(7/8 * 2^n)) ≤
      liminf (fun E : ℝ => B₃ E / E^(3/2:ℝ)) (𝓝[>] 0) := by
  have h := (joint_per_energy hn).min (marginal_per_energy hn)
  rw [min_self] at h
  exact h.liminf_eq.ge.trans (liminf_le_liminf (fixed_lower hn) h.isBoundedUnder_ge
    normalized_bounded.isCoboundedUnder_ge)

theorem supremum_liminf :
    8/(3*√3) ≤ liminf (fun E : ℝ => B₃ E / E^(3/2:ℝ)) (𝓝[>] 0) := by
  apply le_of_tendsto scaledRate_limit
  filter_upwards [eventually_ge_atTop 3] with n hn
  exact fixed_liminf hn

end JointEntropy.Low
