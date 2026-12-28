import FixedTotal

/-!
# Erdős 688 · Basta un solo tamaño del conjunto de raíces

La hipótesis aritmética se exige únicamente para cardinal ⌊t M⌋. Si una
elección de clases dejase libres demasiados sitios, entre ellos se podría
escoger exactamente ese número de raíces. El factorial de su cardinal
aporta un factor t adicional en el umbral del logaritmo.
-/

namespace Erdos688.Fixed
open Finset Filter RowFraction

/-- Hipótesis en un cardinal exacto. No se presupone que los conjuntos
    de este tamaño sean complementos de uniones de clases. -/
def Slice (t γ : ℝ) : Prop :=
  ∀ᶠ M : ℕ in atTop, ∀ T : Finset ℕ, T ⊆ Icc 1 M → T.card = ⌊t*M⌋₊ →
    γ * M * Real.log M ≤ Real.log (divisor T)

/-- Estimación finita para una posible elección de raíces en los huecos. -/
theorem witness_of_small {a t : ℝ} (ha : 0 ≤ a) (ht : 0 ≤ t) {M : ℕ} (hm : 1 ≤ M)
    {z : ℕ → ℕ} (h : ((sites a 1 M z).card : ℝ) < (1-t) * M) :
    ∃ T : Finset ℕ, T ⊆ Icc 1 M ∧ T.card = ⌊t*M⌋₊ ∧
      Real.log (divisor T) ≤ t * M * (a * Real.log M + Real.log 4 + 2) := by
  let U := sites a 1 M z
  have hu : U ⊆ Icc 1 M := filter_subset _ _
  have hn : ⌊t*M⌋₊ ≤ (Icc 1 M \ U).card := by
    refine Nat.floor_le_of_le ?_
    rw [card_sdiff_of_subset hu, Nat.cast_sub (card_le_card hu),
      show (Icc 1 M).card = M by rw [Nat.card_Icc]; omega]
    change (U.card : ℝ) < (1-t)*M at h
    linarith only [h]
  obtain ⟨T,hts,hc⟩ := exists_subset_card_eq hn
  have hs : T ⊆ Icc 1 M := hts.trans sdiff_subset
  have hd := total_card_upper ha hm hs
  have he : part a 1 M T = 1 := part_subsites (z := z) hts
  rw [he, Nat.cast_one, Real.log_one, add_zero, hc] at hd
  have hl := Real.log_natCast_nonneg M
  have h4 : 0 ≤ Real.log 4 := Real.log_nonneg (by norm_num)
  exact ⟨T,hs,hc,hd.trans (mul_le_mul_of_nonneg_right
    (Nat.floor_le (mul_nonneg ht (Nat.cast_nonneg M))) (by positivity))⟩

theorem uniform_of_slice {a t γ : ℝ} (ha : 0 ≤ a) (ht : 0 ≤ t)
    (hgap : a * t < γ) (h : Slice t γ) : Uniform a 1 (1-t) := by
  have hn : Tendsto (fun n : ℕ => (n : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have hd := sub_pos.mpr hgap
  have hL := (Real.tendsto_log_atTop.comp hn).eventually
    (eventually_gt_atTop (t * (Real.log 4 + 2) / (γ - a*t)))
  filter_upwards [h, eventually_ge_atTop (1:ℕ),hL] with M hM hm hl z
  by_contra! hsmall
  obtain ⟨T,hi,hc,hu⟩ := witness_of_small ha ht hm hsmall
  change t * (Real.log 4 + 2) / (γ - a*t) < Real.log (M:ℝ) at hl
  have hp : (0:ℝ) < M := Nat.cast_pos.mpr hm
  have h₁ := mul_lt_mul_of_pos_left ((div_lt_iff₀ hd).mp hl) hp
  linarith only [h₁, (hM T hi hc).trans hu]

theorem density_of_slice {a t γ : ℝ} (ha : 0 ≤ a) (ht : 0 ≤ t)
    (hgap : a * t < γ) (h : Slice t γ) : 1-t ≤ density a 1 :=
  le_density_of_uniform (uniform_of_slice ha ht hgap h)

/-- Un solo t entre cero y uno y un margen sobre t²/(e-1) bastan para
    bajar de 1/e. La cota de Slice para esos parámetros sigue abierta. -/
theorem strict_of_slice {t γ : ℝ} (ht : 0 < t) (ht1 : t < 1)
    (hgap : t^2 / (Real.exp 1 - 1) < γ) (h : Slice t γ) :
    limsup epsilonFunction atTop < Real.exp (-1) := by
  have he : 2 < Real.exp 1 := by linarith only [Real.exp_one_gt_d9]
  have hp : 0 < Real.exp 1 - 1 := by linarith only [he]
  have h₀ : 0 < t / (Real.exp 1 - 1) := div_pos ht hp
  have h₁ : t / (Real.exp 1 - 1) < 1 := by
    rw [div_lt_iff₀ hp]
    linarith only [ht1,he]
  have h₂ : t / (Real.exp 1 - 1) < γ / t := by
    rw [lt_div_iff₀ ht,div_mul_eq_mul_div,← pow_two]
    exact hgap
  obtain ⟨a,hal,ha⟩ := exists_between (lt_min h₁ h₂)
  obtain ⟨ha1,hg⟩ := lt_min_iff.mp ha
  have hap := h₀.trans hal
  refine shifted hap ha1 le_rfl (sub_pos.mpr ht1)
    (density_of_slice hap.le ht.le ((lt_div_iff₀ ht).mp hg) h) ?_
  simpa only [sub_sub_cancel] using hal

/-- La condición de una séptima parte se sigue del umbral 4/7 para
    conjuntos de ⌊6M/7⌋ raíces. -/
theorem below36_of_slice {γ : ℝ} (hγ : 4/7 < γ) (h : Slice (6/7) γ) :
    limsup epsilonFunction atTop < 359986/1000000 := by
  have ha : 1 / (Real.exp 1 - 1) ≤ 2/3 := by
    rw [div_le_iff₀ (by linarith only [Real.exp_one_gt_d9] : 0 < Real.exp 1 - 1)]
    linarith only [Real.exp_one_gt_d9]
  have hd : 1/7 ≤ density (2/3) 1 := by
    rw [show (1:ℝ)/7 = 1-6/7 by norm_num]
    exact density_of_slice (by norm_num) (by norm_num) (by linarith only [hγ]) h
  exact (improved ha (by norm_num) le_rfl (by norm_num) hd).1.trans_lt cut_seventh

#print axioms witness_of_small
#print axioms uniform_of_slice
#print axioms density_of_slice
#print axioms strict_of_slice
#print axioms below36_of_slice
end Erdos688.Fixed
