import Conjectures.JointEntropy.EntropyLimit

/-! Quantitative entropy cost and one-mode matrix identities. -/
open Filter Topology Asymptotics Real
noncomputable section
namespace JointEntropy

theorem binary_sq_estimate {t : ℝ} (hp : 0 < t) (ht : t ≤ exp (-1)) :
    0 ≤ binary (t^2) ∧ binary (t^2) ≤ t^2*(1-2*log t) ∧
      t^2*(1-2*log t) ≤ 3*(t^2*|log t|) := by
  have h₁ : t < 1 := ht.trans_lt (exp_lt_one_iff.mpr (by norm_num))
  have h₂ : t^2 < 1 := by nlinarith
  have hx := sub_pos.mpr h₂
  have hl := Real.log_nonpos (sq_nonneg t) h₂.le
  have hr := Real.log_nonpos hx.le (sub_le_self 1 (sq_nonneg t))
  have hlog : log t ≤ -1 := (Real.log_le_iff_le_exp hp).mpr ht
  refine ⟨sub_nonneg.mpr (le_trans
    (mul_nonpos_of_nonneg_of_nonpos hx.le hr)
    (mul_nonneg_of_nonpos_of_nonpos (neg_nonpos.mpr (sq_nonneg t)) hl)), ?_, ?_⟩
  · have h := mul_le_mul_of_nonneg_left (log_lower hx) hx.le
    rw [mul_sub, mul_one, mul_inv_cancel₀ hx.ne'] at h
    unfold binary
    rw [Real.log_pow, Nat.cast_ofNat]
    linarith only [h]
  · rw [abs_of_nonpos (by linarith : log t ≤ 0)]
    linear_combination t^2*hlog

theorem binary_sq_order : (fun t : ℝ => binary (t^2)) =O[𝓝[>] 0] (fun t => t^2*|log t|) := by
  apply isBigO_iff.mpr
  refine ⟨3, ?_⟩
  filter_upwards [Ioc_mem_nhdsGT (exp_pos (-1))] with t ht
  obtain ⟨h₁,h₂,h₃⟩ := binary_sq_estimate ht.1 ht.2
  rw [Real.norm_of_nonneg h₁, Real.norm_of_nonneg (by positivity : 0 ≤ t^2*|log t|)]
  exact h₂.trans h₃

namespace Cov

/-- Explicit positive symmetric determinant-one square root of B/ℓ.
The last equalities give the three entries of the Gram matrix. -/
theorem symmetric_factor {x y z ℓ : ℝ} (hx : 0 < x) (hy : 0 < y) (hl : 0 < ℓ)
    (hd : x*y-z^2 = ℓ^2) :
    let w := √(ℓ*(x+y+2*ℓ))
    let a := (x+ℓ)/w
    let b := z/w
    let d := (y+ℓ)/w
    0 < a ∧ 0 < d ∧ a*d-b^2 = 1 ∧
      ℓ*(a^2+b^2) = x ∧ ℓ*(a*b+b*d) = z ∧ ℓ*(b^2+d^2) = y := by
  intro w a b d
  have hp : 0 < w := by unfold w; positivity
  have hw : w^2 = ℓ*(x+y+2*ℓ) := sq_sqrt (by positivity)
  unfold a b d
  refine ⟨by positivity, by positivity, ?_, ?_, ?_, ?_⟩
  all_goals
    field_simp
    rw [hw]
  · linear_combination hd
  · linear_combination -ℓ*hd
  · ring
  · linear_combination -ℓ*hd

end Cov
end JointEntropy
