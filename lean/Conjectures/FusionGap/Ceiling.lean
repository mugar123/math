import Conjectures.FusionGap.Cluster

/-! Summation over all residual occupations at the two chosen thresholds. -/
noncomputable section
open Finset

namespace FusionGap
variable {ι κ τ : Type*} [Fintype τ] [Fintype ι] [Fintype κ]

def angle (d : ℝ) := 1 / (144 * (d*(d-1)))
def cutoff (d : ℝ) := 1 / (648 * (d-1))

theorem cover_deficit {d N δ : ℝ} (v : κ → Cover ι τ d (angle d))
    (hd : 3 ≤ d) (hn : 0 < N) (hm : (∑ r, (v r).M) = N/(d*(d-1)))
    (hh : (∑ r, (v r).H) = N)
    (ha : (∑ r, (v r).A) = N * δ) (hb : (∑ r, (v r).B) = N * δ) :
    1 / (6400*d*(d-1)^2) ≤ δ := by
  have hd' : 0 < d := by linarith
  have hd1 : 0 < d-1 := by linarith
  have h := sum_le_sum (s := univ) fun r _ =>
    (v r).bound hd' (show 0 < angle d by unfold angle; positivity)
      (show 0 < cutoff d by unfold cutoff; positivity)
  rw [← mul_sum, sum_add_distrib, sum_add_distrib, ← mul_sum, ← mul_sum, ← mul_sum,
    hm, hh, ha, hb] at h
  have hc : 72*angle d + 324*cutoff d / d = 1/(d*(d-1)) := by
    unfold angle cutoff
    field_simp
    ring
  have he : (25+24/angle d)/d + 9/(2 * cutoff d) =
      (6372*(d*(d-1))+25) / d := by
    unfold angle cutoff
    field_simp
    ring
  rw [hc, add_assoc, ← add_mul, he] at h
  have hex : 1 / ((6372*(d*(d-1))+25)*(d-1)) ≤ δ := by
    apply (div_le_iff₀ (by positivity)).mpr
    field_simp at h
    linarith only [h]
  refine le_trans (one_div_le_one_div_of_le (by positivity) ?_) hex
  have hD : 6 ≤ d*(d-1) := by nlinarith
  have hle : 6372*(d*(d-1))+25 ≤ 6400*(d*(d-1)) := by linarith
  linarith only [mul_le_mul_of_nonneg_right hle hd1.le]

/-- Corrected probability bound assuming the finite geometric data. -/
theorem plane_ceiling {d P : ℝ} (v : κ → Cover ι τ d (angle d)) (hd : 3 ≤ d)
    (hm : (∑ r, (v r).M) = d-2) (hh : (∑ r, (v r).H) = d*(d-1)*(d-2))
    (ha : (∑ r, (v r).A) = d*(d-1)*(d-2)*(1-d*P))
    (hb : (∑ r, (v r).B) = d*(d-1)*(d-2)*(1-d*P)) :
    P ≤ (1 - 1 / (6400*d*(d-1)^2)) / d := by
  have hD : 1 ≤ d*(d-1) := by nlinarith
  have hN : 0 < d*(d-1)*(d-2) := mul_pos (by linarith) (by linarith)
  have hm' : (∑ r, (v r).M) = d*(d-1)*(d-2)/(d*(d-1)) := by
    rw [hm, eq_div_iff (by linarith : d*(d-1) ≠ 0), mul_comm]
  apply (le_div_iff₀ (by linarith : 0 < d)).mpr
  linarith only [cover_deficit v hd hN hm' hh ha hb]

end FusionGap
