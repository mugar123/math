import RowFractionBands
import SeventhProduct

/-!
# Erdős 688 · Completar una franja cuando faltan primos

Se permite que el propio p sobrepase M^a. Se completa solo dentro de
la hipótesis local y se usa el producto de los huecos conservados.
El coeficiente en el límite es (1-δ)/a. El parámetro S se puede elegir
igual a log(n/p) aunque se haya redondeado la longitud M hacia arriba.
-/

namespace Erdos688.RowFraction
open Bands Finset Filter Local Seventh

private theorem floor_log {a C : ℝ} (ha : 0 < a) (hC : 1 < C) :
    ∀ᶠ M : ℕ in atTop, let k := ⌊(M:ℝ)^a⌋₊
      1 < k ∧ 7 / Real.log k ≤ Real.log C ∧ a * Real.log M ≤ C * Real.log k := by
  let k := fun M : ℕ => ⌊(M:ℝ)^a⌋₊
  have ht := (tendsto_rpow_atTop ha).comp (tendsto_natCast_atTop_atTop (R := ℝ))
  have hk : Tendsto k atTop atTop := by
    refine tendsto_atTop.2 fun X => ?_
    exact (ht.eventually (eventually_ge_atTop (X:ℝ))).mono fun _ h => Nat.le_floor h
  have hl := Real.tendsto_log_atTop.comp ((tendsto_natCast_atTop_atTop (R := ℝ)).comp hk)
  filter_upwards [eventually_gt_atTop (0:ℕ), hk.eventually (eventually_gt_atTop 1),
    (hl.const_div_atTop 7).eventually_lt_const (Real.log_pos hC),
    hl.eventually (eventually_ge_atTop (Real.log 2 / (C-1)))] with M hM hk' h₁ h₂
  refine ⟨hk',h₁.le,?_⟩
  have hpos : 1 < (k M : ℝ) := by exact_mod_cast hk'
  have hu : (M:ℝ)^a ≤ 2 * k M := by
    have hh : (M:ℝ)^a < (k M : ℝ)+1 := Nat.lt_floor_add_one _
    linarith only [hh,hpos]
  have h₃ := Real.log_le_log (Real.rpow_pos_of_pos (Nat.cast_pos.mpr hM) _) hu
  rw [Real.log_rpow (Nat.cast_pos.mpr hM),
    Real.log_mul (by norm_num) (zero_lt_one.trans hpos).ne'] at h₃
  change Real.log 2 / (C-1) ≤ Real.log (k M) at h₂
  change a * Real.log M ≤ C * Real.log (k M)
  linarith only [h₃,(div_le_iff₀ (sub_pos.mpr hC)).mp h₂]

/-- El umbral para M sirve a la vez para todos los cortes p de la fila. -/
theorem product_bound {a C : ℝ} (ha : 0 < a) (hC : 1 < C) :
    ∀ᶠ M : ℕ in atTop, ∀ S : ℝ, 0 < S → S ≤ Real.log M →
      ∀ p : ℕ, a*S ≤ Real.log p →
        Real.exp (toll (mods p ⌊(M:ℝ)^a⌋₊)) ≤ C^2 * (Real.log p / (a*S)) := by
  filter_upwards [floor_log ha hC] with M hm S hs hsm p hp
  let k := ⌊(M:ℝ)^a⌋₊
  obtain ⟨hk,hfee,hlog⟩ := hm
  have hc := zero_lt_one.trans hC
  have hp0 := (mul_pos ha hs).trans_le hp
  rcases le_total k p with h|h
  · have hk' : 1 < (k:ℝ) := by exact_mod_cast hk
    have hl := Real.log_pos hk'
    have h₁ := (toll_upper hk h).trans (add_le_add_right hfee _)
    refine (Real.exp_le_exp.mpr h₁).trans ?_
    rw [Real.exp_add,Real.exp_sub,Real.exp_log hp0,Real.exp_log hl,Real.exp_log hc]
    have h₂ : Real.log p / Real.log k ≤ C * (Real.log p / (a*S)) := by
      rw [← mul_div_assoc, div_le_div_iff₀ hl (mul_pos ha hs)]
      have h₃ : a*S ≤ C * Real.log k := (mul_le_mul_of_nonneg_left hsm ha.le).trans hlog
      exact (mul_le_mul_of_nonneg_left h₃ hp0.le).trans_eq (by ring)
    exact (mul_le_mul_of_nonneg_right h₂ hc.le).trans_eq (by ring)
  · have hempty : mods p k = ∅ := by
      refine eq_empty_of_forall_notMem fun q hq => ?_
      obtain ⟨hl,hu⟩ := mem_Ioc.mp (mem_filter.mp hq).1
      exact hl.not_ge (hu.trans h)
    change Real.exp (toll (mods p k)) ≤ _
    rw [hempty,toll,sum_empty,Real.exp_zero]
    exact one_le_mul_of_one_le_of_one_le (one_le_pow₀ hC.le)
      ((one_le_div (mul_pos ha hs)).mpr hp)

/-- Se conservan las clases reales de todos los primos disponibles q > p.
    Las auxiliares se usan únicamente en el intervalo de índices. -/
theorem completed {a b d : ℝ} (ha : 0 < a) (hb : b ≤ 1) (hd : d < 1)
    (h : d < density a b) :
    ∀ᶠ M : ℕ in atTop, ∀ S : ℝ, 0 < S → S ≤ Real.log M →
      ∀ p : ℕ, a*S ≤ Real.log p → ∀ z : ℕ → ℕ,
        (1 - (1-d)/a * (Real.log p / S)) * M ≤ ((covered M p z).card : ℝ) := by
  obtain ⟨d',hd',h₀⟩ := exists_between (lt_min hd h)
  obtain ⟨h₁,h₂⟩ := lt_min_iff.mp h₀
  let C := Real.sqrt ((1-d)/(1-d'))
  have hratio := (one_lt_div (sub_pos.mpr h₁)).mpr (sub_lt_sub_left hd' 1)
  have hc : 1 < C := by
    simpa only [Real.sqrt_one] using Real.sqrt_lt_sqrt zero_le_one hratio
  have hC : (1-d')*C^2 = 1-d := by
    rw [show C^2 = (1-d)/(1-d') from Real.sq_sqrt (zero_le_one.trans hratio.le)]
    exact mul_div_cancel₀ _ (sub_pos.mpr h₁).ne'
  filter_upwards [le_density_iff.mp le_rfl d' h₂, product_bound ha hc,
    eventually_ge_atTop (1:ℕ)] with M hM hp hm S hs hsm p hl z
  let k := ⌊(M:ℝ)^a⌋₊
  have hfull (y : ℕ → ℕ) : d'*M ≤ ((covered M k y).card : ℝ) := by
    refine (hM y).trans (Nat.cast_le.mpr (card_le_card ?_))
    intro i hi
    obtain ⟨hi',q,hq,he⟩ := mem_filter.mp hi
    obtain ⟨⟨hlo,hhi⟩,hpr⟩ := (mem_band ..).mp hq
    have hm' : 1 ≤ (M:ℝ) := by exact_mod_cast hm
    have hu : (q:ℝ) ≤ M := by
      simpa only [Real.rpow_one] using hhi.trans (Real.rpow_le_rpow_of_exponent_le hm' hb)
    exact mem_filter.mpr ⟨hi', q, mem_filter.mpr ⟨mem_Ioc.mpr
      ⟨(Nat.floor_lt (by positivity : 0 ≤ (M:ℝ)^a)).mpr hlo,Nat.cast_le.mp hu⟩,hpr⟩, he⟩
  refine le_trans ?_ (complete hfull p z)
  refine mul_le_mul_of_nonneg_right (sub_le_sub_left ?_ 1) (Nat.cast_nonneg _)
  refine (mul_le_mul_of_nonneg_left (hp S hs hsm p hl) (sub_pos.mpr h₁).le).trans_eq ?_
  rw [← mul_assoc,hC]
  ring

/-- Incluso si b = 1, cubrir arbitrariamente una fila no puede forzar
    una densidad mínima superior a 1-a. -/
theorem density_le {a b : ℝ} (ha : 0 < a) (ha1 : a ≤ 1) (hb : b ≤ 1) :
    density a b ≤ 1-a := by
  by_contra! h
  obtain ⟨d,hd,h'⟩ := exists_between (lt_min (sub_lt_self 1 ha) h)
  obtain ⟨hd1,hd'⟩ := lt_min_iff.mp h'
  obtain ⟨M,hm,hM⟩ := ((eventually_gt_atTop (1:ℕ)).and (completed ha hb hd1 hd')).exists
  have hm' : 1 < (M:ℝ) := by exact_mod_cast hm
  have hl := Real.log_pos hm'
  have hu := hM _ hl le_rfl M (mul_le_of_le_one_left hl.le ha1) (fun _ => 0)
  have he : mods M M = ∅ := by simp [mods]
  rw [div_self hl.ne',mul_one] at hu
  simp [covered,he] at hu
  have hd0 := sub_pos.mpr ((div_lt_one ha).mpr (show 1-d < a by linarith only [hd]))
  exact (mul_pos hd0 (zero_lt_one.trans hm')).not_ge hu

#print axioms product_bound
#print axioms completed
#print axioms density_le
end Erdos688.RowFraction
