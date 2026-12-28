import TupleSieve

/-!
# Erdős 688 · Pasar del diámetro al máximo cardinal

Una cota inferior eventual por 0,99 k log k para el diámetro ya
implica la hipótesis de cardinal usada en la transferencia.
-/

namespace Erdos688.Tuple
open Finset Filter

def DiameterFloor (c : ℝ) : Prop :=
  ∀ᶠ k : ℕ in atTop, ∀ A : Finset ℕ, A.card = k → Admissible A →
    ∀ a b : ℕ, A ⊆ Icc a b → c*k*Real.log k ≤ (b:ℝ) - a

theorem large_card (K : ℕ) :
    ∀ᶠ M : ℕ in atTop, ∀ k : ℕ, (M:ℝ) < k * Real.log M →
      K ≤ k ∧ 999/1000 * Real.log M ≤ Real.log k := by
  have hn := tendsto_natCast_atTop_atTop (R := ℝ)
  have hl := Real.isLittleO_log_id_atTop.tendsto_div_nhds_zero
  have ha := (hl.comp hn).eventually_lt_const
    (by positivity : (0:ℝ) < 1 / ((K:ℝ)+1))
  have hb := (hl.comp (Real.tendsto_log_atTop.comp hn)).eventually_lt_const
    (by norm_num : (0:ℝ) < 1/1000)
  filter_upwards [eventually_gt_atTop 1,ha,hb] with M hm hM hL k hk
  have hm' : (1:ℝ) < M := by exact_mod_cast hm
  have hM0 := zero_lt_one.trans hm'
  have hL0 := Real.log_pos hm'
  have h1 : Real.log M / (M:ℝ) < 1 / ((K:ℝ)+1) := hM
  have h2 : Real.log (Real.log M) / Real.log M < 1/1000 := hL
  rw [div_lt_div_iff₀ hM0 (by positivity)] at h1
  rw [div_lt_iff₀ hL0] at h2
  constructor
  · have H : (K:ℝ) * Real.log M ≤ k * Real.log M := by linarith
    exact_mod_cast le_of_mul_le_mul_right H hL0
  · have hx : (M:ℝ) / Real.log M ≤ k := (div_le_iff₀ hL0).mpr hk.le
    have H := Real.log_le_log (div_pos hM0 hL0) hx
    rw [Real.log_div hM0.ne' hL0.ne'] at H
    linarith only [H,h2]

theorem upper_of_diameter (h : DiameterFloor (99/100)) : Upper (102/100) := by
  obtain ⟨K,hK⟩ := eventually_atTop.mp h
  filter_upwards [large_card K] with M hm A hA ha
  by_contra! hbad
  have hn := Nat.cast_nonneg (α := ℝ) M
  obtain ⟨hk,hl⟩ := hm A.card (by linarith only [hn,hbad])
  have hd := hK A.card hk A rfl ha 1 M hA
  rw [Nat.cast_one] at hd
  linarith only [hn,hd,hbad,mul_le_mul_of_nonneg_left hl (Nat.cast_nonneg (α := ℝ) A.card)]

#print axioms large_card
#print axioms upper_of_diameter
end Erdos688.Tuple
