import Conjectures.JointEntropy.EnergyAlgebra

/-! Exact small-energy asymptotic for the marginal envelope of Section 4.
The exact expression from the cubic lets us avoid uniform Taylor expansions. -/
open Real Filter Topology
noncomputable section
namespace JointEntropy.Energy

def root (E : ℝ) : ℝ :=
  if h : 0 < E then (exists_unique_root (S := 1/2+E) (by linarith)).exists.choose else 1/2

def best (E : ℝ) := value (1/2+E) (root E)

theorem root_spec {E : ℝ} (h : 0 < E) :
    root E ∈ Set.Ioo (0:ℝ) (1/2) ∧ cubic (1/2+E) (root E) = 0 := by
  rw [root, dite_eq_left h]
  exact (exists_unique_root (S := 1/2+E) (by linarith)).exists.choose_spec

theorem root_eq {E : ℝ} (h : 0 < E) :
    (1-2*root E)^2*(4*root E + 1) = 2*E*(12*(root E)^2-1) := by
  have hh := (root_spec h).2
  unfold cubic at hh
  linear_combination 2*hh

theorem root_limit : Tendsto root (𝓝[>] 0) (𝓝 (1/2)) := by
  have h0 : Tendsto (fun t : ℝ => t) (𝓝[>] 0) (𝓝 0) := nhdsWithin_le_nhds
  have hl := (tendsto_const_nhds (x:=(1/2:ℝ))).sub h0.sqrt
  rw [sqrt_zero,sub_zero] at hl
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' hl tendsto_const_nhds ?_ ?_
  · filter_upwards [self_mem_nhdsWithin] with E hE
    change 0 < E at hE
    obtain ⟨⟨hr,hu⟩,_⟩ := root_spec hE
    have hc : 0 ≤ (1-2*root E)^2 * root E := mul_nonneg (sq_nonneg _) hr.le
    have hb : (root E)^2 ≤ 1/4 := by nlinarith
    have hh : (1/2-root E)^2 ≤ E := by
      nlinarith only [root_eq hE, hc,mul_le_mul_of_nonneg_left hb hE.le]
    change 1/2 - √E ≤ root E
    linarith [le_sqrt (by linarith : 0 ≤ 1/2-root E) hE.le |>.mpr hh]
  · filter_upwards [self_mem_nhdsWithin] with E hE
    exact (root_spec (show 0 < E from hE)).1.2.le

def scale (r : ℝ) := √(2*(12*r^2-1)/(4*r+1))

theorem root_scaled {E : ℝ} (h : 0 < E) : 1-2*root E = √E * scale (root E) := by
  obtain ⟨⟨hr,hu⟩,_⟩ := root_spec h
  rw [scale, ← sqrt_mul h.le, ← mul_div_assoc, ← mul_assoc, mul_comm E (2:ℝ), ← root_eq h,
    mul_div_cancel_right₀ _ (by positivity), sqrt_sq (by linarith)]

def coeff (r : ℝ) : ℝ := (scale r)^3*(1+2*r)^3*(12*r^2+1)/((4*r^2+1)^3*(12*r^2-1))

theorem normalized_exponential {E : ℝ} (h : 0 < E) :
    exp (2*best E) - 1 = E*√E*coeff (root E) := by
  obtain ⟨⟨hr,hu⟩,hz⟩ := root_spec h
  rw [best, root_exponential (by linarith) hr hu hz,root_scaled h,coeff,
    mul_pow, pow_succ (√E) 2,sq_sqrt h.le]
  ring

theorem coeff_at_vacuum : coeff (1/2) = 16/(3*√3) := by
  have hs : scale (1/2) = 2/√3 := by
    unfold scale
    rw [sqrt_div (by norm_num)]
    norm_num
    exact (sqrt_eq_iff_eq_sq (by norm_num) (by norm_num)).mpr (by norm_num)
  have h : 0 < √(3:ℝ) := by positivity
  rw [coeff, hs]
  field_simp
  nlinarith [sq_sqrt (by norm_num : (0:ℝ) ≤ 3)]

theorem envelope_limit :
    Tendsto (fun E : ℝ => best E / (E * √E)) (𝓝[>] 0) (𝓝 (8/(3*√3))) := by
  have hc : ContinuousAt coeff (1/2) := by
    unfold coeff scale
    fun_prop (disch := norm_num)
  have hc' := hc.tendsto.comp root_limit
  rw [coeff_at_vacuum] at hc'
  have h0 : Tendsto (fun t : ℝ => t) (𝓝[>] 0) (𝓝 0) := nhdsWithin_le_nhds
  have hp := ((h0.mul h0.sqrt).mul hc').add_const 1
  simp only [zero_mul,zero_add] at hp
  have hl := (hc'.div hp (by norm_num)).div_const (2:ℝ)
  have hu := hc'.div_const (2:ℝ)
  have hex : (16/(3*√3))/2 = (8:ℝ)/(3*√3) := by ring
  rw [div_one,hex] at hl
  rw [hex] at hu
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' hl hu ?_ ?_
  · filter_upwards [self_mem_nhdsWithin] with E hE
    change 0 < E at hE
    have hh := normalized_exponential hE
    have hs := log_lower (exp_pos (2*best E))
    rw [log_exp] at hs
    have ha : E*√E*coeff (root E)+1 = exp (2*best E) := by linarith
    have hk : 1 - (exp (2*best E))⁻¹ = (exp (2*best E)-1)/exp (2*best E) := by
      field_simp
    rw [hk,hh] at hs
    change coeff (root E)/(E*√E*coeff (root E)+1)/2 ≤ best E / (E*√E)
    rw [ha,le_div_iff₀ (by positivity)]
    rw [div_eq_mul_inv] at hs
    rw [div_eq_mul_inv (coeff (root E))]
    linarith only [hs]
  · filter_upwards [self_mem_nhdsWithin] with E hE
    change 0 < E at hE
    have h := log_le_sub_one_of_pos (exp_pos (2*best E))
    rw [log_exp,normalized_exponential hE] at h
    change best E / (E*√E) ≤ coeff (root E)/2
    rw [div_le_iff₀ (by positivity)]
    linarith only [h]



end JointEntropy.Energy
