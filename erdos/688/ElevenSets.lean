import ElevenMass

/-!
# Conjuntos distintos de once primos y las posiciones que los soportan

Hay cuatro primos bajos que cumplen la condición de producto con
todos los elementos del grupo. No se fija un corte separador común.
-/
open Filter
namespace Erdos688.Prefix
open Finset Window Bands Peak

def Pattern (b : ℝ) (n : ℕ) (a : ℕ → ℕ) (Z P : Finset ℕ) : Prop :=
  P.card = 11 ∧ (∃ m ∈ Icc 1 n, m ∉ Z ∧ ∀ p ∈ P, a p % p = m % p) ∧
  (∀ p ∈ P, p.Prime ∧ (n:ℝ)^((9:ℝ)/25) < p ∧ (p:ℝ) ≤ (n:ℝ)^((16:ℝ)/25)) ∧
  ∃ U ⊆ P, U.card = 4 ∧ (P \ U).card = 7 ∧ ∀ p ∈ U,
    (p:ℝ) ≤ (n:ℝ)^b ∧ ∀ q ∈ P, p*q ≤ n

variable (c : Parameters)

theorem found_disjoint {n x y : ℕ} (hn : 1 < n) (a : ℕ → ℕ)
    (hx : x ≤ n) (hy : y ≤ n) (hne : x ≠ y) : Disjoint (found c n a x) (found c n a y) := by
  refine Finset.disjoint_left.mpr fun P hx' hy' => ?_
  have h := mem_groups.mp hx'
  have h' := mem_groups.mp hy'
  let A := Ten.incident (lowBand c n) a x
  have hc : (P ∩ adjacent n A (P.sup id)).card ≤ 2 := by
    apply Centers.one_center hy hx hne
    intro p hp
    obtain ⟨hp',ha⟩ := mem_inter.mp hp
    obtain ⟨hl,he⟩ := mem_filter.mp (mem_filter.mp ha).1
    have hu := (mem_filter.mp (h'.1 hp')).2
    exact ⟨(PrimeBridge.mem_primes ..).mp (List.mem_toFinset.mp
      (band_primes hn (c.stop.trans (by norm_num)) hl)),hu.symm.trans he⟩
  exact (show ¬4 ≤ 2 by decide) (h.2.2.trans hc)

noncomputable def sets (n : ℕ) (a : ℕ → ℕ) (Z : Finset ℕ) :=
  (interval n \ Z).biUnion (found c n a)

theorem count_sets {n : ℕ} (hn : 1 < n) (a : ℕ → ℕ) (Z : Finset ℕ) :
    (sets c n a Z).card = ∑ m ∈ interval n \ Z, (found c n a m).card := by
  have h : ∀ i ∈ interval n \ Z, i ≤ n := by
    intro i hi
    have := List.mem_range'_1.mp (List.mem_toFinset.mp (mem_sdiff.mp hi).1)
    omega
  have hd : Set.PairwiseDisjoint (↑(interval n \ Z)) (found c n a) :=
    fun _ hx _ hy hne => found_disjoint c hn a (h _ hx) (h _ hy) hne
  exact card_biUnion hd

