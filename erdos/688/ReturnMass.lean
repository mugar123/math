import ReturnBudget

/-!
# Pares utilizables en posiciones de grado alto

Se exige que el primer primo esté autorizado y que queden al menos
ocho etiquetas pequeñas autorizadas en cada extremo. Se permiten
huecos y un conjunto de posiciones ya reservado.
-/
open Filter Topology
namespace Erdos688.Return
open Finset Energy Window PrimeBridge Bands Stair Eight Sync Peak

noncomputable def available (n : ℕ) (a : ℕ → ℕ) (E : Finset ℕ) (x : ℕ) :=
  (links n a x).filter fun e => e.1 ∉ E

noncomputable def sites (n : ℕ) (a : ℕ → ℕ) (E Z : Finset ℕ) := frequent n a E \ Z

theorem available_split (n : ℕ) (a : ℕ → ℕ) (E : Finset ℕ) (x : ℕ) :
    (links n a x).card = bill n a E x + (available n a E x).card := by
  unfold bill fan available
  rw [sum_card_fiberwise_eq_card_filter _ _ Prod.fst]
  exact (card_filter_add_card_filter_not (s:=links n a x) (fun e => e.1 ∈ E)).symm

theorem available_lower {n : ℕ} (a : ℕ → ℕ) (E Z : Finset ℕ) (hn : 1 < n) :
    pairCount n a + jointCount n a (stair (1/2) n 128) ≤
      (∑ x ∈ Z, (links n a x).card) + 7*Rows.redundancy n a +
      (∑ x ∈ interval n, bill n a E x) +
      (∑ x ∈ sites n a E Z, (available n a E x).card) := by
  let I := interval n
  let A := sites n a E Z
  let f := fun x => (links n a x).card
  let g := fun x => (available n a E x).card
  let r := fun x => total (primes n) a x - 1
  have ha : I.filter (· ∈ A) = A := by
    exact filter_mem_eq_inter.trans (inter_eq_right.mpr
      (sdiff_subset.trans (filter_subset _ _)))
  have hh (x : ℕ) (hx : x ∈ I) : f x ≤
      (if x ∈ Z then f x else 0) + 7*r x + bill n a E x + (if x ∈ A then g x else 0) := by
    by_cases hz : x ∈ Z
    · rw [ite_eq_left hz]
      omega
    by_cases h : 8 ≤ (labels n a x \ E).card
    · have hA : x ∈ A := mem_sdiff.mpr ⟨mem_filter.mpr ⟨hx,h⟩,hz⟩
      rw [ite_eq_left hA]
      have h' : f x = bill n a E x + g x := available_split n a E x
      omega
    · have hr : f x ≤ 7*r x + bill n a E x :=
        (links_split a E x hn).trans (Nat.add_le_add_right
          (Nat.mul_le_mul_right _ (by omega : (labels n a x \ E).card ≤ 7)) _)
      omega
  have hw := sum_le_sum hh
  rw [sum_add_distrib,sum_add_distrib,sum_add_distrib,← sum_filter,← sum_filter,ha,
    ← mul_sum] at hw
  have hz : (∑ x ∈ I.filter (· ∈ Z), f x) ≤ ∑ x ∈ Z, f x :=
    sum_le_sum_of_subset fun _ h => (mem_filter.mp h).2
  rw [← links_sum a hn]
  exact hw.trans (Nat.add_le_add_right (Nat.add_le_add_right (Nat.add_le_add_right hz _) _) _)

theorem available_mass (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (E Z : Finset ℕ),
      50000*(holes n a).length ≤ n → weight E ≤ 1/5000 →
      Z ⊆ interval n → Z.card*Z.card ≤ K*K*n →
      22*n ≤ 1000000 * (∑ x ∈ sites n a E Z, (available n a E x).card) := by
  filter_upwards [eventually_gt_atTop (1:ℕ),FewColors.eventually_pairCount_precise,
    half_joint,Color.eventually_capacity_precise,eventual_weighted_error K 1000000 1 1,
    bill_small] with n hn hp hj hc hw hb a E Z hu he hz hs
  have ht := available_lower a E Z hn
  have hm (m) (hm : m ∈ Z) : m ≤ n := by
    obtain ⟨_,h⟩ := List.mem_range'_1.mp (List.mem_toFinset.mp (hz hm))
    omega
  have hw' := hw a Z (fun m => (links n a m).card) hm hs
    (fun m => by rw [links_card a m hn,one_mul,one_mul])
  have hb' := hb a E he
  have hp' := hp a
  have hj' := hj a
  have hr := Rows.redundancy_le n a
  omega

#print axioms available_split
#print axioms available_lower
#print axioms available_mass
end Erdos688.Return
