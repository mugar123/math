import Conjectures.JointEntropy.LowLimit

/-!
Quantities on the lower path expressed directly in the energy parameter.
The constants and rate are those of Section 5 with κ = 7/8.
-/

open Filter Topology Real Asymptotics
noncomputable section
namespace JointEntropy.Low
open High

def tE (n : ℕ) (E : ℝ) := weight n (xE E)
def scaledRate (n : ℕ) := 8/(3*√3) * (1 - 2*(n:ℝ)/(7/8 * 2^n))
def jointFloor (n : ℕ) (E : ℝ) := jointLower n (tE n E)
def marginalFloor (n : ℕ) (E : ℝ) :=
  Cov.information (1/2+E) (1/2+E) (xE E) - Cov.G (m (xE E)) -
    log (1 + (ell n (xE E)^2 - 1/4) / (m (xE E)^2 + 1/4)) - 2 * binary (tE n E ^ 2)

theorem power_scale {E : ℝ} (h : 0 < E) : E^(3/2:ℝ) = E*√E := by
  rw [show (3/2:ℝ) = 1+1/2 by norm_num,rpow_add h,rpow_one,← sqrt_eq_rpow]

theorem S_eq {E : ℝ} (h : 0 < E) : S (xE E) = 1/2+E := by
  rw [S,xE_energy h]

theorem target_determinant {E : ℝ} (h : 0 < E) :
    (1/2+E)^2 - xE E^2 = 1/4 + 2*E/3 + E^2 := by
  linarith only [xE_energy h]

theorem tE_pos (n : ℕ) {E : ℝ} (h : 0 < E) : 0 < tE n E :=
  mul_pos (a_pos n) (pow_pos (xE_pos h) 3)

theorem tE_eq (n : ℕ) {E : ℝ} (h : 0 < E) :
    tE n E = (8/(3*√3)) * E^(3/2:ℝ) / (7/8 * 2^n) := by
  rw [tE,weight,a,power_scale h,xE_scale h]
  field_simp

theorem tE_limit (n : ℕ) : Tendsto (tE n) (𝓝[>] 0) (𝓝[>] 0) :=
  (tendsto_weight n).comp xE_limit

