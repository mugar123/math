import ReturnMany
import Varnavides
import KatzTao

/-!
# Una diferencia permite a lo sumo dos orientaciones

Un entero positivo de tamaño a lo sumo n no puede tener tres
divisores primos distintos por encima de n^(9/25).
-/
namespace Erdos688.Return
open Finset Energy Window PrimeBridge Bands Stair Eight Sync Peak

theorem point_bounds {n x : ℕ} (h : x ∈ interval n) : 1 ≤ x ∧ x ≤ n := by
  obtain ⟨hl,hu⟩ := List.mem_range'_1.mp (List.mem_toFinset.mp h)
  omega

theorem step_bound {n : ℕ} {S : Finset ℕ} (hs : S ⊆ interval n) {t : ℕ}
    (ht : t ∈ AP.steps S) : 0 < t ∧ t ≤ n := by
  obtain ⟨h,x,_,hx,_⟩ := (AP.mem_steps S t).mp ht
  have := point_bounds (hs hx)
  omega

theorem two_orders {n t : ℕ} (a : ℕ → ℕ) (hn : 1 < n) (ht : 0 < t) (hu : t ≤ n) :
    ((pool n a).filter fun e => period e ∣ t).card ≤ 2 := by
  let S := (primes n).toFinset.filter fun p => p ∣ t
  have hc : S.card ≤ 2 := by
    apply Centers.one_center (Nat.zero_le n) hu ht.ne'
    intro p hp
    obtain ⟨hp',hpt⟩ := mem_filter.mp hp
    exact ⟨(mem_primes ..).mp (List.mem_toFinset.mp hp'),
      (Nat.zero_mod p).trans (Nat.mod_eq_zero_of_dvd hpt).symm⟩
  have hs : ((pool n a).filter fun e => period e ∣ t) ⊆ S.offDiag := by
    intro e he
    obtain ⟨he,hdiv⟩ := mem_filter.mp he
    obtain ⟨x,_,hx⟩ := mem_biUnion.mp he
    obtain ⟨hp,hq,hnq,_⟩ := link_info hn hx
    refine mem_offDiag.mpr ⟨mem_filter.mpr ⟨?_,dvd_trans (dvd_mul_right _ _) hdiv⟩,
      mem_filter.mpr ⟨?_,dvd_trans (dvd_mul_left _ _) hdiv⟩,hnq⟩
    · exact List.mem_toFinset.mpr ((mem_primes ..).mpr (mem_labels.mp hp).1.1)
    · exact List.mem_toFinset.mpr ((mem_primes ..).mpr ((mem_hits ..).mp hq).1)
  refine (card_le_card hs).trans ?_
  rw [offDiag_card,← Nat.mul_sub_one]
  exact (Nat.mul_le_mul hc (show S.card - 1 ≤ 1 by omega)).trans (by decide)

theorem charges {n : ℕ} (a : ℕ → ℕ) (hn : 1 < n) {S : Finset ℕ} (hs : S ⊆ interval n) :
    (∑ e ∈ pool n a, ((AP.steps S).filter fun t => period e ∣ t).card) ≤
      2*(AP.steps S).card := by
  simp only [card_filter]
  rw [sum_comm]
  calc
    _ ≤ ∑ _t ∈ AP.steps S, 2 := by
      refine sum_le_sum fun t ht => ?_
      rw [← card_filter]
      exact two_orders a hn (step_bound hs ht).1 (step_bound hs ht).2
    _ = _ := by simp [Nat.mul_comm]

#print axioms point_bounds
#print axioms step_bound
#print axioms two_orders
#print axioms charges
end Erdos688.Return
