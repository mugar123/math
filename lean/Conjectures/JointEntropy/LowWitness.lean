import Conjectures.JointEntropy.LowLimit
import Conjectures.JointEntropy.HighConstruction

/-! The lower asymptotic at exact energy. This uses the actual Hermite mixture,
its two Born laws and the measured covariance. -/

open Real Filter Topology MeasureTheory
noncomputable section
namespace JointEntropy.Low
open High Quantum

theorem sharp_witness {r : ℝ} (hr : r < 8/(3*√3)) :
    ∀ᶠ E : ℝ in 𝓝[>] 0, ∃ (u : Ensemble 3) (w : ℝ × ℝ → ℝ)
      (g : Cov.Measured u w (1/2+E) (1/2+E) (xE E)),
      Cov.Strict u w (1/2+E) (1/2+E) (xE E) ∧
      HasMoment (fun z => w z * ((z.1^2+z.2^2-1)/2)) E ∧
      EntropyIntegrable u.bornX ∧ EntropyIntegrable u.bornP ∧
      r * (E * √E) < wignerDeficit w ∧
      r * (E * √E) < marginalDeficit w ∧
      r * (E * √E) <
        vacEntropy + u.measuredCorrection g.domain - entropy u.bornX - entropy u.bornP := by
  obtain ⟨n,hn,hq⟩ := choose_level hr
  filter_upwards [self_mem_nhdsWithin, xE_limit.eventually (path_feasible n),
    xE_limit.eventually ((joint_limit hn).eventually_const_lt hq),
    xE_limit.eventually ((marginal_limit n).eventually_const_lt hq),
    xE_limit.eventually ((tendsto_weight n).eventually (eventual_measured hn))] with E hE hf hj hm hc
  have hE' : 0 < E := hE
  have hx := xE_pos hE'
  have hS : S (xE E) = 1/2 + E := by rw [S,xE_energy hE']
  have aux {A : ℝ} (h : max r 0 * (3*√3) < A / (xE E)^3) :
      0 < A ∧ r * (E*√E) < A := by
    have hi := (lt_div_iff₀ (by positivity : 0 < xE E ^ 3)).mp h
    rw [mul_assoc, ← xE_scale hE'] at hi
    exact ⟨lt_of_le_of_lt (by positivity) hi,
      (mul_le_mul_of_nonneg_right (le_max_left _ _) (by positivity)).trans_lt hi⟩
  obtain ⟨u,w,g,hs,hw,hp,hi,hk,hg⟩ :=
    hc (S (xE E)) (S (xE E)) (xE E) (S_pos _) hx.ne' hf.2.2 (aux hj).1 (aux hm).1
  have he := hs.moments.energy
  rw [show (S (xE E)+S (xE E)-1)/2 = E by rw [hS]; ring] at he
  rw [← hS]
  exact ⟨u,w,g,hs,he,hi,hk,(aux hj).2.trans_le hw,(aux hm).2.trans_le hp,
    (aux hm).2.trans_le hg⟩

/-- The constructed class. Strict positivity of both deficits restricts
this set, so its lower bound also applies to larger classes. -/
def constructed (E : ℝ) : Set ℝ :=
  {z | ∃ (u : Ensemble 3) (w : ℝ × ℝ → ℝ) (X Y C : ℝ),
    Nonempty (Cov.Measured u w X Y C) ∧ Cov.Strict u w X Y C ∧
    HasMoment (fun y => w y * ((y.1^2+y.2^2-1)/2)) E ∧
    min (wignerDeficit w) (marginalDeficit w) = z}

theorem constructed_bounded (E : ℝ) : BddAbove (constructed E) := by
  refine ⟨1,?_⟩
  rintro z ⟨u,w,X,Y,C,_,hs,_,rfl⟩
  apply (min_le_left _ _).trans
  have hh := Cov.entropy_floor hs.positive hs.moments.mass hs.jointInt
    hs.quantum.wigner hs.quantum.position
  rw [wignerDeficit,vacEntropy]
  linarith only [hh]

theorem sharp_lower {r : ℝ} (hr : r < 8/(3*√3)) :
    ∀ᶠ E : ℝ in 𝓝[>] 0, r < sSup (constructed E) / (E*√E) := by
  filter_upwards [self_mem_nhdsWithin,sharp_witness hr] with E hE hx
  have he : 0 < E := hE
  obtain ⟨u,w,g,hs,hm,_,_,hw,hp,_⟩ := hx
  have hm' : min (wignerDeficit w) (marginalDeficit w) ∈ constructed E :=
    ⟨u,w,_,_,_,⟨g⟩,hs,hm,rfl⟩
  exact (lt_div_iff₀ (by positivity)).mpr
    ((lt_min hw hp).trans_le (le_csSup (constructed_bounded E) hm'))

/-- A transfer lemma. The upper hypothesis has to be proved for each
physical class from the universal marginal inequality. -/
theorem limit_of_upper {V : ℝ → Set ℝ}
    (incl : ∀ E : ℝ, 0 < E → constructed E ⊆ V E)
    (upper : ∀ E : ℝ, 0 < E → Energy.best E ∈ upperBounds (V E)) :
    Tendsto (fun E => sSup (V E) / (E*√E)) (𝓝[>] 0) (𝓝 (8/(3*√3))) := by
  refine tendsto_order.mpr ⟨?_,?_⟩
  · intro r hr
    filter_upwards [self_mem_nhdsWithin,sharp_witness hr] with E hE hx
    have he : 0 < E := hE
    obtain ⟨u,w,g,hs,hm,_,_,hw,hp,_⟩ := hx
    have hm' : min (wignerDeficit w) (marginalDeficit w) ∈ V E :=
      incl E he ⟨u,w,_,_,_,⟨g⟩,hs,hm,rfl⟩
    exact (lt_div_iff₀ (by positivity)).mpr
      ((lt_min hw hp).trans_le (le_csSup ⟨_,upper E he⟩ hm'))
  · intro r hr
    filter_upwards [self_mem_nhdsWithin,sharp_witness (r := 0) (by positivity),
      Energy.envelope_limit.eventually_lt_const hr] with E hE hx hu
    have he : 0 < E := hE
    obtain ⟨u,w,g,hs,hm,_⟩ := hx
    have hne : (V E).Nonempty := ⟨_,incl E he ⟨u,w,_,_,_,⟨g⟩,hs,hm,rfl⟩⟩
    exact (div_le_div_of_nonneg_right (csSup_le hne (upper E he)) (by positivity)).trans_lt hu

end JointEntropy.Low
