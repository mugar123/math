import TenMass

/-!
# Diez primos distintos con al menos cuatro a cada lado de un corte común

El par de máximos permite recuperar la esquina. La imposibilidad de
repetir tres primos en dos posiciones asegura la inyectividad global.
-/

open Filter
namespace Erdos688.Ten
open Finset Energy Window PrimeBridge Bands Peak

abbrev GroupPair := Finset ℕ × Finset ℕ

noncomputable def groups (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :=
  ((incident (lower n) a m).powerset ×ˢ (incident (upper n) a m).powerset).filter
    (fun g => 4 ≤ g.1.card ∧ 4 ≤ g.2.card ∧ g.1.card+g.2.card = 10 ∧
      ∀ p ∈ g.1, ∀ q ∈ g.2, p*q ≤ n)

def tips (g : GroupPair) := (g.1.sup id,g.2.sup id)

theorem mem_groups {n m : ℕ} {a : ℕ → ℕ} {g : GroupPair} :
    g ∈ groups n a m ↔
      g.1 ⊆ incident (lower n) a m ∧ g.2 ⊆ incident (upper n) a m ∧
      4 ≤ g.1.card ∧ 4 ≤ g.2.card ∧ g.1.card+g.2.card = 10 ∧
      ∀ p ∈ g.1, ∀ q ∈ g.2, p*q ≤ n := by
  simp only [groups,mem_filter,mem_product,mem_powerset,and_assoc]

theorem choose_with_tip {A : Finset ℕ} {p k : ℕ} (hp : p ∈ A)
    (hk : 1 ≤ k) (hle : k ≤ rank A p) :
    ∃ U ⊆ A, U.card = k ∧ U.sup id = p := by
  have hs : {p} ⊆ A.filter (fun t => t ≤ p) :=
    singleton_subset_iff.mpr (mem_filter.mpr ⟨hp,le_rfl⟩)
  obtain ⟨U,hu,hv,he⟩ := exists_subsuperset_card_eq hs (by simpa using hk) hle
  refine ⟨U,hv.trans (filter_subset _ _),he,le_antisymm ?_ ?_⟩
  · exact Finset.sup_le (fun _ hx => (mem_filter.mp (hv hx)).2)
  · exact le_sup (f:=id) (singleton_subset_iff.mp hu)

theorem tips_cover (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :
    points n a m ⊆ (groups n a m).image tips := by
  rintro ⟨p,q⟩ hpq
  obtain ⟨h,hh,hp⟩ := mem_filter.mp hpq
  obtain ⟨hl,hr⟩ := mem_product.mp h
  let i := rank (incident (lower n) a m) p
  let j := rank (incident (upper n) a m) q
  change good i j at hh
  unfold good at hh
  let k := max 4 (10-j)
  have hc : 4 ≤ k ∧ k ≤ i ∧ 4 ≤ 10-k ∧ 10-k ≤ j ∧ k+(10-k) = 10 := by
    unfold k
    omega
  obtain ⟨L,hL,hk,hp'⟩ := choose_with_tip hl
    (k:=k) (by omega) (show k ≤ i from hc.2.1)
  obtain ⟨R,hR,ht,hq'⟩ := choose_with_tip hr
    (k:=10-k) (by omega) (show 10-k ≤ j from hc.2.2.2.1)
  refine mem_image.mpr ⟨(L,R),mem_groups.mpr ⟨hL,hR,?_,?_,?_,?_⟩,?_⟩
  · exact hk.symm ▸ hc.1
  · exact ht.symm ▸ hc.2.2.1
  · exact (congrArg₂ Nat.add hk ht).trans hc.2.2.2.2
  · intro r hs t hv
    have hu : r ≤ p := (le_sup (f:=id) hs).trans_eq hp'
    have hw : t ≤ q := (le_sup (f:=id) hv).trans_eq hq'
    exact (Nat.mul_le_mul hu hw).trans hp
  · simp only [tips,hp',hq']

theorem points_le_groups (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :
    (points n a m).card ≤ (groups n a m).card :=
  (card_le_card (tips_cover n a m)).trans card_image_le

theorem lower_prime {n p : ℕ} (hn : 1 < n) (hp : p ∈ lower n) :
    Admissible n p := by
  apply (mem_primes ..).mp
  apply List.mem_toFinset.mp
  rw [primes_eq_band n hn]
  obtain ⟨⟨hl,hu⟩,hp'⟩ := (mem_band ..).mp hp
  exact (mem_band ..).mpr ⟨⟨hl,hu.trans (Real.rpow_le_rpow_of_exponent_le
    (by exact_mod_cast hn.le) (by norm_num))⟩,hp'⟩

theorem groups_disjoint {n x y : ℕ} (hn : 1 < n) (a : ℕ → ℕ)
    (hx : x ≤ n) (hy : y ≤ n) (hne : x ≠ y) : Disjoint (groups n a x) (groups n a y) := by
  refine Finset.disjoint_left.mpr fun g hg hh => ?_
  have h := mem_groups.mp hg
  have h' := mem_groups.mp hh
  have hcard : g.1.card ≤ 2 := by
    apply Centers.one_center hy hx hne
    intro p hp
    obtain ⟨h₁,h₂⟩ := mem_filter.mp (h.1 hp)
    obtain ⟨_,h₃⟩ := mem_filter.mp (h'.1 hp)
    exact ⟨lower_prime hn h₁,h₃.symm.trans h₂⟩
  exact (show ¬4 ≤ 2 by decide) (h.2.2.1.trans hcard)

noncomputable def collections (n : ℕ) (a : ℕ → ℕ) (Z : Finset ℕ) :=
  (interval n \ Z).biUnion (groups n a)

theorem collection_size {n : ℕ} (hn : 1 < n) (a : ℕ → ℕ) (Z : Finset ℕ) :
    (∑ m ∈ interval n \ Z, (points n a m).card) ≤ (collections n a Z).card := by
  have h : ∀ i ∈ interval n \ Z, i ≤ n := by
    intro i hi
    have := List.mem_range'_1.mp (List.mem_toFinset.mp (mem_sdiff.mp hi).1)
    omega
  have hd : Set.PairwiseDisjoint (↑(interval n \ Z)) (groups n a) :=
    fun _ hx _ hy hne => groups_disjoint hn a (h _ hx) (h _ hy) hne
  rw [collections,card_biUnion hd]
  exact sum_le_sum fun m _ => points_le_groups n a m

/-- El corte 89/200 se fija antes de conocer n, los residuos o las excepciones. -/
theorem eventual_groups (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (Z : Finset ℕ), (∀ m ∈ Z, m ≤ n) →
      Z.card*Z.card ≤ K*K*n → 50000*(holes n a).length ≤ n →
      n ≤ 16000*(collections n a Z).card := by
  filter_upwards [eventually_gt_atTop (1:ℕ),eventual_corners K] with n hn hh a Z hz hsize hholes
  exact (hh a Z hz hsize hholes).trans (Nat.mul_le_mul_left _ (collection_size hn a Z))

noncomputable def sites (n : ℕ) (a : ℕ → ℕ) :=
  (interval n).filter (fun m => 0 < (groups n a m).card)

theorem eventual_sites (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, 50000*(holes n a).length ≤ n →
      K*K*n < (sites n a).card*(sites n a).card := by
  filter_upwards [eventually_gt_atTop (1:ℕ),eventual_corners K] with n hn hh a hholes
  by_contra! h
  have hs : ∀ m ∈ sites n a, m ≤ n := by
    intro m hm
    have := List.mem_range'_1.mp (List.mem_toFinset.mp (mem_filter.mp hm).1)
    omega
  have he : ∑ m ∈ interval n \ sites n a, (points n a m).card = 0 := by
    refine sum_eq_zero fun m hm => ?_
    obtain ⟨h₁,h₂⟩ := mem_sdiff.mp hm
    have hj : ¬ 0 < (groups n a m).card := fun hp => h₂ (mem_filter.mpr ⟨h₁,hp⟩)
    have hc := points_le_groups n a m
    omega
  have h' := hh a (sites n a) hs h hholes
  rw [he] at h'
  omega

#print axioms mem_groups
#print axioms choose_with_tip
#print axioms tips_cover
#print axioms points_le_groups
#print axioms lower_prime
#print axioms groups_disjoint
#print axioms collection_size
#print axioms eventual_groups
#print axioms eventual_sites
end Erdos688.Ten
