import EightCost

/-!
# Ocho primos pequeños después de prohibir etiquetas y posiciones

La masa de las etiquetas y el tamaño de las posiciones excepcionales
se pueden elegir una vez conocidas todas las clases.
-/
open Filter Topology
namespace Erdos688.Eight
open Finset Energy Window PrimeBridge Bands Stair Sync Peak

theorem sum_after {n : ℕ} (a : ℕ → ℕ) (E Z : Finset ℕ) (hn : 1 < n)
    (h : ∀ m ∈ interval n \ Z, (labels n a m \ E).card ≤ 7) :
    pairCount n a + jointCount n a (stair (1/2) n 128) ≤
      (∑ m ∈ Z, (links n a m).card) + 7*Rows.redundancy n a + ∑ m ∈ interval n, bill n a E m := by
  let f := fun m => (links n a m).card
  let r := fun m => total (primes n) a m - 1
  have hw : (∑ m ∈ interval n \ Z, f m) ≤ ∑ m ∈ interval n \ Z, (7*r m + bill n a E m) := by
    refine sum_le_sum fun m hm => ?_
    exact (links_split a E m hn).trans (Nat.add_le_add_right (Nat.mul_le_mul_right _ (h m hm)) _)
  have he := hw.trans (sum_le_sum_of_subset (sdiff_subset (s:=interval n) (t:=Z)))
  have hz : (∑ m ∈ interval n ∩ Z, f m) ≤ ∑ m ∈ Z, f m := sum_le_sum_of_subset inter_subset_right
  rw [sum_add_distrib,← mul_sum] at he
  rw [← links_sum a hn,← sum_inter_add_sum_sdiff (interval n) Z,add_assoc]
  exact Nat.add_le_add hz he

theorem robust_eight (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (E Z : Finset ℕ),
      50000*(holes n a).length ≤ n → weight E ≤ 1/5000 →
      Z ⊆ interval n → Z.card*Z.card ≤ K*K*n →
      ∃ m ∈ interval n \ Z, 8 ≤ (labels n a m \ E).card := by
  filter_upwards [eventually_gt_atTop (1:ℕ),FewColors.eventually_pairCount_precise,
    half_joint,Color.eventually_capacity_precise,eventual_weighted_error K 1000000 1 1,
    bill_small] with n hn hp hj hc hw hb a E Z hu he hz hs
  by_contra! h
  have ht := sum_after a E Z hn (fun m hm => Nat.le_of_lt_succ (h m hm))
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

noncomputable def frequent (n : ℕ) (a : ℕ → ℕ) (E : Finset ℕ) :=
  (interval n).filter fun m => 8 ≤ (labels n a m \ E).card

theorem abundant_eight (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (E : Finset ℕ),
      50000*(holes n a).length ≤ n → weight E ≤ 1/5000 →
      K*K*n < (frequent n a E).card*(frequent n a E).card := by
  filter_upwards [robust_eight K] with n h a E hu he
  by_contra! hx
  obtain ⟨m,hm,hl⟩ := h a E _ hu he (filter_subset _ _) hx
  obtain ⟨hi,hz⟩ := mem_sdiff.mp hm
  exact hz (mem_filter.mpr ⟨hi,hl⟩)

#print axioms sum_after
#print axioms robust_eight
#print axioms abundant_eight
end Erdos688.Eight
