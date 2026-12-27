import ParitySide

/-!
# Distancias a izquierda y derecha de un centro cualquiera

La imagen izquierda solo puede perder la posición cero. Una posición
expuesta que se cubre tiene que usar un primo mayor que n/4.
-/
namespace Erdos688.Center.Side
open Finset

def distance (b x : ℕ) := (b-x) + (x-b)

noncomputable def exposed (n b : ℕ) (y : ℝ) :=
  (((forced n y b).image (fun d => b-d)) ∪
    (forced n y (n-b)).image (fun d => b+d)).erase 0

def covered (n b : ℕ) (y : ℝ) (a : ℕ → ℕ) (x : ℕ) : Prop :=
  ∃ p ∈ eligible n ⌊y⌋₊, (if p ≤ n/4 then b else a p) % p = x % p

noncomputable def holes (n b : ℕ) (y : ℝ) (a : ℕ → ℕ) := by
  classical
  exact (Icc 1 n).filter fun x => ¬covered n b y a x

variable {n b x p : ℕ} {y : ℝ} {a : ℕ → ℕ}

theorem exposed_count (hn : 8 ≤ n) (b : ℕ) (y : ℝ) :
    (forced n y b).card + (forced n y (n-b)).card ≤ (exposed n b y).card + 1 := by
  let L := (forced n y b).image (fun d => b-d)
  let R := (forced n y (n-b)).image (fun d => b+d)
  have hl : L.card = (forced n y b).card := by
    refine card_image_of_injOn ?_
    intro d hd e he hx
    have := (forced_spec hn hd).1
    have := (forced_spec hn he).1
    dsimp at hx
    omega
  have hr : R.card = (forced n y (n-b)).card := by
    refine card_image_of_injOn ?_
    intro d _ e _ h
    exact Nat.add_left_cancel h
  have hd : Disjoint L R := by
    refine disjoint_left.mpr fun m hm hm' => ?_
    obtain ⟨d,_,rfl⟩ := mem_image.mp hm
    obtain ⟨e,he,h⟩ := mem_image.mp hm'
    have := (forced_spec hn he).1
    omega
  have hs : L ∪ R ⊆ insert 0 (exposed n b y) := by
    intro m hm
    by_cases h : m = 0
    · simp [h]
    exact mem_insert_of_mem (mem_erase.mpr ⟨h,hm⟩)
  have he := (card_le_card hs).trans (card_insert_le _ _)
  rw [card_union_of_disjoint hd,hl,hr] at he
  exact he

theorem exposed_spec (hn : 8 ≤ n) (hb : b ≤ n) (hx : x ∈ exposed n b y) :
    x ∈ Icc 1 n ∧ x%2 = (b+1)%2 ∧
    (distance b x ∈ forced n y b ∨ distance b x ∈ forced n y (n-b)) := by
  obtain ⟨hne,hh⟩ := mem_erase.mp hx
  rw [mem_Icc]
  rcases mem_union.mp hh with hl|hr
  · obtain ⟨d,hd,rfl⟩ := mem_image.mp hl
    obtain ⟨⟨hl,hu⟩,ho⟩ := forced_spec hn hd
    have he : distance b (b-d) = d := by unfold distance; omega
    rw [he]
    exact ⟨by omega,by omega,Or.inl hd⟩
  obtain ⟨d,hd,rfl⟩ := mem_image.mp hr
  obtain ⟨⟨hl,hu⟩,ho⟩ := forced_spec hn hd
  have he : distance b (b+d) = d := by unfold distance; omega
  rw [he]
  exact ⟨by omega,by omega,Or.inr hd⟩

theorem exposed_high (hn : 8 ≤ n) (hb : b ≤ n) (hx : x ∈ exposed n b y)
    (hc : covered n b y a x) :
    ∃ p ∈ high n n, a p % p = x % p := by
  obtain ⟨p,hp,he⟩ := hc
  obtain ⟨hp,hpr⟩ := mem_filter.mp hp
  obtain ⟨hl,hu⟩ := mem_Ioc.mp hp
  have h : ¬ p ≤ n/4 := by
    intro hs
    rw [ite_eq_left hs] at he
    have hd : p ∣ distance b x := by
      unfold distance
      rcases le_total b x with ht|ht
      · rw [Nat.sub_eq_zero_of_le ht,zero_add]
        exact (Nat.modEq_iff_dvd' ht).mp he
      rw [Nat.sub_eq_zero_of_le ht,add_zero]
      exact (Nat.modEq_iff_dvd' ht).mp he.symm
    rcases (exposed_spec hn hb hx).2.2 with hm|hm
    · exact avoids hm hpr hl hs hd
    exact avoids hm hpr hl hs hd
  rw [ite_eq_right h] at he
  exact ⟨p,mem_high.mpr ⟨lt_of_not_ge h,hu,hpr⟩,he⟩

theorem cover_iff :
    FixedThrough n b ⌊y⌋₊ (n/4) ↔ ∃ a : ℕ → ℕ, (holes n b y a).card = 0 := by
  classical
  unfold FixedThrough
  refine exists_congr fun a => ?_
  rw [card_eq_zero,←not_nonempty_iff_eq_empty]
  constructor
  · rintro hc ⟨x,hx⟩
    obtain ⟨hx,hh⟩ := mem_filter.mp hx
    exact hh (hc x hx)
  intro h x hx
  change covered n b y a x
  by_contra hn
  exact h ⟨x,mem_filter.mpr ⟨hx,hn⟩⟩

#print axioms exposed_count
#print axioms exposed_high
#print axioms cover_iff
end Erdos688.Center.Side
