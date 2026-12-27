import RampSource
import Rows

/-!
# Presupuesto global de intercambios

Se estiman todos los aciertos y huecos con las clases originales.
La retirada de etiquetas solo afecta a la parte positiva de la cuenta.
-/
open Filter
namespace Erdos688.Ramp
open Finset Grid PrimeBridge Window Bands Sync Peak

theorem overlap_budget :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, 50000*(holes n a).length ≤ n →
      10000*Rows.redundancy n a ≤ 217*n := by
  have hh := tendsto_capacity.eventually_lt_const
    (lt_trans log_capacity_lt (by norm_num : (1021652:ℝ)/1000000 < 102168/100000))
  filter_upwards [eventually_gt_atTop (0:ℕ),hh] with n hn hc a hu
  have hc' := (div_lt_iff₀ (Nat.cast_pos.mpr hn : (0:ℝ) < n)).mp hc
  have h₁ : (Rows.redundancy n a:ℝ) + n ≤ (capacity n:ℝ) + (holes n a).length := by
    exact_mod_cast Rows.redundancy_le n a
  have h₂ : 50000*((holes n a).length:ℝ) ≤ n := by exact_mod_cast hu
  have h : 10000*(Rows.redundancy n a:ℝ) ≤ 217*(n:ℝ) := by linarith only [hc',h₁,h₂]
  exact_mod_cast h

theorem moved_lower {n : ℕ} (hn : 1 < n) {a : ℕ → ℕ} {E : Finset ℕ}
    {σ : Switchboard} (hc : Coherent (eligible n E) (family n a) σ) :
    (∑ x ∈ interval n, (col (eligible n E) (family n a) x).card) ≤
    (switches (interval n) (eligible n E) (family n a) σ).card + 3*Rows.redundancy n a := by
  rw [switches,card_sigma,Rows.redundancy,interval, mul_sum,
    ← sum_add_distrib]
  refine sum_le_sum fun x _ => ?_
  have h := swaps_three (col_hit hn E a x) (hc x)
  rw [List.toFinset_card_of_nodup (hits_nodup n a x)] at h
  exact h

theorem many_swaps :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (E : Finset ℕ) (σ : Switchboard),
    50000*(holes n a).length ≤ n → weight E ≤ 1/5000 →
    Coherent (eligible n E) (family n a) σ →
    n ≤ 2500*(switches (interval n) (eligible n E) (family n a) σ).card := by
  filter_upwards [eventually_gt_atTop (1:ℕ),overlap_budget,enough_columns]
    with n hn hu he a E σ hh hw hc
  have h₁ := hu a hh
  have h₂ := he a E hw
  have h₃ := moved_lower hn hc
  omega

#print axioms overlap_budget
#print axioms moved_lower
#print axioms many_swaps
end Erdos688.Ramp
