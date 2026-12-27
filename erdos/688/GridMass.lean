import GridPeel

/-!
# Coste de las columnas eliminadas

Se paga una sola vez por columna, tanto si el recorte de los primos
prohibidos ya dejaba pocas etiquetas como si se ha aplicado la poda.
-/
open Filter Topology
namespace Erdos688.Grid
open Finset Energy Window PrimeBridge Bands Stair Eight Sync Peak Return

noncomputable def fee (n : ℕ) (a : ℕ → ℕ) (x : ℕ) := 7*(total (primes n) a x - 1)

theorem col_count {X : Finset ℕ} {P : Finset Pair} {I : Family} (h : ∀ e ∈ P, I e ⊆ X) :
    (∑ e ∈ P, (I e).card) = ∑ x ∈ X, (col P I x).card := by
  simp only [col,card_filter]
  rw [sum_comm (s:=X)]
  refine sum_congr rfl fun e he => ?_
  rw [← card_filter,filter_mem_eq_inter,inter_eq_right.mpr (h e he)]

theorem col_fibre {n x : ℕ} {a : ℕ → ℕ} {E Z : Finset ℕ} (h : x ∈ sites n a E Z) :
    col (pool n a) (fibre n a E Z) x = available n a E x := by
  ext e
  rw [mem_col,fibre,mem_filter]
  exact ⟨fun he => he.2.2,fun he =>
    ⟨mem_biUnion.mpr ⟨x,site_in h,(mem_filter.mp he).1⟩,h,he⟩⟩

theorem paid_lower {n : ℕ} (a : ℕ → ℕ) (E Z : Finset ℕ) (hn : 1 < n)
    (I : Family) (hc : ∀ x ∈ sites n a E Z, (available n a E x).card ≤
      (col (pool n a) I x).card + fee n a x) :
    pairCount n a + jointCount n a (stair (1/2) n 128) ≤
      (∑ x ∈ Z, (links n a x).card) + 7*Rows.redundancy n a +
      (∑ x ∈ interval n, bill n a E x) +
      (∑ x ∈ sites n a E Z, (col (pool n a) I x).card) := by
  let X := interval n
  let A := sites n a E Z
  let f := fun x => (links n a x).card
  let g := fun x => (col (pool n a) I x).card
  let r := fun x => total (primes n) a x - 1
  have ha : X.filter (· ∈ A) = A := by
    exact filter_mem_eq_inter.trans (inter_eq_right.mpr
      (sdiff_subset.trans (filter_subset _ _)))
  have hh (x : ℕ) (hx : x ∈ X) : f x ≤
      (if x ∈ Z then f x else 0) + 7*r x + bill n a E x + (if x ∈ A then g x else 0) := by
    by_cases hz : x ∈ Z
    · rw [ite_eq_left hz]
      omega
    by_cases h : 8 ≤ (labels n a x \ E).card
    · have hA : x ∈ A := mem_sdiff.mpr ⟨mem_filter.mpr ⟨hx,h⟩,hz⟩
      rw [ite_eq_left hA]
      have h' : f x = bill n a E x + (available n a E x).card := available_split n a E x
      have hi : (available n a E x).card ≤ g x + 7*r x := hc x hA
      omega
    · have hr : f x ≤ 7*r x + bill n a E x :=
        (links_split a E x hn).trans (Nat.add_le_add_right
          (Nat.mul_le_mul_right _ (by omega : (labels n a x \ E).card ≤ 7)) _)
      omega
  have hw := sum_le_sum hh
  rw [sum_add_distrib,sum_add_distrib,sum_add_distrib,← sum_filter,← sum_filter,ha,
    ← mul_sum] at hw
  have hz : (∑ x ∈ X.filter (· ∈ Z), f x) ≤ ∑ x ∈ Z, f x :=
    sum_le_sum_of_subset fun _ h => (mem_filter.mp h).2
  rw [← links_sum a hn]
  exact hw.trans (Nat.add_le_add_right (Nat.add_le_add_right (Nat.add_le_add_right hz _) _) _)

theorem paid_mass (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (E Z : Finset ℕ),
      50000*(holes n a).length ≤ n → weight E ≤ 1/5000 →
      Z ⊆ interval n → Z.card*Z.card ≤ K*K*n →
      ∀ I : Family, (∀ e, I e ⊆ fibre n a E Z e) →
      (∀ x ∈ sites n a E Z, (available n a E x).card ≤
        (col (pool n a) I x).card + fee n a x) →
      22*n ≤ 1000000 * (∑ e ∈ pool n a, (I e).card) := by
  filter_upwards [eventually_gt_atTop (1:ℕ),FewColors.eventually_pairCount_precise,
    half_joint,Color.eventually_capacity_precise,eventual_weighted_error K 1000000 1 1,
    bill_small] with n hn hp hj hc hw hb a E Z hu he hz hs I hi hh
  rw [col_count (X:=sites n a E Z) (fun e _ => (hi e).trans (filter_subset _ _))]
  have ht := paid_lower a E Z hn I hh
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


#print axioms col_count
#print axioms col_fibre
#print axioms paid_lower
#print axioms paid_mass
end Erdos688.Grid
