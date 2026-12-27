import ScaleMean

/-!
# Densidad de los tamaños excepcionales

Equivale a la parte II que, para cada c positivo, los tamaños donde
el exponente supera c tengan densidad natural cero. Si falla, para algún umbral la
frecuencia es al menos 1/2 en una sucesión de tamaños.
-/

namespace Erdos688.Scale
open Filter Topology Finset

noncomputable def flag (c : ℝ) (m : ℕ) : ℝ :=
  if c < epsilonFunction m then 1 else 0

noncomputable def frequency (c : ℝ) (n : ℕ) : ℝ :=
  (((range n).filter fun i => c < epsilonFunction (i+1)).card : ℝ) / n

theorem frequency_eq (c : ℝ) : frequency c = mean (flag c) := by
  funext n
  rw [frequency,mean,div_eq_inv_mul]
  simp [flag]

theorem frequency_spike {a : ℝ} (ha : 0 < a) (ha' : a < 1) :
    ∀ᶠ n : ℕ in atTop, a < epsilonFunction n → 1/2 ≤ frequency (a/4) n := by
  obtain ⟨M,hM⟩ := eventually_atTop.1 (shrink_half_interval ha ha')
  filter_upwards [eventually_gt_atTop (2*M)] with n hn
  intro h
  rw [frequency_eq]
  refine mean_lower_half (by omega) (fun _ _ => ?_) zero_le_one ?_
  · unfold flag
    split <;> norm_num
  · intro m hm hnm
    simp [flag,hM m (by omega) n hm hnm h]

theorem density_iff_target :
    (∀ c : ℝ, 0 < c → Tendsto (frequency c) atTop (𝓝 0)) ↔ Blueprint.TargetII := by
  constructor
  · intro h
    rw [targetII_iff_littleO,Asymptotics.isLittleO_iff]
    simp only [Real.norm_eq_abs,abs_one,mul_one]
    intro c hc
    let a := min c (1/2)
    have ha : 0 < a := lt_min hc (by norm_num)
    have ha' : a < 1 := lt_of_le_of_lt (min_le_right _ _) (by norm_num)
    filter_upwards [frequency_spike ha ha',(h (a/4) (by positivity)).eventually_lt_const
      (show (0:ℝ) < 1/2 by norm_num),eventually_ge_atTop (1:ℕ)] with n hs he hn
    rw [abs_of_nonneg (sup_nonneg hn)]
    exact le_trans (b := a) (le_of_not_gt fun hhi => he.not_ge (hs hhi)) (min_le_left _ _)
  · intro h c hc
    rw [frequency_eq]
    apply mean_tendsto
    refine (tendsto_const_nhds (x := (0:ℝ))).congr' ?_
    filter_upwards [(tendsto_iff_target.mpr h).eventually_lt_const hc] with n he
    simp [flag,he.not_gt]

end Erdos688.Scale
