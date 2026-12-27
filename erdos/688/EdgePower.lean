import PassRange
import CutEstimateScale
import SieveSlice
import MobileTrim

/-!
# Separación con exponente 3/e − 1 y coeficiente explícito

Se enlazan las cuatro estimaciones para los mismos tamaños n.
Si el extremo inferior es primo, se excluye al tomar el corte y se
cuenta al bajarlo. No hay hipótesis de cobertura.
-/

open Filter
namespace Erdos688.Edge
open Fractional Bands Gap Finset

theorem cost (n : ℕ) : Pass.Cost n := SieveSlice.cost n

theorem endpoint :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ,
      (n:ℝ)^(2 - 3*Real.exp (-1)) / 80000000000000000 <
        ((holes n (band n (exponent n) 1) a).card:ℝ) := by
  filter_upwards [Mobile.holes_at_endpoint, CutEstimate.numerical_scale] with n he hs a
  have ht := div_lt_div_of_pos_right hs.2 (by norm_num : (0:ℝ) < 20000000000)
  rw [div_div,div_div,mul_comm (((n:ℝ)^(exponent n))^3) (20000000000:ℝ)] at ht
  norm_num at ht
  exact ht.trans (he a)

theorem separation :
    ∀ᶠ n : ℕ in atTop,
      (1/10^20) * (n:ℝ)^(1 - 3*Real.exp (-1)) < exponent n - epsilonFunction n ∧
      ∀ c : ℝ, exponent n - (3/2)*((1/10^20)*(n:ℝ)^(1 - 3*Real.exp (-1))) ≤ c →
        ∀ a : ℕ → ℕ, 40 * (1/10^20) * (n:ℝ)^(2 - 3*Real.exp (-1)) <
          ((holes n (band n c 1) a).card:ℝ) := by
  rw [show 1 - 3*Real.exp (-1) = -(3*Real.exp (-1)-1) by ring,
      show 2 - 3*Real.exp (-1) = 1 - (3*Real.exp (-1)-1) by ring]
  apply Pass.power_scale (by norm_num) Pass.exponent_range.1 Pass.exponent_range.2
    (Eventually.of_forall cost)
  filter_upwards [endpoint] with n he a
  refine lt_of_le_of_lt ?_ (he a)
  rw [show 1 - (3*Real.exp (-1)-1) = 2 - 3*Real.exp (-1) by ring]
  linarith only [Real.rpow_nonneg (Nat.cast_nonneg n) (2 - 3*Real.exp (-1))]

#print axioms cost
#print axioms endpoint
#print axioms separation

end Erdos688.Edge
