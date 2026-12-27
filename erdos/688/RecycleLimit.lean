import RecycleTotals
import RepairLimit
import Mathlib.Analysis.SpecialFunctions.Log.Deriv

/-!
# Transferencia cuantitativa entre exponentes

Si el corte a admite como máximo C n / log n huecos, para n suficientemente
grande se puede cubrir todo al corte b = a r con C < 1/r - 1 + log r.
La hipótesis y la conclusión valen para el mismo entero n.
-/

namespace Erdos688.Repair
open Finset Filter Topology

noncomputable def allowance (r : ℝ) := 1/r - 1 + Real.log r

theorem series_limit {r : ℝ} (hr : 0 < r) (hr' : r < 1) :
    Tendsto (fun K => series K (1-r)) atTop (𝓝 (1-r+r*Real.log r)) := by
  have ha : |1-r| < 1 := by rw [abs_of_pos (sub_pos.mpr hr')]; linarith
  have h := Real.hasSum_pow_div_log_of_abs_lt_one ha
  have h' := (hasSum_nat_add_iff' 1).mpr h
  have ht := ((h.mul_left (1-r)).sub h').tendsto_sum_nat
  simp only [sum_range_one,Nat.cast_zero,zero_add,pow_one,div_one,sub_sub_cancel] at ht
  rw [show (1-r) * (-Real.log r) - (-Real.log r - (1-r)) =
    1-r+r*Real.log r by ring] at ht
  refine ht.congr' ?_
  filter_upwards with K
  unfold series
  refine sum_congr rfl ?_
  intro k _
  simp only [Nat.cast_add,Nat.cast_one,show (k:ℝ)+1+1 = (k:ℝ)+2 by ring,div_eq_mul_inv]
  ring

theorem allowance_mul {r : ℝ} (hr : 0 < r) :
    r * allowance r = 1-r+r*Real.log r := by
  rw [allowance]
  field_simp

theorem allowance_pos {r : ℝ} (hr : 0 < r) (hr' : r < 1) : 0 < allowance r := by
  have ht := Real.log_lt_sub_one_of_pos (inv_pos.mpr hr)
    (show r⁻¹ ≠ 1 by simpa using hr'.ne)
  rw [Real.log_inv] at ht
  rw [allowance,one_div]
  linarith

/-- La holgura es estricta. El entero a partir del cual se obtiene la transferencia
    puede depender de los tres parámetros reales. -/
theorem transfer {a b C : ℝ} (hb : 0 < b) (hba : b < a) (ha : a < 1)
    (hC : C < allowance (b/a)) :
    ∀ᶠ n : ℕ in atTop, Few n a C → Erdos688Prop n b := by
  have ha' := hb.trans hba
  have hr := div_pos hb ha'
  have hr' := (div_lt_one ha').mpr hba
  have h := mul_lt_mul_of_pos_left hC hr
  rw [allowance_mul hr] at h
  obtain ⟨K,hK⟩ := ((series_limit hr hr').eventually_const_lt h).exists
  exact truncate_patch hb hba ha hK

/-- En particular o(n / log n) huecos permiten perder tan poco exponente
    fijo como se desee. -/
theorem small_loss {a : ℝ} (ha : 0 < a) (ha' : a < 1)
    (hh : ∀ C : ℝ, 0 < C → ∀ᶠ n : ℕ in atTop, Few n a C) :
    ∀ b : ℝ, 0 < b → b < a → ∀ᶠ n : ℕ in atTop, Erdos688Prop n b := by
  intro b hb hba
  have hpos := allowance_pos (div_pos hb ha) ((div_lt_one ha).mpr hba)
  exact (hh _ (half_pos hpos)).mp (transfer hb hba ha' (half_lt_self hpos))

theorem lower_sup {a C : ℝ} (ha : 0 < a) (ha' : a < 1) {r : ℝ}
    (hr : 0 < r) (hr' : r < 1) (hC : C < allowance r) :
    ∀ᶠ n : ℕ in atTop, Few n a C → a*r < epsilonFunction n := by
  have hb := mul_pos ha hr
  have hba := mul_lt_of_lt_one_right ha hr'
  have hC' : C < allowance (a*r/a) := by rwa [mul_div_cancel_left₀ _ ha.ne']
  filter_upwards [transfer hb hba ha' hC',eventually_gt_atTop (1:ℕ)] with n h hn
  exact fun hf => admissible_lt_sup hn (h hf)

end Erdos688.Repair

