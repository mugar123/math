import ReturnPairs

/-!
# Presupuesto total de las escalas

Se pueden escoger los multiplicadores R conociendo todos los residuos.
Se incluye el caso R = 1 y también R del orden de n/(B pq).
-/
open Filter Topology
namespace Erdos688.Return
open Finset Energy Window PrimeBridge Bands Stair Eight Sync

theorem pool_subset {n : ℕ} (a : ℕ → ℕ) (hn : 1 < n) :
    pool n a ⊆ band n (9/25) (16/25) ×ˢ band n (9/25) (16/25) := by
  intro e he
  obtain ⟨x,_,hx⟩ := mem_biUnion.mp he
  have hp := label_small (link_info hn hx).1
  rw [smallPrimes_eq_band n hn] at hp
  obtain ⟨⟨hl,hu⟩,hp'⟩ := (mem_band ..).mp hp
  have hn' : 1 ≤ (n:ℝ) := by exact_mod_cast hn.le
  exact mem_product.mpr ⟨(mem_band ..).mpr ⟨⟨hl,hu.trans
    (Real.rpow_le_rpow_of_exponent_le hn' (by norm_num))⟩,hp'⟩,(mem_filter.mp (link_mate hn hx)).1⟩

theorem pool_length :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, (∑ e ∈ pool n a, n / period e) ≤ n := by
  filter_upwards [eventually_gt_atTop (1:ℕ),band_budget] with n hn hw a
  let S := band n (9/25) (16/25)
  let f := fun e : ℕ × ℕ => (n:ℝ)*((e.1:ℝ)⁻¹*(e.2:ℝ)⁻¹)
  have he : ∑ e ∈ S ×ˢ S, f e = n*(weight S*weight S) := by
    rw [sum_product]
    simp only [f,weight,mul_sum,sum_mul]
    rw [sum_comm]
  have hs : weight S*weight S ≤ 1 :=
    (mul_self_le_mul_self (weight_nonneg _) hw).trans (by norm_num)
  have hh : ((∑ e ∈ pool n a, n / period e:ℕ):ℝ) ≤ n := by
    rw [Nat.cast_sum]
    calc
      _ ≤ ∑ e ∈ pool n a, f e := by
        refine sum_le_sum fun e _ => ?_
        refine Nat.cast_div_le.trans ?_
        simp [period,f,div_eq_mul_inv,mul_comm]
      _ ≤ ∑ e ∈ S ×ˢ S, f e :=
        sum_le_sum_of_subset_of_nonneg (pool_subset a hn) (fun _ _ _ => by unfold f; positivity)
      _ ≤ n := by rw [he]; exact mul_le_of_le_one_right (Nat.cast_nonneg _) hs
  exact_mod_cast hh

def Scale (n B : ℕ) (a : ℕ → ℕ) (R : ℕ × ℕ → ℕ) : Prop :=
  (∀ e ∈ pool n a, 0 < R e) ∧ (∑ e ∈ pool n a, R e * B) ≤ 2*n

def spread (n B : ℕ) (e : ℕ × ℕ) : ℕ := n / period e / B + 1

theorem scales (B : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, Scale n B a (fun _ => 1) ∧ Scale n B a (spread n B) := by
  filter_upwards [few_pairs B,pool_length] with n hc hl a
  have hp : (∑ _e ∈ pool n a, B) ≤ n := by
    rw [sum_const,smul_eq_mul,mul_comm]
    exact hc a
  refine ⟨⟨fun _ _ => Nat.one_pos, by simp only [one_mul]; omega⟩,
    ⟨fun _ _ => Nat.succ_pos _,?_⟩⟩
  calc
    _ ≤ ∑ e ∈ pool n a, (n/period e + B) := by
      refine sum_le_sum fun e _ => ?_
      rw [spread,add_mul,one_mul]
      exact Nat.add_le_add_right (Nat.div_mul_le_self _ _) _
    _ ≤ 2*n := by rw [sum_add_distrib]; have := hl a; omega

theorem spread_length (n B : ℕ) {e : ℕ × ℕ} (hp : 0 < period e) (hb : 0 < B) :
    n < B * (period e * spread n B e) := by
  rw [spread,Nat.div_div_eq_div_mul,← mul_assoc,mul_comm B]
  exact Nat.lt_mul_div_succ n (Nat.mul_pos hp hb)

#print axioms pool_subset
#print axioms pool_length
#print axioms scales
#print axioms spread_length
end Erdos688.Return
