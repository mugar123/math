import Rows

/-!
# Erdős 688 · Redundancia forzada por una familia de primos

Para la multiplicidad j del conjunto S se cuentan los pares ordenados y
las ternas ordenadas. Dos puntos distintos no pueden repetir una terna.
La desigualdad de Cauchy, repitiendo cada punto (j−1)₊ veces, transfiere
una cota inferior de pares a la redundancia de todas las clases.
-/

namespace Erdos688.Redundancy

open PrimeBridge Energy Finset

def T (n : ℕ) (S : Finset ℕ) (a : ℕ → ℕ) :=
  ∑ m ∈ (List.range' 1 n).toFinset, pairs (degree S a m)

theorem triple_count {n : ℕ} {S : Finset ℕ} (a : ℕ → ℕ)
    (hs : ∀ p ∈ S, Admissible n p) :
    (∑ m ∈ (List.range' 1 n).toFinset, (degree S a m).choose 3) ≤ S.card.choose 3 := by
  let I := (List.range' 1 n).toFinset
  let A := fun m : ℕ => S.filter (fun p => a p % p = m % p)
  let U := fun m : ℕ => (A m).powersetCard 3
  have hi {m : ℕ} (hm : m ∈ I) : m ≤ n := by
    have := List.mem_range'_1.mp (List.mem_toFinset.mp hm)
    omega
  have hd : (I : Set ℕ).PairwiseDisjoint U := by
    intro m hm k hk hne
    apply Finset.disjoint_left.mpr
    intro B h₁ h₂
    obtain ⟨hb₁,hc⟩ := mem_powersetCard.mp h₁
    obtain ⟨hb₂,_⟩ := mem_powersetCard.mp h₂
    have h : B.card ≤ 2 := by
      apply Centers.one_center (hi hk) (hi hm) hne
      intro p hp
      obtain ⟨hps,hpm⟩ := mem_filter.mp (hb₁ hp)
      have hpk := (mem_filter.mp (hb₂ hp)).2
      exact ⟨hs p hps, hpk.symm.trans hpm⟩
    omega
  have hsub : I.biUnion U ⊆ S.powersetCard 3 := by
    intro B hB
    obtain ⟨m,_,h⟩ := mem_biUnion.mp hB
    exact powersetCard_mono (filter_subset _ _) h
  have hc := card_le_card hsub
  rw [card_biUnion hd] at hc
  simpa only [I, U, A, degree, card_powersetCard] using hc

private theorem desc_three (x : ℕ) :
    pairs x * (x-2) = (3:ℕ).factorial * x.choose 3 := by
  rw [← Nat.descFactorial_eq_factorial_mul_choose, Nat.descFactorial_succ,
    Nat.descFactorial_succ, Nat.descFactorial_succ, Nat.descFactorial_zero,
    Nat.sub_zero, pairs]
  ring

theorem triple_moment {n : ℕ} {S : Finset ℕ} (a : ℕ → ℕ)
    (hs : ∀ p ∈ S, Admissible n p) :
    (∑ m ∈ (List.range' 1 n).toFinset,
      pairs (degree S a m) * (degree S a m - 2)) ≤ S.card^3 := by
  simp only [desc_three, ← mul_sum]
  refine (Nat.mul_le_mul_left _ (triple_count a hs)).trans ?_
  rw [← Nat.descFactorial_eq_factorial_mul_choose]
  exact Nat.descFactorial_le_pow _ _

theorem cs_repeated (I : Finset ℕ) (j : ℕ → ℕ) :
    (∑ m ∈ I, pairs (j m))^2 ≤
      (∑ m ∈ I, (j m-1)) * (∑ m ∈ I, (j m-1)*(j m)^2) := by
  let B := I.sigma fun m => Finset.range (j m-1)
  have hc := sq_sum_le_card_mul_sum_sq (s := B) (f := fun x => j x.1)
  simp only [B, sum_sigma, sum_const, smul_eq_mul, card_sigma, card_range, Nat.cast_id] at hc
  rw [sum_congr rfl (fun m _ => show (j m-1)*j m = pairs (j m) from Nat.mul_comm _ _)] at hc
  exact hc

theorem second_identity (x : ℕ) :
    (x-1)*x^2 = pairs x * (x-2) + 2*pairs x := by
  by_cases hx : x < 2
  · interval_cases x <;> decide
  obtain ⟨k,hk⟩ := Nat.exists_eq_add_of_le (Nat.le_of_not_gt hx)
  rw [hk, pairs, Nat.add_sub_cancel_left]
  ring

theorem T_sq_le {n : ℕ} {S : Finset ℕ} (a : ℕ → ℕ) (hs : ∀ p ∈ S, Admissible n p) :
    (T n S a)^2 ≤ Rows.redundancy n a * (S.card^3 + 2*T n S a) := by
  refine (cs_repeated (List.range' 1 n).toFinset (degree S a)).trans (Nat.mul_le_mul ?_ ?_)
  · unfold Rows.redundancy
    apply sum_le_sum
    intro m _
    apply Nat.sub_le_sub_right
    rw [total, ← List.toFinset_card_of_nodup (hits_nodup n a m)]
    apply card_le_card
    intro p hp
    obtain ⟨hp',he⟩ := mem_filter.mp hp
    exact List.mem_toFinset.mpr ((mem_hits n a m p).mpr ⟨hs p hp',he⟩)
  · simp only [second_identity, sum_add_distrib, ← mul_sum]
    exact Nat.add_le_add_right (triple_moment a hs) _

theorem T_eq_jointCount (n : ℕ) (S : Finset ℕ) (a : ℕ → ℕ) :
    T n S a = jointCount n a (offDiag S.toList) := by
  rw [T, List.sum_toFinset _ (List.nodup_range' 1), jointCount]
  apply congrArg List.sum
  apply List.map_congr_left
  intro m _
  have he := degree_hits a m S.nodup_toList
  rw [toList_toFinset] at he
  rw [he, PrimeBridge.offDiag, filter_offDiag_aux]
  exact (offDiag_length _ (List.Nodup.sublist List.filter_sublist S.nodup_toList)).symm

/-- El teorema chino del resto da al menos ⌊n/(4y²)⌋ puntos por par.
    La cota es válida también cuando el conjunto de primos es vacío. -/
theorem T_lower {n y : ℕ} {S : Finset ℕ} (a : ℕ → ℕ)
    (hs : ∀ p ∈ S, Admissible n p) (hy : ∀ p ∈ S, p ≤ 2*y) :
    S.card*(S.card-1)*(n / (4*y^2)) ≤ T n S a := by
  have he (u : ℕ × ℕ) (hu : u ∈ offDiag S.toList) :
      u.1 ∈ S ∧ u.2 ∈ S ∧ u.1 ≠ u.2 := by
    obtain ⟨p,hp,hmap⟩ := List.mem_flatMap.mp hu
    obtain ⟨q,hq,rfl⟩ := List.mem_map.mp hmap
    obtain ⟨hq,hne⟩ := List.mem_filter.mp hq
    exact ⟨mem_toList.mp hp, mem_toList.mp hq, (bne_iff_ne.mp hne).symm⟩
  have hp (u : ℕ × ℕ) (hu : u ∈ offDiag S.toList) : primePair u := by
    obtain ⟨h₁,h₂,hne⟩ := he u hu
    exact ⟨(hs _ h₁).1, (hs _ h₂).1, hne⟩
  rw [T_eq_jointCount]
  refine le_trans ?_ (joint_bounds n a _ hp).1
  have hlen : (offDiag S.toList).length = S.card*(S.card-1) := by
    rw [offDiag_length _ S.nodup_toList, length_toList, pairs]
  rw [← hlen, ← List.sum_replicate_nat, ← List.map_const]
  apply List.sum_le_sum
  intro u hu
  obtain ⟨h₁,h₂,_⟩ := he u hu
  have hu₁ := (hs _ h₁).1.1
  have hu₂ := (hs _ h₂).1.1
  exact Nat.div_le_div_left ((Nat.mul_le_mul (hy _ h₁) (hy _ h₂)).trans (by ring_nf; exact le_rfl))
    (Nat.mul_pos (by omega) (by omega))

#print axioms triple_count
#print axioms triple_moment
#print axioms T_sq_le
#print axioms T_eq_jointCount
#print axioms T_lower

end Erdos688.Redundancy
