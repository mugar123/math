import GridResult

/-!
# Emparejamientos de filas compatibles en una posición

Se intercambian dos filas solo si tienen etiquetas disjuntas y el
mismo sentido. Las filas que no han encontrado compañera no admiten
ningún intercambio entre sí.
-/
namespace Erdos688.Grid
open Finset Energy Window PrimeBridge Bands Stair Eight Sync Peak Return

def sense (e : Pair) : Bool := decide (e.1 < e.2)

def Compatible (e d : Pair) : Prop :=
  Disjoint (tags e) (tags d) ∧ sense e = sense d

theorem Compatible.symm {e d : Pair} (h : Compatible e d) :
    Compatible d e := ⟨h.1.symm,h.2.symm⟩

theorem Compatible.ne {e d : Pair} (h : Compatible e d) : e ≠ d := by
  rintro rfl
  exact disjoint_left.mp h.1 (show e.1 ∈ tags e by simp [tags]) (by simp [tags])

structure Swaps (P : Finset Pair) (f : Pair → Pair) : Prop where
  mem : ∀ e ∈ P, f e ∈ P
  inv : ∀ e ∈ P, f (f e) = e
  ok : ∀ e ∈ P, f e ≠ e → Compatible e (f e)
  maximal : ∀ e ∈ P, ∀ d ∈ P, f e = e → f d = d → ¬Compatible e d

theorem swaps_exist (P : Finset Pair) : ∃ f, Swaps P f := by
  classical
  induction P using Finset.strongInductionOn with
  | _ P ih =>
    by_cases h : ∃ e ∈ P, ∃ d ∈ P, Compatible e d
    · obtain ⟨e,he,d,hd,hc⟩ := h
      let S := (P.erase e).erase d
      have hs : S ⊆ P := (erase_subset _ _).trans (erase_subset _ _)
      have hl : S ⊂ P := ⟨hs, fun h' => (mem_erase.mp (mem_erase.mp (h' he)).2).1 rfl⟩
      obtain ⟨g,hg⟩ := ih S hl
      let f := fun u : Pair => if u = e then d else if u = d then e else g u
      have h₁ : f e = d := by simp [f]
      have h₂ : f d = e := by simp [f,hc.ne.symm]
      have h₃ : ∀ u ∈ S, f u = g u := by
        intro u hu
        obtain ⟨hud,hu'⟩ := mem_erase.mp hu
        simp [f, (mem_erase.mp hu').1, hud]
      have parts : ∀ u ∈ P, u = e ∨ u = d ∨ u ∈ S := by
        intro u hu
        by_cases huv : u = e
        · exact Or.inl huv
        by_cases huw : u = d
        · exact Or.inr (Or.inl huw)
        exact Or.inr (Or.inr (mem_erase.mpr ⟨huw,mem_erase.mpr ⟨huv,hu⟩⟩))
      have fixed : ∀ u ∈ P, f u = u → u ∈ S := by
        intro u hu heq
        rcases parts u hu with rfl | rfl | hs'
        · exact (hc.ne (heq.symm.trans h₁)).elim
        · exact (hc.ne (h₂.symm.trans heq)).elim
        · exact hs'
      refine ⟨f,?_,?_,?_,?_⟩
      · intro u hu
        rcases parts u hu with rfl | rfl | hs'
        · rwa [h₁]
        · rwa [h₂]
        · rw [h₃ u hs']
          exact hs (hg.mem u hs')
      · intro u hu
        rcases parts u hu with rfl | rfl | hs'
        · rw [h₁,h₂]
        · rw [h₂,h₁]
        · rw [h₃ u hs',h₃ _ (hg.mem u hs'),hg.inv u hs']
      · intro u hu
        rcases parts u hu with rfl | rfl | hs'
        · rw [h₁]
          exact fun _ => hc
        · rw [h₂]
          exact fun _ => hc.symm
        · rw [h₃ u hs']
          exact hg.ok u hs'
      · intro u hu v hv fu fv
        have su := fixed u hu fu
        have sv := fixed v hv fv
        exact hg.maximal u su v sv ((h₃ _ su).symm.trans fu) ((h₃ _ sv).symm.trans fv)
    · refine ⟨id,fun _ he => he,fun _ _ => rfl,fun _ _ hn => (hn rfl).elim,?_⟩
      exact fun e he d hd _ _ hc => h ⟨e,he,d,hd,hc⟩

def moved (P : Finset Pair) (f : Pair → Pair) := P.filter fun e => f e ≠ e

theorem swaps_mass {U : Finset ℕ} {P : Finset Pair} {f : Pair → Pair}
    (hu : 8 ≤ U.card) (hp : P ⊆ U.offDiag) (h : Swaps P f)
    (hd : 7*(U.card-1) < P.card) : 3*P.card < 7*(moved P f).card := by
  let S := P.filter fun e => f e = e
  obtain ⟨M,hm⟩ := best_exists S
  have hm' : M.card ≤ 2 := by
    have hc : M.card ≤ (univ : Finset Bool).card := by
      apply card_le_card_of_injOn sense (fun _ _ => mem_univ _)
      intro e he d hd' hed
      obtain ⟨he₁,he₂⟩ := mem_filter.mp (hm.1 he)
      obtain ⟨hd₁,hd₂⟩ := mem_filter.mp (hm.1 hd')
      by_contra hne
      exact h.maximal e he₁ d hd₁ he₂ hd₂ ⟨hm.2.1 he hd' hne,hed⟩
    simpa using hc
  have h₁ := few_edges ((filter_subset _ _).trans hp) hm (by omega)
  have h₂ : S.card ≤ 4*(U.card-1) := h₁.trans (Nat.mul_le_mul_right (U.card-1) (show 2*M.card ≤ 4 by omega))
  have hs : S.card + (moved P f).card = P.card :=
    card_filter_add_card_filter_not (s:=P) (fun e => f e = e)
  omega

#print axioms swaps_exist
#print axioms swaps_mass
end Erdos688.Grid
