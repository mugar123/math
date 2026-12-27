import ScaleSequence
import Mathlib.Analysis.Asymptotics.SpecificAsymptotics

/-!
# El promedio de los exponentes detecta las coberturas excepcionales

Si ε_n supera a para un n suficientemente grande, cada término entre n/2 y n
supera a/4. Por tanto el promedio de los n primeros términos supera o
iguala a/8. Se consideran las posiciones de 1 a n.
-/

namespace Erdos688.Scale
open Filter Topology Finset

noncomputable def mean (f : ℕ → ℝ) (n : ℕ) :=
  (n:ℝ)⁻¹ * ∑ i ∈ range n, f (i+1)

theorem mean_tendsto {f : ℕ → ℝ} {a : ℝ} (h : Tendsto f atTop (𝓝 a)) :
    Tendsto (mean f) atTop (𝓝 a) :=
  (h.comp (tendsto_add_atTop_nat 1)).cesaro

theorem mean_lower_half {n : ℕ} (hn : 0 < n) {f : ℕ → ℝ}
    (hf : ∀ i, 1 ≤ i → 0 ≤ f i) {c : ℝ} (hc : 0 ≤ c)
    (hl : ∀ m : ℕ, m ≤ n → n ≤ 2*m → c ≤ f m) :
    c/2 ≤ mean f n := by
  let S := Ico (n/2) n
  have hs : S ⊆ range n := fun i hi => mem_range.mpr (mem_Ico.mp hi).2
  have hcount : n ≤ 2*S.card := by
    rw [show S = Ico (n/2) n by rfl,Nat.card_Ico]
    omega
  have hreal : (n:ℝ) ≤ 2*S.card := by exact_mod_cast hcount
  have hn' : 0 < (n:ℝ) := Nat.cast_pos.mpr hn
  rw [mean,← div_eq_inv_mul,le_div_iff₀ hn']
  calc
    c/2 * n ≤ S.card * c := by nlinarith [mul_le_mul_of_nonneg_right hreal hc]
    _ = ∑ _i ∈ S, c := by rw [sum_const,nsmul_eq_mul]
    _ ≤ ∑ i ∈ S, f (i+1) := by
      refine sum_le_sum fun i hi => hl (i+1) ?_ ?_ <;>
        obtain ⟨hl',hu⟩ := mem_Ico.mp hi <;> omega
    _ ≤ _ := sum_le_sum_of_subset_of_nonneg hs (fun i _ _ => hf _ (Nat.succ_pos i))

theorem mean_spike {a : ℝ} (ha : 0 < a) (ha' : a < 1) :
    ∀ᶠ n : ℕ in atTop, a < epsilonFunction n → a/8 ≤ mean epsilonFunction n := by
  obtain ⟨M,hM⟩ := eventually_atTop.1 (shrink_half_interval ha ha')
  filter_upwards [eventually_gt_atTop (2*M)] with n hn
  intro h
  rw [show a/8 = a/4/2 by ring]
  refine mean_lower_half (by omega) (fun _ hi => sup_nonneg hi) (by positivity) ?_
  exact fun m hm hnm => (hM m (by omega) n hm hnm h).le

theorem mean_iff_target :
    Tendsto (mean epsilonFunction) atTop (𝓝 0) ↔ Blueprint.TargetII := by
  refine ⟨fun h => ?_,fun h => mean_tendsto (tendsto_iff_target.mpr h)⟩
  rw [targetII_iff_littleO,Asymptotics.isLittleO_iff]
  simp only [Real.norm_eq_abs,abs_one,mul_one]
  intro c hc
  let a := min c (1/2)
  have ha : 0 < a := lt_min hc (by norm_num)
  have ha' : a < 1 := lt_of_le_of_lt (min_le_right _ _) (by norm_num)
  filter_upwards [mean_spike ha ha',h.eventually_lt_const
    (show 0 < a/8 by positivity),eventually_ge_atTop (1:ℕ)] with n hs he hn
  rw [abs_of_nonneg (sup_nonneg hn)]
  exact le_trans (b := a) (le_of_not_gt fun hhi => he.not_ge (hs hhi)) (min_le_left _ _)

theorem mean_iff_littleO :
    mean epsilonFunction =o[atTop] (fun _ : ℕ => (1:ℝ)) ↔
      epsilonFunction =o[atTop] (fun _ : ℕ => (1:ℝ)) := by
  rw [← targetII_iff_littleO,Asymptotics.isLittleO_one_iff ℝ,mean_iff_target]

end Erdos688.Scale
