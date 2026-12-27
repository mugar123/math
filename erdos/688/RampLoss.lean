import RampBands

/-!
# Coste de las etiquetas y de la diagonal

Una eliminación de masa recíproca pequeña puede afectar a cualquiera de
las coordenadas de una pareja. Para acotar las pérdidas basta el cuadrado
entero de la franja. Se conserva el corte por rectángulos en la suma.
-/
open Filter Topology
namespace Erdos688.Ramp
open Finset Bands Sync

noncomputable def eligible (n : ℕ) (E : Finset ℕ) :=
  (board n).filter fun e => e.1 ≠ e.2 ∧ e.1 ∉ E ∧ e.2 ∉ E

theorem mass_nn (e : ℕ × ℕ) : 0 ≤ mass e := by unfold mass; positivity

theorem mass_join (X Y : Finset (ℕ × ℕ)) :
    (∑ e ∈ X ∪ Y, mass e) ≤ (∑ e ∈ X, mass e) + ∑ e ∈ Y, mass e := by
  rw [← sum_union_inter]
  exact le_add_of_nonneg_right (sum_nonneg fun e _ => mass_nn e)

theorem diag_mass (U : Finset ℕ) : (∑ e ∈ U.diag, mass e) = Sync.diag U := by
  rw [sum_diag]
  simp only [Sync.diag, mass, sq]

theorem discard {n : ℕ} (hn : 1 < n) (E : Finset ℕ) :
    (∑ e ∈ board n, mass e) ≤
      (∑ e ∈ eligible n E, mass e) + Sync.diag (zone n) + 2 * weight E * weight (zone n) := by
  let Z := zone n
  have hs : board n ⊆ eligible n E ∪ Z.diag ∪ ((E ×ˢ Z) ∪ (Z ×ˢ E)) := by
    intro e he
    obtain ⟨hl,hr,_⟩ := board_info hn he
    by_cases hp : e.1 ∈ E
    · exact mem_union_right _ (mem_union_left _ (mem_product.mpr ⟨hp,hr⟩))
    by_cases hq : e.2 ∈ E
    · exact mem_union_right _ (mem_union_right _ (mem_product.mpr ⟨hl,hq⟩))
    apply mem_union_left
    by_cases heq : e.1 = e.2
    · exact mem_union_right _ (mem_diag.mpr ⟨hl,heq⟩)
    exact mem_union_left _ (mem_filter.mpr ⟨he,heq,hp,hq⟩)
  have he := (sum_le_sum_of_subset_of_nonneg hs (fun e _ _ => mass_nn e)).trans
    ((mass_join _ _).trans (add_le_add (mass_join _ _) (mass_join _ _)))
  rw [diag_mass, rect_mass, rect_mass] at he
  unfold Z at he
  linarith only [he]

theorem zone_upper : ∀ᶠ n : ℕ in atTop, weight (zone n) < 21/50 := by
  apply eventually_band_mass_lt (by norm_num) (by norm_num)
  exact lt_of_le_of_lt (Real.log_le_sub_one_of_pos (by norm_num)) (by norm_num)

theorem diag_small : ∀ᶠ n : ℕ in atTop, Sync.diag (zone n) ≤ 1/100000 := by
  have hh := (tendsto_rpow_atTop (by norm_num : (0:ℝ) < 9/25)).comp
    tendsto_natCast_atTop_atTop
  filter_upwards [zone_upper,hh.eventually (eventually_ge_atTop (100000:ℝ))] with n hw hn
  change 100000 ≤ (n:ℝ)^((9:ℝ)/25) at hn
  calc
    _ ≤ ∑ p ∈ zone n, (p:ℝ)⁻¹ * (100000:ℝ)⁻¹ := by
      refine sum_le_sum fun p hp => ?_
      have hy := hn.trans_lt ((mem_band ..).mp hp).1.1
      rw [sq]
      exact mul_le_mul_of_nonneg_left
        ((inv_le_inv₀ (lt_trans (by norm_num) hy) (by norm_num)).mpr hy.le) (by positivity)
    _ ≤ 1/100000 := by rw [← sum_mul]; unfold weight at hw; linarith

theorem eligible_lower :
    ∀ᶠ n : ℕ in atTop, ∀ E : Finset ℕ, weight E ≤ 1/5000 →
    6555/100000 ≤ ∑ e ∈ eligible n E, mass e := by
  have h := board_tendsto.eventually_const_lt
    (lt_of_lt_of_le (by norm_num : (6574:ℝ)/100000 < 100/1521) fifty)
  filter_upwards [eventually_gt_atTop (1:ℕ),h,zone_upper,diag_small] with n hn hm hw hd E he
  have hcost : 2*weight E*weight (zone n) ≤ 2*(1/5000)*(21/50) :=
    mul_le_mul (mul_le_mul_of_nonneg_left he (by norm_num)) hw.le
      (weight_nonneg _) (by norm_num)
  linarith only [discard hn E, hm, hd, hcost]

#print axioms mass_nn
#print axioms mass_join
#print axioms diag_mass
#print axioms discard
#print axioms zone_upper
#print axioms diag_small
#print axioms eligible_lower
end Erdos688.Ramp
