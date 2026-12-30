import Conjectures.FusionGap.Bands
import Conjectures.FusionGap.Terminal

/-! The uniform bound for finite arrays arising from marked occupations.
The optical identities and the random cap construction are proved in the paper. -/

noncomputable section
open Finset
namespace FusionGap

variable {ι κ : Type*} [Fintype ι] [Fintype κ]

/-- Uniform in the number of modes and the number of residual occupations. -/
theorem uniform_gap (s : κ → Slice ι) {D N δ : ℝ} (hD : 1 ≤ D) (hN : 0 < N)
    (hm : (∑ r, (s r).M) = N / D) (hh : (∑ r, (s r).H) = N)
    (ha : (∑ r, (s r).EA) = N * δ) (hb : (∑ r, (s r).EB) = N * δ) :
    1 / (32768 * D^3) < δ := by
  apply terminal s hD hN hm hh hb
  intro t ht ht'
  have hcs := sum_sq_le_sum_mul_sum_of_sq_le_mul
    (r := fun r => t * (s r).mass t)
    (f := fun r => 64*t*(s r).H) (g := fun r => 3*(s r).EA+(s r).EB)
    univ (fun i _ => mul_nonneg (by positivity) (s i).H_nonneg)
    (fun i _ => add_nonneg (mul_nonneg (by norm_num) (s i).EA_nonneg) (s i).EB_nonneg)
    (fun i _ => by
      linarith only [mul_le_mul_of_nonneg_left ((s i).band_bound ht ht') ht.le])
  rw [← mul_sum, ← mul_sum, sum_add_distrib, ← mul_sum, hh, ha, hb] at hcs
  apply le_of_mul_le_mul_left _ ht
  linarith only [hcs]

/-- Numerical probability ceiling for the scalings D = d(d-1), N = D(d-2). -/
theorem probability_bound (s : κ → Slice ι) {d P : ℝ} (hd : 3 ≤ d)
    (hm : (∑ r, (s r).M) = d - 2) (hh : (∑ r, (s r).H) = d*(d-1)*(d-2))
    (ha : (∑ r, (s r).EA) = d*(d-1)*(d-2)*(1-d*P))
    (hb : (∑ r, (s r).EB) = d*(d-1)*(d-2)*(1-d*P)) :
    P < (1 - 1 / (32768 * (d*(d-1))^3)) / d := by
  have hD : 1 ≤ d*(d-1) := by nlinarith
  have hN : 0 < d*(d-1)*(d-2) := mul_pos (by linarith) (by linarith)
  have hm' : (∑ r, (s r).M) = d*(d-1)*(d-2) / (d*(d-1)) := by
    rw [hm, eq_div_iff (by linarith : d*(d-1) ≠ 0), mul_comm]
  apply (lt_div_iff₀ (by linarith : 0 < d)).mpr
  linarith only [uniform_gap s hD hN hm' hh ha hb]

end FusionGap
