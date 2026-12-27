import RowTriples

/-!
# Erdős 688 · Orden de los socios de los primos pequeños

Entre los primos pequeños incidentes, el menor tiene como socios todos
los demás. También admite todos los socios grandes de las filas siguientes.
Eliminando el menor sucesivamente se obtiene la corrección por el orden
de las filas a la desigualdad convexa para el número de ternas.
-/

namespace Erdos688.Rows

open Bands PrimeBridge Stair Finset

noncomputable def pointWedges (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :=
  ∑ p ∈ (smallPrimes n).toFinset, (w n a p m).choose 2

theorem pointWedges_sum (n : ℕ) (a : ℕ → ℕ) :
    (∑ m ∈ (List.range' 1 n).toFinset, pointWedges n a m) = wedges n a := rfl

private theorem double_choose (d : ℕ) : 2 * d.choose 2 + d = d*d := by
  induction d with
  | zero => simp
  | succ d ih =>
    rw [Nat.choose_succ_succ d 1, Nat.choose_one_right]
    nlinarith

private theorem tangent (s d h : ℕ) :
    2 * s.choose 2 + 2*s*d + 2*h*d ≤ 2 * (s+d).choose 2 + h*(h+1) := by
  have hu := double_choose s
  have hv := double_choose (s+d)
  rcases le_or_gt d h with hle | hgt
  · obtain ⟨r, hr⟩ := Nat.exists_eq_add_of_le hle
    rw [hr]
    nlinarith
  · obtain ⟨r, hr⟩ := Nat.exists_eq_add_of_le hgt
    rw [hr] at hv ⊢
    nlinarith

private def rank (S : Finset ℕ) (p : ℕ) := (S.filter fun q => p < q).card

private theorem ordered_bound (S : Finset ℕ) (d : ℕ → ℕ) (h : ℕ)
    (hd : ∀ p ∈ S, ∀ q ∈ S, p < q → d q ≤ d p) :
    2 * (∑ p ∈ S, rank S p) = pairs S.card ∧
    2 * (∑ p ∈ S, (rank S p + d p).choose 2) + h*(h+1)*S.card ≥
      2 * S.card.choose 3 + (S.card - 1 + 2*h) * (∑ p ∈ S, d p) := by
  induction S using Finset.induction_on_min with
  | empty => simp [pairs]
  | insert p S hp ih =>
    have hnot : p ∉ S := fun hmem => (hp p hmem).false
    have hr : rank (insert p S) p = S.card := by
      rw [rank, filter_insert, ite_eq_right (lt_irrefl p), filter_true_of_mem hp]
    have hr' (q : ℕ) (hq : q ∈ S) : rank (insert p S) q = rank S q := by
      rw [rank, filter_insert, ite_eq_right (hp q hq).not_gt]
      rfl
    obtain ⟨ha,hb⟩ := ih (fun q hq r hr => hd q (mem_insert_of_mem hq) r (mem_insert_of_mem hr))
    have hu : (∑ q ∈ S, d q) ≤ S.card * d p := by
      simpa only [smul_eq_mul] using sum_le_card_nsmul S d (d p) (fun q hq =>
        hd p (mem_insert_self _ _) q (mem_insert_of_mem hq) (hp q hq))
    rw [sum_insert hnot, sum_insert hnot, sum_insert hnot, card_insert_of_notMem hnot, hr,
      sum_congr rfl hr', sum_congr rfl (fun q hq => congrArg (fun x => (x+d q).choose 2)
        (hr' q hq)), Nat.add_sub_cancel]
    constructor
    · unfold pairs at *
      rw [Nat.add_sub_cancel, Nat.mul_add, ha]
      rcases Nat.eq_zero_or_pos S.card with he | he
      · simp [he]
      · have : S.card - 1 + 1 = S.card := by omega
        nlinarith
    · have ht := tangent S.card (d p) h
      have hd' := Nat.mul_le_mul_right (∑ q ∈ S, d q)
        (show S.card ≤ S.card - 1 + 1 by omega)
      rw [Nat.choose_succ_succ S.card 2]
      nlinarith

noncomputable def largePartners (n : ℕ) (a : ℕ → ℕ) (m p : ℕ) :=
  (followers n a p m).filter fun q => ¬q*q ≤ n

theorem largePartners_antitone {n : ℕ} (a : ℕ → ℕ) (m : ℕ)
    (p : ℕ) (hp : p ∈ smallHits n a m) (r : ℕ) (hpr : p < r) :
    largePartners n a m r ⊆ largePartners n a m p := by
  intro q hq
  obtain ⟨hqr, hb⟩ := mem_filter.mp hq
  obtain ⟨_,hqh,hlt,hsmall | hst⟩ := (mem_followers n a r m q).mp hqr
  · exact (hb hsmall).elim
  obtain ⟨i,hi,hblock⟩ := List.mem_flatMap.mp hst
  obtain ⟨u,hu,hmap⟩ := List.mem_flatMap.mp hblock
  obtain ⟨v,hv,he⟩ := List.mem_map.mp hmap
  obtain ⟨rfl,rfl⟩ := Prod.mk.inj he
  have hpQ : p ∈ Q (1/2) n 128 i := by
    obtain ⟨⟨had,_⟩,_⟩ := (mem_smallHits n a m p).mp hp
    have hc : (n : ℝ) ^ ((9 : ℝ)/25) < (p : ℝ) ↔ n^9 < p^25 := by
      simpa only [Nat.cast_ofNat] using rational_cut_iff n p 9 (k := 25) (by decide)
    have hupper := ((mem_band _ _ _ _).mp (mem_toList.mp hu)).1.2
    exact mem_toList.mpr ((mem_band _ _ _ _).mpr ⟨⟨hc.mpr had.2.1,
      (Nat.cast_le.mpr hpr.le).trans hupper⟩, (prime_iff_isPrime p).mpr had.1⟩)
  refine mem_filter.mpr ⟨(mem_followers n a p m _).mpr
    ⟨hp,hqh,hpr.trans hlt,Or.inr ?_⟩,hb⟩
  exact List.mem_flatMap.mpr ⟨i,hi,List.mem_flatMap.mpr
    ⟨p,hpQ,List.mem_map.mpr ⟨_,hv,rfl⟩⟩⟩

private theorem w_rank {n p m : ℕ} {a : ℕ → ℕ} (hp : p ∈ smallHits n a m) :
    w n a p m = rank (smallHits n a m).toFinset p + (largePartners n a m p).card := by
  have he : (followers n a p m).filter (fun q => q*q ≤ n) =
      (smallHits n a m).toFinset.filter (fun q => p < q) := by
    ext q
    simp only [mem_filter, mem_followers, List.mem_toFinset, smallHits, List.mem_filter,
      decide_eq_true_iff] at hp ⊢
    grind
  unfold w rank largePartners
  rw [← he, card_filter_add_card_filter_not]

/-- Tangente entera en h. El término (j−1)X recoge la contribución
    del orden de los primos en las filas. -/
theorem point_tangent {n : ℕ} (a : ℕ → ℕ) (m h : ℕ) (hn : 1 < n) :
    2 * pointWedges n a m + h*(h+1)*(smallHits n a m).length ≥
      2 * ((smallHits n a m).length).choose 3 +
        ((smallHits n a m).length - 1 + 2*h) * atPoint (1/2) n 128 a m := by
  let S := (smallHits n a m).toFinset
  let d := fun p => (largePartners n a m p).card
  have hs : S ⊆ (smallPrimes n).toFinset := by
    intro p hp
    have h' := List.mem_toFinset.mp hp
    rw [smallHits_eq] at h'
    exact List.mem_toFinset.mpr (List.mem_filter.mp h').1
  have hcard : S.card = (smallHits n a m).length :=
    List.toFinset_card_of_nodup (smallHits_nodup n a m)
  have he (p : ℕ) (hp : p ∈ S) : w n a p m = rank S p + d p :=
    w_rank (List.mem_toFinset.mp hp)
  have hz (p : ℕ) (hp : p ∉ S) : w n a p m = 0 :=
    w_zero (fun h => hp (List.mem_toFinset.mpr h))
  obtain ⟨hr,ht⟩ := ordered_bound S d h (fun p hp r _ hpr =>
    card_le_card (largePartners_antitone a m p (List.mem_toFinset.mp hp) r hpr))
  rw [hcard] at hr ht
  have hw := row_identity a m hn
  rw [← sum_subset hs (fun p _ hp => hz p hp), sum_congr rfl he, sum_add_distrib,
    Nat.mul_add] at hw
  have hd : (∑ p ∈ S, d p) = atPoint (1/2) n 128 a m := by omega
  have he' : pointWedges n a m = ∑ p ∈ S, (rank S p + d p).choose 2 := by
    unfold pointWedges
    rw [← sum_subset hs (fun p _ hp => by simp [hz p hp])]
    exact sum_congr rfl fun p hp => by rw [he p hp]
  rwa [← he', hd] at ht

#print axioms largePartners_antitone
#print axioms pointWedges_sum
#print axioms point_tangent
end Erdos688.Rows
