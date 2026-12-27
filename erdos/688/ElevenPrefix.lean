import TenSets

/-!
# El prefijo de diez y las columnas posteriores

Se ordenan todos los primos incidentes en la posición. En una
columna posterior a las diez primeras, cuatro vecinos bajos
permiten extender cualquier vecino a un grupo con once primos.
-/
namespace Erdos688.Prefix
open Finset

def early (T : Finset ℕ) := T.filter fun q => Ten.rank T q ≤ 10

def adjacent (n : ℕ) (A : Finset ℕ) (q : ℕ) :=
  A.filter fun p => p < q ∧ p*q ≤ n

def groups (n : ℕ) (A T : Finset ℕ) :=
  (T.powersetCard 11).filter fun P =>
    4 ≤ (P ∩ adjacent n A (P.sup id)).card

theorem mem_groups {n : ℕ} {A T P : Finset ℕ} :
    P ∈ groups n A T ↔ P ⊆ T ∧ P.card = 11 ∧
      4 ≤ (P ∩ adjacent n A (P.sup id)).card := by
  simp only [groups,mem_filter,mem_powersetCard,and_assoc]

theorem early_le (T : Finset ℕ) : (early T).card ≤ 10 := by
  have hs : (early T).image (Ten.rank T) ⊆ Icc 1 10 := by
    intro i hi
    obtain ⟨p,hp,rfl⟩ := mem_image.mp hi
    obtain ⟨h,h'⟩ := mem_filter.mp hp
    exact mem_Icc.mpr ⟨(mem_Icc.mp (Ten.rank_mem h)).1,h'⟩
  have h := card_le_card hs
  rw [card_image_of_injOn ((Ten.rank_inj T).mono
    (show (↑(early T) : Set ℕ) ⊆ ↑T from fun _ hp => (mem_filter.mp hp).1))] at h
  exact h.trans (by decide)

theorem early_down {T : Finset ℕ} {p q : ℕ} (hp : p ∈ T)
    (hq : q ∈ early T) (hlt : p < q) : p ∈ early T := by
  obtain ⟨h,hq'⟩ := mem_filter.mp hq
  exact mem_filter.mpr ⟨hp,(Ten.rank_lt h hlt).le.trans hq'⟩

theorem before_ten {T : Finset ℕ} {q : ℕ} (hq : q ∈ T \ early T) :
    10 ≤ (T.filter fun p => p < q).card := by
  obtain ⟨ht,he⟩ := mem_sdiff.mp hq
  have h : ¬Ten.rank T q ≤ 10 := fun h => he (mem_filter.mpr ⟨ht,h⟩)
  have hs : T.filter (fun p => p ≤ q) ⊆ insert q (T.filter fun p => p < q) := by
    intro p hp
    obtain ⟨h₁,h₂⟩ := mem_filter.mp hp
    rcases lt_or_eq_of_le h₂ with h₃|rfl
    · exact mem_insert_of_mem (mem_filter.mpr ⟨h₁,h₃⟩)
    · exact mem_insert_self _ _
  have hb := (card_le_card hs).trans (card_insert_le _ _)
  unfold Ten.rank at h
  omega

def prior (T : Finset ℕ) (q : ℕ) := T.filter fun r => r < q

theorem rank_prior {T : Finset ℕ} {q : ℕ} (ht : q ∈ T) :
    Ten.rank T q = (prior T q).card + 1 := by
  have he : T.filter (fun r => r ≤ q) = insert q (prior T q) := by
    ext r
    simp only [prior,mem_insert,mem_filter]
    constructor
    · rintro ⟨hr,h⟩
      rcases lt_or_eq_of_le h with h|h
      · exact Or.inr ⟨hr,h⟩
      · exact Or.inl h
    · rintro (rfl|⟨hr,h⟩)
      · exact ⟨ht,le_rfl⟩
      · exact ⟨hr,h.le⟩
  rw [Ten.rank,he,card_insert_of_notMem]
  simp [prior]

theorem adjacent_prior {n q : ℕ} {A T : Finset ℕ} (hA : A ⊆ T) :
    adjacent n A q ⊆ prior T q := by
  intro p hp
  obtain ⟨hm,hl,_⟩ := mem_filter.mp hp
  exact mem_filter.mpr ⟨hA hm,hl⟩

/-- Al fijar cuatro vecinos de q se pueden escoger otros seis
predecesores libremente. Se cuentan grupos sin etiquetas. -/
theorem six_free {n q : ℕ} {A T : Finset ℕ} (hA : A ⊆ T)
    (hq : q ∈ T) (hd : 4 ≤ (adjacent n A q).card) :
    ((prior T q).card-4).choose 6 ≤
      ((groups n A T).filter fun P => P.sup id = q).card := by
  let G := (groups n A T).filter fun P => P.sup id = q
  obtain ⟨U,hu,hc⟩ := exists_subset_card_eq hd
  have hU := hu.trans (adjacent_prior hA)
  have hs : ((prior T q \ U).powersetCard 6) ⊆
      G.image (fun P => (P.erase q) \ U) := by
    intro W hw
    obtain ⟨hw',hW⟩ := mem_powersetCard.mp hw
    have hv : U ∪ W ⊆ prior T q := union_subset hU (hw'.trans sdiff_subset)
    have hlt : ∀ r ∈ U ∪ W, r < q := fun _ h => (mem_filter.mp (hv h)).2
    have hq' : q ∉ U ∪ W := fun he => (hlt q he).false
    have hdis : Disjoint U W :=
      disjoint_left.mpr fun _ hr hr' => (mem_sdiff.mp (hw' hr')).2 hr
    let P := insert q (U ∪ W)
    have hmax : P.sup id = q := by
      refine le_antisymm (Finset.sup_le ?_) (le_sup (f:=id) (mem_insert_self _ _))
      intro r hr
      rcases mem_insert.mp hr with rfl|hr'
      · exact le_rfl
      exact (hlt r hr').le
    have hg : P ∈ groups n A T := by
      refine mem_groups.mpr ⟨insert_subset hq (hv.trans (filter_subset _ _)),?_,?_⟩
      · rw [show P = insert q (U ∪ W) from rfl,card_insert_of_notMem hq',
          card_union_of_disjoint hdis,hc,hW]
      · rw [hmax,← hc]
        exact card_le_card fun r hr => mem_inter.mpr
          ⟨mem_insert_of_mem (mem_union_left _ hr),hu hr⟩
    refine mem_image.mpr ⟨P,mem_filter.mpr ⟨hg,hmax⟩,?_⟩
    change (insert q (U ∪ W)).erase q \ U = W
    rw [erase_insert hq']
    ext r
    simp only [mem_sdiff,mem_union]
    exact ⟨fun h => h.1.resolve_left h.2,fun hr =>
      ⟨Or.inr hr,(mem_sdiff.mp (hw' hr)).2⟩⟩
  have h := (card_le_card hs).trans card_image_le
  rw [card_powersetCard,card_sdiff_of_subset hU,hc] at h
  exact h

theorem choose_growth {t : ℕ} (h : 7 ≤ t) : t ≤ t.choose 6 := by
  induction t, h using Nat.le_induction with
  | base => decide
  | succ t ht ih =>
      have hp := Nat.choose_pos (show 6-1 ≤ t by omega)
      rw [Nat.choose_succ_left t 6 (by decide)]
      omega

#print axioms mem_groups
#print axioms early_le
#print axioms early_down
#print axioms before_ten
#print axioms rank_prior
#print axioms adjacent_prior
#print axioms six_free
#print axioms choose_growth
end Erdos688.Prefix