/-- El conjunto de once es el objeto contado. Cuatro de sus primos
son bajos y cada uno tiene producto a lo sumo n con cualquier elemento. -/
theorem eventual_patterns (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (Z : Finset ℕ), (∀ m ∈ Z, m ≤ n) →
      Z.card*Z.card ≤ K*K*n → 50000*(holes n a).length ≤ n →
      ∃ S : Finset (Finset ℕ), n ≤ c.D*S.card ∧ ∀ P ∈ S,
        Pattern c.b n a Z P := by
  filter_upwards [eventually_gt_atTop (1:ℕ),many c K] with n hn hh a Z hz hsize hholes
  refine ⟨sets c n a Z,?_,?_⟩
  · rw [count_sets c hn]
    exact hh a Z hz hsize hholes
  intro P hp
  obtain ⟨m,hm,hm'⟩ := mem_biUnion.mp hp
  obtain ⟨hs,hc,ha⟩ := mem_groups.mp hm'
  obtain ⟨hi,hz'⟩ := mem_sdiff.mp hm
  obtain ⟨U,hu,hk⟩ := exists_subset_card_eq ha
  have hU := hu.trans inter_subset_left
  refine ⟨hc,⟨m,?_,hz',?_⟩,?_,U,hU,hk,?_,?_⟩
  · have := List.mem_range'_1.mp (List.mem_toFinset.mp hi)
    exact mem_Icc.mpr (by omega)
  · exact fun _ h => (mem_filter.mp (hs h)).2
  · exact fun _ h => And.symm ((mem_band ..).mp (mem_filter.mp (hs h)).1)
  · rw [card_sdiff_of_subset hU,hc,hk]
  · intro p h
    obtain ⟨hl,_,hb⟩ := mem_filter.mp (mem_inter.mp (hu h)).2
    refine ⟨((mem_band ..).mp (mem_filter.mp hl).1).1.2,?_⟩
    exact fun q hq => (Nat.mul_le_mul_left p (le_sup (f:=id) hq)).trans hb

noncomputable def sites (n : ℕ) (a : ℕ → ℕ) :=
  (interval n).filter (fun m => 0 < (found c n a m).card)

theorem eventual_sites (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, 50000*(holes n a).length ≤ n →
      K*K*n < (sites c n a).card*(sites c n a).card := by
  filter_upwards [eventually_gt_atTop (1:ℕ),many c K] with n hn hh a hholes
  by_contra! h
  have hs : ∀ m ∈ sites c n a, m ≤ n := by
    intro m hm
    have := List.mem_range'_1.mp (List.mem_toFinset.mp (mem_filter.mp hm).1)
    omega
  have he : ∑ m ∈ interval n \ sites c n a, (found c n a m).card = 0 := by
    refine sum_eq_zero fun m hm => ?_
    obtain ⟨h₁,h₂⟩ := mem_sdiff.mp hm
    have hj : ¬ 0 < (found c n a m).card := fun hp => h₂ (mem_filter.mpr ⟨h₁,hp⟩)
    omega
  have h' := hh a (sites c n a) hs h hholes
  rw [he] at h'
  omega

/-- Las dos franjas comparten la misma asignación y el mismo conjunto excluido.
Se pueden tomar las familias de conjuntos de once anidadas. -/
theorem eventual_eleven_sets (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (Z : Finset ℕ), (∀ m ∈ Z, m ≤ n) →
      Z.card*Z.card ≤ K*K*n → 50000*(holes n a).length ≤ n →
      ∃ S T : Finset (Finset ℕ), S ⊆ T ∧ n ≤ 1500*S.card ∧ n ≤ 1200*T.card ∧
        (∀ P ∈ S, Pattern (89/200) n a Z P) ∧ (∀ P ∈ T, Pattern (227/500) n a Z P) := by
  filter_upwards [eventually_gt_atTop (1:ℕ),eventual_patterns narrow K,eventual_patterns wide K]
    with n hn hs ht a Z hz hsize hholes
  obtain ⟨S,hS,hS'⟩ := hs a Z hz hsize hholes
  obtain ⟨T,hT,hT'⟩ := ht a Z hz hsize hholes
  refine ⟨S,S ∪ T,subset_union_left,hS,?_,hS',?_⟩
  · have h : n ≤ 1200*T.card := hT
    exact h.trans (Nat.mul_le_mul_left _ (card_le_card subset_union_right))
  intro P hp
  rcases mem_union.mp hp with he|he
  · obtain ⟨hc,hm,hl,U,hu,h₁,h₂,h₃⟩ := hS' P he
    refine ⟨hc,hm,hl,U,hu,h₁,h₂,?_⟩
    intro p hu'
    have hb : narrow.b ≤ (227:ℝ)/500 := by change (89:ℝ)/200 ≤ _; norm_num
    exact ⟨(h₃ p hu').1.trans (Real.rpow_le_rpow_of_exponent_le
      (by exact_mod_cast hn.le) hb),(h₃ p hu').2⟩
  exact hT' P he

#print axioms found_disjoint
#print axioms count_sets
#print axioms eventual_patterns
#print axioms eventual_sites
#print axioms eventual_eleven_sets
end Erdos688.Prefix
