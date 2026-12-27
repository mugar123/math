import GridSparse

/-!
# Poda simultánea de una familia de incidencias

Cada fila dispone de un operador monótono que señala las posiciones
que forman parte de un patrón. Se cobran en una columna los patrones
que quedan en ella cuando su número cae por debajo del umbral.
-/
namespace Erdos688.Grid
open Finset

abbrev Pair := ℕ × ℕ
abbrev Family := Pair → Finset ℕ
abbrev Rule := Pair → Finset ℕ → Finset ℕ

def active (V : Rule) (I : Family) : Family := fun e => V e (I e)

def col (P : Finset Pair) (I : Family) (x : ℕ) :=
  P.filter fun e => x ∈ I e

theorem mem_col {P : Finset Pair} {I : Family} {x : ℕ} {e : Pair} :
    e ∈ col P I x ↔ e ∈ P ∧ x ∈ I e := mem_filter

theorem col_mono {I J : Family} (P : Finset Pair) (x : ℕ) (h : ∀ e, I e ⊆ J e) :
    col P I x ⊆ col P J x := fun e he =>
  mem_col.mpr ⟨(mem_col.mp he).1,h e (mem_col.mp he).2⟩

def takeOut (V : Rule) (I : Family) (x : ℕ) : Family :=
  fun e => if x ∈ active V I e then (I e).erase x else I e

theorem take_sub (V : Rule) (I : Family) (x : ℕ) (e : Pair) : takeOut V I x e ⊆ I e := by
  unfold takeOut
  split
  · exact erase_subset _ _
  · exact Subset.rfl

theorem take_eq (P : Finset Pair) (V : Rule) (I : Family) (x : ℕ) :
    col P (takeOut V I x) x = col P I x \ col P (active V I) x := by
  ext e
  by_cases h : x ∈ active V I e <;> simp [mem_col,takeOut,h]; tauto

theorem take_other (P : Finset Pair) (V : Rule) (I : Family) {x y : ℕ} (h : y ≠ x) :
    col P (takeOut V I x) y = col P I y := by
  ext e
  by_cases he : x ∈ active V I e <;> simp [mem_col,takeOut,he,h]

def Budget (X : Finset ℕ) (P : Finset Pair) (V : Rule) (F I : Family) (cap : ℕ → ℕ) :=
  ∀ x ∈ X, (col P F x).card ≤ (col P I x).card + cap x ∧
    ((col P (active V I) x).Nonempty → col P I x = col P F x)

theorem take_budget {X : Finset ℕ} {P : Finset Pair} {V : Rule} {F I : Family} {cap : ℕ → ℕ}
    (hs : ∀ e S, V e S ⊆ S) (hm : ∀ e, Monotone (V e))
    (h : Budget X P V F I cap) {x : ℕ} (hx : x ∈ X)
    (hw : (col P (active V I) x).Nonempty) (hl : (col P (active V I) x).card ≤ cap x) :
    Budget X P V F (takeOut V I x) cap := by
  have ha (y : ℕ) : col P (active V (takeOut V I x)) y ⊆ col P (active V I) y :=
    col_mono _ _ fun e => hm e (take_sub V I x e)
  intro y hy
  by_cases he : y = x
  · subst y
    rw [take_eq, (h x hx).2 hw]
    refine ⟨?_,fun ⟨e,he⟩ => ?_⟩
    · rw [card_sdiff]
      have := card_le_card (inter_subset_left (s₁:=col P (active V I) x)
        (s₂:=col P F x))
      omega
    · have he' : e ∈ col P (takeOut V I x) x :=
        col_mono _ _ (fun e => hs e _) he
      rw [take_eq] at he'
      exact ((mem_sdiff.mp he').2 (ha x he)).elim
  · rw [take_other _ _ _ he]
    exact ⟨(h y hy).1,fun hw' => (h y hy).2 (hw'.mono (ha y))⟩

theorem peel (X : Finset ℕ) (P : Finset Pair) (V : Rule) (F : Family) (cap : ℕ → ℕ)
    (hs : ∀ e S, V e S ⊆ S) (hm : ∀ e, Monotone (V e)) :
    ∃ I : Family, (∀ e, I e ⊆ F e) ∧ Budget X P V F I cap ∧
      ∀ x ∈ X, (col P (active V I) x).Nonempty → cap x < (col P (active V I) x).card := by
  suffices hh : ∀ m : ℕ, ∀ I : Family, (∑ x ∈ X, (col P I x).card) = m →
      (∀ e, I e ⊆ F e) → Budget X P V F I cap →
      ∃ J : Family, (∀ e, J e ⊆ F e) ∧ Budget X P V F J cap ∧
        ∀ x ∈ X, (col P (active V J) x).Nonempty → cap x < (col P (active V J) x).card by
    exact hh _ F rfl (fun _ => Subset.rfl) (fun _ _ => ⟨Nat.le_add_right _ _,fun _ => rfl⟩)
  intro m
  induction m using Nat.strong_induction_on with
  | ind m ih =>
    intro I hI hi hb
    by_cases h : ∀ x ∈ X, (col P (active V I) x).Nonempty →
        cap x < (col P (active V I) x).card
    · exact ⟨I,hi,hb,h⟩
    push Not at h
    obtain ⟨x,hx,hw,hl⟩ := h
    have ht : (∑ y ∈ X, (col P (takeOut V I x) y).card) < m := by
      rw [← hI]
      apply sum_lt_sum (fun y _ => card_le_card (col_mono _ _ (take_sub V I x)))
      refine ⟨x,hx,?_⟩
      rw [take_eq,card_sdiff_of_subset (col_mono P x (I:=active V I) (J:=I) (fun e => hs e _))]
      have hn := card_pos.mpr hw
      have hh := card_le_card (col_mono P x (I:=active V I) (J:=I) (fun e => hs e _))
      omega
    exact ih _ ht _ rfl (fun e => (take_sub V I x e).trans (hi e))
      (take_budget hs hm hb hx hw hl)

#print axioms mem_col
#print axioms col_mono
#print axioms take_sub
#print axioms take_eq
#print axioms take_other
#print axioms take_budget
#print axioms peel
end Erdos688.Grid
