import LossTest
import FewColors
import Crowded

/-!
# Pares orientados desde un primo pequeño

Cada par tiene producto a lo sumo n. Se toman las dos orientaciones
entre primos pequeños y una sola en los cruces de la escalera.
-/
open Filter Topology
namespace Erdos688.Eight
open Finset Energy Window PrimeBridge Bands Stair

def labels (n : ℕ) (a : ℕ → ℕ) (m : ℕ) := (smallHits n a m).toFinset

noncomputable def links (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :=
  (labels n a m).offDiag ∪ ((stair (1/2) n 128).filter (pairHit a m)).toFinset

theorem mem_labels {n m p : ℕ} {a : ℕ → ℕ} :
    p ∈ labels n a m ↔ (Admissible n p ∧ a p % p = m % p) ∧ p*p ≤ n := by
  rw [labels,List.mem_toFinset,mem_smallHits]

theorem stair_product {n N : ℕ} {b : ℝ} (hn : 1 < n) {e : ℕ × ℕ} (h : e ∈ stair b n N) :
    e.1*e.2 ≤ n := by
  obtain ⟨i,_,hi⟩ := List.mem_flatMap.mp h
  obtain ⟨p,hp,hm⟩ := List.mem_flatMap.mp hi
  obtain ⟨q,hq,rfl⟩ := List.mem_map.mp hm
  have hp' := ((mem_band ..).mp (mem_toList.mp hp)).1.2
  have hq' := ((mem_band ..).mp (mem_toList.mp hq)).1.2
  have hn' : 1 ≤ (n:ℝ) := by exact_mod_cast hn.le
  have hu := hp'.trans (Real.rpow_le_rpow_of_exponent_le hn' (min_le_right _ _))
  have hl := mul_le_mul hu hq' (Nat.cast_nonneg _) (by positivity)
  rw [← Real.rpow_add (zero_lt_one.trans_le hn'),sub_add_cancel,Real.rpow_one] at hl
  change p*q ≤ n
  exact_mod_cast hl

theorem stair_hit {n m : ℕ} {a : ℕ → ℕ} {e : ℕ × ℕ} (hn : 1 < n)
    (h : e ∈ ((stair (1/2) n 128).filter (pairHit a m)).toFinset) :
    e.1 ∈ labels n a m ∧ e.2 ∈ hits (primes n) a m ∧ e.1 ≠ e.2 ∧
      e.1*e.2 ≤ n ∧ n < e.2*e.2 := by
  obtain ⟨hst,hboth⟩ := List.mem_filter.mp (List.mem_toFinset.mp h)
  obtain ⟨hp,hq,hpl,hql,_⟩ := stair_cut (by norm_num) (le_refl _) (by decide) hn hst
  simp only [pairHit,Bool.and_eq_true,beq_iff_eq] at hboth
  have he (r : ℕ) : (r:ℝ) ≤ (n:ℝ)^((1:ℝ)/2) ↔ r*r ≤ n := by
    rw [← Real.sqrt_eq_rpow,Real.le_sqrt (Nat.cast_nonneg _) (Nat.cast_nonneg _),pow_two]
    exact_mod_cast Iff.rfl
  exact ⟨mem_labels.mpr ⟨⟨hp,hboth.1⟩,(he _).mp hpl⟩,
    (mem_hits ..).mpr ⟨hq,hboth.2⟩,ne_of_lt (Nat.cast_lt.mp (hpl.trans_lt hql)),
    stair_product hn hst,lt_of_not_ge (fun h => hql.not_ge ((he _).mpr h))⟩

theorem link_info {n m : ℕ} {a : ℕ → ℕ} {e : ℕ × ℕ} (hn : 1 < n)
    (h : e ∈ links n a m) : e.1 ∈ labels n a m ∧ e.2 ∈ hits (primes n) a m ∧
      e.1 ≠ e.2 ∧ e.1*e.2 ≤ n := by
  rcases mem_union.mp h with h | h
  · obtain ⟨hp,hq,hne⟩ := mem_offDiag.mp h
    refine ⟨hp,(mem_hits ..).mpr (mem_labels.mp hq).1,hne,?_⟩
    rcases le_total e.1 e.2 with he | he
    · exact (Nat.mul_le_mul_right _ he).trans (mem_labels.mp hq).2
    · exact (Nat.mul_le_mul_left _ he).trans (mem_labels.mp hp).2
  · obtain ⟨hp,hq,hne,hl,_⟩ := stair_hit hn h
    exact ⟨hp,hq,hne,hl⟩

theorem links_card {n : ℕ} (a : ℕ → ℕ) (m : ℕ) (hn : 1 < n) :
    (links n a m).card = pairs (smallHits n a m).length + atPoint (1/2) n 128 a m := by
  have hd : Disjoint (labels n a m).offDiag
      ((stair (1/2) n 128).filter (pairHit a m)).toFinset := by
    refine disjoint_left.mpr fun e he hx => ?_
    exact (stair_hit hn hx).2.2.2.2.not_ge (mem_labels.mp (mem_offDiag.mp he).2.1).2
  have he : (labels n a m).card = (smallHits n a m).length :=
    List.toFinset_card_of_nodup (smallHits_nodup n a m)
  rw [links,card_union_of_disjoint hd,offDiag_card,he,List.toFinset_card_of_nodup
    ((stair_nodup (le_refl _) (by decide) hn).filter _),pairs,Nat.mul_sub,Nat.mul_one]
  rfl

theorem links_sum {n : ℕ} (a : ℕ → ℕ) (hn : 1 < n) :
    ∑ m ∈ interval n, (links n a m).card =
      pairCount n a + jointCount n a (stair (1/2) n 128) := by
  simp only [links_card a _ hn,interval,List.sum_toFinset _ (List.nodup_range' 1)]
  rw [List.sum_map_add]
  rfl

#print axioms mem_labels
#print axioms stair_product
#print axioms stair_hit
#print axioms link_info
#print axioms links_card
#print axioms links_sum
end Erdos688.Eight
