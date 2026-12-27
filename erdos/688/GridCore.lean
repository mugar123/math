import GridBudget

/-!
# Un núcleo con masa lineal de incidencias

Cada punto de cada cuadrícula conserva la misma pareja y vuelve a
estar en el núcleo. El límite de columnas usa todos los primos, sin
suponer que los grandes se hayan elegido de forma independiente.
-/
open Filter Topology
namespace Erdos688.Grid
open Finset Energy Window PrimeBridge Bands Stair Eight Sync Peak Return

def Network (n : ℕ) (a : ℕ → ℕ) (E Z : Finset ℕ) (A B : ℕ)
    (R : Pair → ℕ) (I : Family) : Prop :=
  (∀ e, I e ⊆ fibre n a E Z e) ∧
  (∀ e, I e = kept (period e) A (R e) B (I e)) ∧
  (∀ x ∈ interval n, (col (pool n a) I x).Nonempty → fee n a x < (col (pool n a) I x).card) ∧
  21*n ≤ 1000000*(∑ e ∈ pool n a, (I e).card)

theorem network (K : ℕ) : ∃ A B : ℕ, 0 < A ∧ 0 < B ∧
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (E Z : Finset ℕ) (R : Pair → ℕ),
      50000*(holes n a).length ≤ n → weight E ≤ 1/5000 →
      Z ⊆ interval n → Z.card*Z.card ≤ K*K*n → Scale n B a R →
      ∃ I : Family, Network n a E Z A B R I := by
  obtain ⟨A,ha⟩ := block_exists 5000000 (by decide)
  obtain ⟨B,hb⟩ := block_exists (A*5000000) (Nat.mul_pos ha.1 (by decide))
  refine ⟨A,B,ha.1,hb.1,?_⟩
  filter_upwards [eventually_gt_atTop (1:ℕ),few_pairs A,pool_length,paid_mass K] with
    n hn hp hl hm a E Z R hu he hz hs hr
  obtain ⟨I,hi,hc,hw⟩ := grid_peel (n:=n) (a:=a) (A:=A) (B:=B) E Z R
  refine ⟨active (rule A B R) I,fun e => (kept_sub ..).trans (hi e),
    fun e => kept_closed ..,hw,?_⟩
  have ht := grid_cost hn ha hb (hp a) (hl a) hr hi
  have := hm a E Z hu he hz hs I hi hc
  omega

def long (n A B T : ℕ) := distant n B ((T+3)*A)

theorem long_scale (A B T : ℕ) : ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ),
    Scale n B a (long n A B T) := by
  classical
  filter_upwards [both_scale B ((T+3)*A)] with n h a
  exact h a _ (mem_insert_of_mem (mem_singleton_self _))

theorem long_network (K : ℕ) : ∃ A B : ℕ, 0 < A ∧ 0 < B ∧
    ∀ T : ℕ, ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (E Z : Finset ℕ),
      50000*(holes n a).length ≤ n → weight E ≤ 1/5000 →
      Z ⊆ interval n → Z.card*Z.card ≤ K*K*n →
      ∃ I : Family, Network n a E Z A B (long n A B T) I := by
  obtain ⟨A,B,ha,hb,h⟩ := network K
  refine ⟨A,B,ha,hb,fun T => ?_⟩
  filter_upwards [h,long_scale A B T] with n hh hr a E Z hu he hz hs
  exact hh a E Z _ hu he hz hs (hr a)

#print axioms network
#print axioms long_scale
#print axioms long_network
end Erdos688.Grid
