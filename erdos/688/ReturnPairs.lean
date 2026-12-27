import ReturnScale
import BandProducts

/-!
# El conjunto de parejas que aparecen en la escalera

Cada pareja determina una clase de módulo pq y la suma de las longitudes
redondeadas hacia abajo es a lo sumo n. Hay o(n) parejas distintas.
-/
open Filter Topology
namespace Erdos688.Return
open Finset Energy Window PrimeBridge Bands Stair Eight Sync

noncomputable def pool (n : ℕ) (a : ℕ → ℕ) : Finset (ℕ × ℕ) :=
  (interval n).biUnion (links n a)

def period (e : ℕ × ℕ) : ℕ := e.1*e.2

theorem label_small {n m p : ℕ} {a : ℕ → ℕ} (h : p ∈ labels n a m) :
    p ∈ (smallPrimes n).toFinset := by
  rw [labels,List.mem_toFinset,smallHits_eq,hits] at h
  exact List.mem_toFinset.mpr (List.mem_filter.mp h).1

theorem pool_card (n : ℕ) (a : ℕ → ℕ) :
    (pool n a).card ≤ (smallPrimes n).length * (smallPrimes n).length +
      (stair (1/2) n 128).length := by
  let S := (smallPrimes n).toFinset
  have hh : pool n a ⊆ S ×ˢ S ∪ (stair (1/2) n 128).toFinset := by
    intro e he
    obtain ⟨x,_,hx⟩ := mem_biUnion.mp he
    refine mem_union.mpr ?_
    rcases mem_union.mp hx with ht | ht
    · obtain ⟨hp,hq,_⟩ := mem_offDiag.mp ht
      exact Or.inl (mem_product.mpr ⟨label_small hp,label_small hq⟩)
    · exact Or.inr (List.mem_toFinset.mpr (List.mem_filter.mp (List.mem_toFinset.mp ht)).1)
  have hc := (card_le_card hh).trans (card_union_le _ _)
  rw [card_product, show S.card = (smallPrimes n).length from
    List.toFinset_card_of_nodup (smallPrimes_nodup n)] at hc
  exact hc.trans (Nat.add_le_add_left (List.toFinset_card_le _) _)

theorem few_pairs (C : ℕ) : ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, C*(pool n a).card ≤ n := by
  filter_upwards [eventually_small_product (2*C),eventually_length_upper (1/2) 128
    (by norm_num) (le_refl _) (by decide) (2*C)] with n hs ht a
  have hh := Nat.mul_le_mul_left C (pool_card n a)
  rw [Nat.mul_add,← Nat.mul_assoc] at hh
  rw [Nat.mul_assoc 2, Nat.mul_assoc 2] at hs
  rw [Nat.mul_assoc 2] at ht
  omega

theorem period_info {n : ℕ} {a : ℕ → ℕ} {e : ℕ × ℕ} (hn : 1 < n) (he : e ∈ pool n a) :
    0 < period e ∧ e.1.Coprime e.2 ∧ period e ≤ n := by
  obtain ⟨x,_,hx⟩ := mem_biUnion.mp he
  obtain ⟨hp,hq,hnq,hl⟩ := link_info hn hx
  have h1 := (prime_iff_isPrime _).mpr (mem_labels.mp hp).1.1.1
  have h2 := (prime_iff_isPrime _).mpr ((mem_hits ..).mp hq).1.1
  exact ⟨Nat.mul_pos h1.pos h2.pos,(Nat.coprime_primes h1 h2).mpr hnq,hl⟩

theorem link_class {n x y : ℕ} {a : ℕ → ℕ} {e : ℕ × ℕ} (hn : 1 < n)
    (hx : e ∈ links n a x) (hy : e ∈ links n a y) :
    x % period e = y % period e := by
  obtain ⟨hp,hq,hnq,_⟩ := link_info hn hx
  obtain ⟨hp',hq',_,_⟩ := link_info hn hy
  have h1 := (prime_iff_isPrime _).mpr (mem_labels.mp hp).1.1.1
  have h2 := (prime_iff_isPrime _).mpr ((mem_hits ..).mp hq).1.1
  apply (Nat.modEq_and_modEq_iff_modEq_mul ((Nat.coprime_primes h1 h2).mpr hnq)).mp
  exact ⟨(mem_labels.mp hp).1.2.symm.trans (mem_labels.mp hp').1.2,
    ((mem_hits ..).mp hq).2.symm.trans ((mem_hits ..).mp hq').2⟩

#print axioms label_small
#print axioms pool_card
#print axioms few_pairs
#print axioms period_info
#print axioms link_class
end Erdos688.Return
