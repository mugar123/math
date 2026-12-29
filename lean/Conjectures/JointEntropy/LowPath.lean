import Conjectures.JointEntropy.HighRates
import Conjectures.JointEntropy.EnergyLimit

/-! Section 5. Put x = √(E/3). The target has both variances S = 1/2+3x²
and covariance x. Factoring the exponential of twice the marginal bound
avoids taking a difference of second-order logarithms numerically. -/

open Real Filter Topology
noncomputable section
namespace JointEntropy.Low
open High

def S (x : ℝ) := 1/2+3*x^2
def m (x : ℝ) := S x - x
def a (n : ℕ) : ℝ := 8 / (7/8 * 2^n)
def weight (n : ℕ) (x : ℝ) := a n * x^3
def L (n : ℕ) (x : ℝ) := n * (1 - weight n x ^ 2) * a n
def ell (n : ℕ) (x : ℝ) := internal n (weight n x)
def rate (n : ℕ) : ℝ := 8 - 2*n*a n

theorem a_pos (n : ℕ) : 0 < a n := by unfold a; positivity

theorem rate_eq (n : ℕ) : (7/8*2^n-2*n) * a n = rate n := by
  unfold rate a
  field_simp

theorem rate_pos {n : ℕ} (hn : 3 ≤ n) : 0 < rate n := by
  rw [← rate_eq]
  exact mul_pos (deficit_rate_pos hn) (a_pos n)

theorem ell_eq (n : ℕ) (x : ℝ) : ell n x = 1/2 + L n x*x^3 := by
  unfold ell internal L weight
  ring

theorem S_pos (x : ℝ) : 0 < S x := by unfold S; positivity

theorem m_pos (x : ℝ) : 0 < m x := by
  unfold m S
  nlinarith [sq_nonneg (6*x-1)]

theorem small_eq {x : ℝ} (hx : 0 < x) : Cov.small (S x) (S x) x = m x := by
  rw [Cov.small, sqrt_mul_self (S_pos x).le, abs_of_pos hx, m]

theorem tendsto_weight (n : ℕ) : Tendsto (weight n) (𝓝[>] 0) (𝓝[>] 0) := by
  refine tendsto_nhdsWithin_iff.mpr ⟨?_,?_⟩
  · have h : ContinuousAt (weight n) 0 := by unfold weight; fun_prop
    have hc : weight n 0 = 0 := by simp [weight]
    simpa only [hc] using (tendsto_nhdsWithin_of_tendsto_nhds (s := Set.Ioi 0) h.tendsto)
  · filter_upwards [self_mem_nhdsWithin] with x hx
    exact mul_pos (a_pos n) (pow_pos (show 0 < x from hx) 3)

theorem path_feasible (n : ℕ) :
    ∀ᶠ x : ℝ in 𝓝[>] 0, 0 < x ∧ m x < ell n x ∧ (ell n x)^2 < S x * S x - x^2 := by
  have h : ContinuousAt (fun x => x * L n x * (ell n x + 1/2)) 0 := by
    unfold L ell internal weight
    fun_prop
  have hh := (tendsto_nhdsWithin_of_tendsto_nhds (s := Set.Ioi 0) h.tendsto).eventually_lt_const
    (show (0:ℝ)*L n 0*(ell n 0+1/2) < 2 by norm_num)
  filter_upwards [Ioo_mem_nhdsGT (show (0:ℝ) < 1/3 by norm_num),
    (tendsto_weight n).eventually (Ioo_mem_nhdsGT (show (0:ℝ) < 1 by norm_num)), hh]
    with x hx ht hb
  refine ⟨hx.1, ?_, ?_⟩
  · have he : 1/2 ≤ ell n x := by
      unfold ell internal
      apply le_add_of_nonneg_right
      have ht' : 0 < 1-weight n x ^ 2 := by nlinarith [ht.1,ht.2]
      exact mul_nonneg (mul_nonneg (Nat.cast_nonneg _) ht'.le) ht.1.le
    unfold m S
    nlinarith [hx.1,hx.2]
  · have hsq : (ell n x)^2-1/4 = x^2 * (x * L n x * (ell n x + 1/2)) := by
      rw [ell_eq]
      ring
    have hx0 := hx.1
    have hlt := mul_lt_mul_of_pos_left hb (show 0 < x^2 by positivity)
    unfold S
    linarith only [hsq,hlt,sq_nonneg (x^2)]

def base (x : ℝ) :=
  (9*x^2+2)*(2-6*x+20*x^2-45*x^3+54*x^4-54*x^5)/2

lemma base_identity (x : ℝ) :
    (S x)^2*m x - (S x+x)*((m x)^2+1/4)^2 = x^3*base x := by
  unfold base m S
  ring

def coeff (n : ℕ) (x : ℝ) :=
  (base x - (S x+x)*L n x*(ell n x+1/2)*(2*(m x)^2+(ell n x)^2+1/4)) /
    ((S x+x)*((m x)^2+(ell n x)^2)^2)

theorem coeff_zero (n : ℕ) : coeff n 0 = 2 * rate n := by
  norm_num [coeff,base,m,S,L,ell,internal,weight,rate]
  ring

theorem coeff_limit (n : ℕ) : Tendsto (coeff n) (𝓝[>] 0) (𝓝 (2 * rate n)) := by
  rw [← coeff_zero]
  have h : ContinuousAt (coeff n) 0 := by
    unfold coeff
    refine ContinuousAt.div ?_ ?_ ?_
    · unfold base m S L ell internal weight
      fun_prop
    · unfold m S ell internal weight
      fun_prop
    · norm_num [m,S,ell,internal,weight]
  exact h.continuousWithinAt

def excess (n : ℕ) (x : ℝ) :=
  Cov.information (S x) (S x) x - log (Cov.factor (m x) (ell n x))

theorem normalized_excess (n : ℕ) {x : ℝ} (hx : 0 < x) (hl : m x < ell n x) :
    exp (2*excess n x) - 1 = x^3 * coeff n x := by
  have hm := m_pos x
  have hs := S_pos x
  have hd : S x*S x-x^2 = m x*(S x+x) := by unfold m; ring
  have h : 0 < m x ^ 2 + ell n x ^ 2 := by positivity
  have he : 0 < ell n x := hm.trans hl
  have hf : Cov.factor (m x) (ell n x) = (m x ^ 2 + ell n x ^ 2) / m x := by
    rw [Cov.factor_low hm hl]
    field_simp
  rw [excess, Cov.information, hd, mul_sub, mul_div_cancel₀ _ (by norm_num : (2:ℝ) ≠ 0),
    exp_sub, exp_log (by positivity), two_mul (log _), exp_add, exp_log (Cov.factor_pos hm he), hf]
  have hh : ell n x ^ 2 - 1/4 = x^3 * L n x * (ell n x+1/2) := by
    rw [ell_eq]
    ring
  unfold coeff
  have hv : 0 < S x+x := by positivity
  field_simp
  linear_combination 8 * base_identity x - 8 * (S x+x)*(2*m x^2+ell n x^2+1/4)*hh

end JointEntropy.Low
