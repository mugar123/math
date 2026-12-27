import Rows

/-!
# Erdős 688 · Ternas de primos distintas

La terna se representa por el conjunto de sus tres primos, sin orden ni
posición. Su menor primo determina la fila. Dos posiciones distintas no
pueden compartir tres primos admisibles, así que la posición también es única.
-/

namespace Erdos688.Rows

open PrimeBridge Peak Filter Finset

noncomputable def atRow (n : ℕ) (a : ℕ → ℕ) (p m : ℕ) : Finset (Finset ℕ) :=
  ((followers n a p m).powersetCard 2).image (insert p)

noncomputable def atPosition (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :=
  (smallPrimes n).toFinset.biUnion fun p => atRow n a p m

noncomputable def eligibleTriples (n : ℕ) (a : ℕ → ℕ) :=
  (List.range' 1 n).toFinset.biUnion (atPosition n a)

/-- Pertenecer a la fila da el primo menor y los tres aciertos. -/
theorem row_properties {n p m : ℕ} {a : ℕ → ℕ} {U : Finset ℕ} (h : U ∈ atRow n a p m) :
    U.card = 3 ∧ p ∈ U ∧ (∀ r ∈ U, p ≤ r) ∧
      ∀ r ∈ U, Admissible n r ∧ a r % r = m % r := by
  obtain ⟨B,hB,rfl⟩ := mem_image.mp h
  obtain ⟨hs,hc⟩ := mem_powersetCard.mp hB
  have ha (r : ℕ) (hr : r ∈ B) := (mem_followers n a p m r).mp (hs hr)
  have hp : p ∉ B := fun hpb => (ha p hpb).2.2.1.false
  have hne : B.Nonempty := card_pos.mp (by omega)
  obtain ⟨q,hq⟩ := hne
  refine ⟨by rw [card_insert_of_notMem hp, hc], mem_insert_self _ _, ?_, ?_⟩
  · intro r hr
    rcases mem_insert.mp hr with rfl | hr
    · exact le_rfl
    · exact (ha r hr).2.2.1.le
  · intro r hr
    rcases mem_insert.mp hr with rfl | hr
    · exact ((mem_smallHits n a _ _).mp (ha q hq).1).1
    · exact (mem_hits n a m r).mp (ha r hr).2.1

theorem atRow_card (n : ℕ) (a : ℕ → ℕ) (p m : ℕ) :
    (atRow n a p m).card = (w n a p m).choose 2 := by
  have h (B : Finset ℕ) (hB : B ∈ (followers n a p m).powersetCard 2) : p ∉ B := by
    intro hp
    exact ((mem_followers n a p m p).mp ((mem_powersetCard.mp hB).1 hp)).2.2.1.false
  unfold atRow
  rw [card_image_of_injOn, card_powersetCard]
  · rfl
  · intro A hA B hB he
    simpa only [erase_insert (h A hA), erase_insert (h B hB)] using
      congrArg (fun S : Finset ℕ => S.erase p) he

theorem atPosition_card (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :
    (atPosition n a m).card =
      ∑ p ∈ (smallPrimes n).toFinset, (w n a p m).choose 2 := by
  rw [atPosition, card_biUnion]
  · exact sum_congr rfl fun p _ => atRow_card n a p m
  · intro p _ q _ hne
    apply Finset.disjoint_left.mpr
    intro U hp hq
    obtain ⟨_,hpu,hp',_⟩ := row_properties hp
    obtain ⟨_,hqu,hq',_⟩ := row_properties hq
    exact hne (le_antisymm (hp' q hqu) (hq' p hpu))

theorem position_unique {n m k : ℕ} {a : ℕ → ℕ} {U : Finset ℕ}
    (hm : m ≤ n) (hk : k ≤ n)
    (hu : U ∈ atPosition n a m) (hv : U ∈ atPosition n a k) : m = k := by
  obtain ⟨p,_,hp⟩ := mem_biUnion.mp hu
  obtain ⟨q,_,hq⟩ := mem_biUnion.mp hv
  obtain ⟨hc,_,_,hp'⟩ := row_properties hp
  obtain ⟨_,_,_,hq'⟩ := row_properties hq
  by_contra hne
  have h : U.card ≤ 2 := Centers.one_center hk hm hne fun r hr =>
    ⟨(hp' r hr).1, (hq' r hr).2.symm.trans (hp' r hr).2⟩
  omega

theorem eligibleTriples_card (n : ℕ) (a : ℕ → ℕ) :
    (eligibleTriples n a).card = wedges n a := by
  rw [eligibleTriples, card_biUnion]
  · exact sum_congr rfl fun m _ => atPosition_card n a m
  · intro m hm k hk hne
    apply Finset.disjoint_left.mpr
    intro U hu hv
    have hm' := List.mem_range'_1.mp (List.mem_toFinset.mp hm)
    have hk' := List.mem_range'_1.mp (List.mem_toFinset.mp hk)
    exact hne (position_unique (by omega) (by omega) hu hv)

theorem eventually_distinct_triples :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, Covers n a →
      1754*n ≤ 10000 * (eligibleTriples n a).card := by
  filter_upwards [eventually_wedges] with n h a hc
  rw [eligibleTriples_card]
  exact h a hc

#print axioms row_properties
#print axioms atRow_card
#print axioms atPosition_card
#print axioms position_unique
#print axioms eligibleTriples_card
#print axioms eventually_distinct_triples

end Erdos688.Rows