theorem feasible_energy {n : ℕ} (hn : 3 ≤ n) :
    ∀ᶠ E : ℝ in 𝓝[>] 0, 0 < E ∧ 0 < tE n E ∧ tE n E < 1/8 ∧
      m (xE E) < 1/2 ∧ 1/2 < ell n (xE E) ∧
      ell n (xE E) < √(1/4 + 2*E/3 + E^2) := by
  filter_upwards [self_mem_nhdsWithin,
    xE_limit.eventually (Ioo_mem_nhdsGT (show (0:ℝ) < 1/3 by norm_num)),
    (tE_limit n).eventually (Ioo_mem_nhdsGT (show (0:ℝ) < 1/8 by norm_num)),
    xE_limit.eventually (path_feasible n)] with E hE hx ht hf
  have he : 0 < E := hE
  refine ⟨he, ht.1, ht.2, ?_, ?_, ?_⟩
  · unfold m S
    nlinarith only [hx.1, hx.2]
  · have hn' : 0 < (n:ℝ) := by exact_mod_cast (show 0 < n by omega)
    have hp : 0 < 1 - tE n E ^ 2 := by nlinarith only [ht.1,ht.2]
    exact lt_add_of_pos_right _ (mul_pos (mul_pos hn' hp) ht.1)
  · rw [← target_determinant he, ← S_eq he, sq]
    exact lt_sqrt_of_sq_lt hf.2.2

theorem log_cost {m ℓ : ℝ} (hm : 0 < m) (hm' : m < 1/2) (hℓ : 1/2 < ℓ) :
    log (Cov.factor m ℓ) = Cov.G m + log (1 + (ℓ^2-1/4)/(m^2+1/4)) := by
  have hl := hm.trans (hm'.trans hℓ)
  have he : 1 + (ℓ^2-1/4)/(m^2+1/4) = (m^2+ℓ^2)/(m^2+1/4) := by
    field_simp
    ring
  rw [Cov.G_eq hm, he, ← log_mul (Cov.factor_pos hm (by norm_num)).ne' (by positivity),
    Cov.factor_low hm hm', Cov.factor_low hm (hm'.trans hℓ)]
  congr 1
  field_simp
  ring

theorem marginalFloor_eq {n : ℕ} (hn : 3 ≤ n) :
    ∀ᶠ E : ℝ in 𝓝[>] 0, marginalFloor n E =
      marginalLower n (S (xE E)) (S (xE E)) (xE E) (tE n E) := by
  filter_upwards [feasible_energy hn] with E he
  obtain ⟨hp,_,_,hm,hl,_⟩ := he
  rw [marginalFloor,marginalLower,expense,small_eq (xE_pos hp), S_eq hp]
  change _ = _ - (2*binary (tE n E ^ 2) + log (Cov.factor (m (xE E)) (ell n (xE E))))
  rw [log_cost (m_pos _) hm hl]
  ring

theorem scaledRate_eq (n : ℕ) : scaledRate n = rate n / (3*√3) := by
  unfold scaledRate rate a
  field_simp

theorem scaledRate_pos {n : ℕ} (hn : 3 ≤ n) : 0 < scaledRate n := by
  rw [scaledRate_eq]
  exact div_pos (rate_pos hn) (by positivity)

theorem scaledRate_limit : Tendsto scaledRate atTop (𝓝 (8/(3*√3))) := by
  simp_rw [show scaledRate = fun n => rate n / (3*√3) by funext n; exact scaledRate_eq n]
  exact rate_limit.div_const _

theorem joint_per_weight {n : ℕ} (hn : 3 ≤ n) :
    Tendsto (fun E => jointFloor n E / tE n E) (𝓝[>] 0) (𝓝 (7/8*2^n-2*n)) :=
  (joint_lower_limit hn).comp (tE_limit n)

theorem marginal_per_weight {n : ℕ} (hn : 3 ≤ n) :
    Tendsto (fun E => marginalFloor n E / tE n E) (𝓝[>] 0) (𝓝 (7/8*2^n-2*n)) := by
  have ht := ((marginal_limit n).comp xE_limit).div_const (a n)
  rw [← rate_eq, mul_div_cancel_right₀ _ (a_pos n).ne'] at ht
  apply ht.congr'
  filter_upwards [marginalFloor_eq hn] with E he
  rw [he, Function.comp_apply, div_div, mul_comm _ (a n)]
  rfl

private theorem per_energy {n : ℕ} {f : ℝ → ℝ}
    (hf : Tendsto (fun E => f E / tE n E) (𝓝[>] 0) (𝓝 (7/8*2^n-2*n))) :
    Tendsto (fun E => f E / E^(3/2:ℝ)) (𝓝[>] 0) (𝓝 (scaledRate n)) := by
  have ht := (hf.mul_const (a n)).div_const (3*√3)
  rw [rate_eq, ← scaledRate_eq] at ht
  apply ht.congr'
  filter_upwards [self_mem_nhdsWithin] with E hE
  have he : 0 < E := hE
  have ha := a_pos n
  have hx := xE_pos he
  rw [power_scale he, xE_scale he,tE,weight]
  field_simp

theorem joint_per_energy {n : ℕ} (hn : 3 ≤ n) :
    Tendsto (fun E => jointFloor n E / E^(3/2:ℝ)) (𝓝[>] 0) (𝓝 (scaledRate n)) :=
  per_energy (joint_per_weight hn)

theorem marginal_per_energy {n : ℕ} (hn : 3 ≤ n) :
    Tendsto (fun E => marginalFloor n E / E^(3/2:ℝ)) (𝓝[>] 0) (𝓝 (scaledRate n)) :=
  per_energy (marginal_per_weight hn)

private theorem error_iff (n : ℕ) (f : ℝ → ℝ) :
    f =o[𝓝[>] 0] tE n ↔ Tendsto (fun E => f E / tE n E) (𝓝[>] 0) (𝓝 0) := by
  apply isLittleO_iff_tendsto'
  filter_upwards [self_mem_nhdsWithin] with E hE
  exact fun h => ((tE_pos n hE).ne' h).elim

theorem entropy_cost (n : ℕ) :
    (fun E => binary (tE n E ^ 2)) =o[𝓝[>] 0] tE n :=
  (error_iff n _).mpr (tendsto_binary_sq_div.comp (tE_limit n))

theorem joint_expansion {n : ℕ} (hn : 3 ≤ n) :
    (fun E => jointFloor n E - (7/8*2^n-2*n)*tE n E) =o[𝓝[>] 0] tE n := by
  have ht := (joint_per_weight hn).sub_const (7/8*2^n-2*(n:ℝ))
  rw [sub_self] at ht
  refine (error_iff n _).mpr (ht.congr' ?_)
  filter_upwards [self_mem_nhdsWithin] with E hE
  rw [sub_div, mul_div_cancel_right₀ _ (tE_pos n hE).ne']

theorem marginal_expansion {n : ℕ} (hn : 3 ≤ n) :
    (fun E => marginalFloor n E - (8/(3*√3)*E^(3/2:ℝ) - 2*n*tE n E))
      =o[𝓝[>] 0] tE n := by
  have ht := (marginal_per_weight hn).sub_const (7/8*2^n-2*(n:ℝ))
  rw [sub_self] at ht
  refine (error_iff n _).mpr (ht.congr' ?_)
  filter_upwards [self_mem_nhdsWithin] with E hE
  have he : 0 < E := hE
  have hp := tE_pos n he
  have hh : 8/(3*√3)*E^(3/2:ℝ) = 7/8*2^n*tE n E := by
    rw [tE_eq n he,mul_div_cancel₀ _ (by positivity)]
  rw [hh, ← sub_mul, sub_div, mul_div_cancel_right₀ _ hp.ne']

end JointEntropy.Low
