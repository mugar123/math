import CenterMatching

/-!
# Grupos de primos cuyas parejas se cortan

Las etiquetas son libres. Si los segmentos de dos módulos de una misma
etiqueta deben compartir algún extremo, no se pueden usar ambos a la vez
en el emparejamiento. Los módulos sin segmentos no consumen etiqueta.
-/
namespace Erdos688.Center
open Finset

def Conflicts (n : ℕ) (H : Finset ℕ) (tag : ℕ → ℕ) (K : ℕ) : Prop :=
  ∀ p ∈ freePrimes n, ∀ u ∈ H, u+p ∈ H →
    tag p < K ∧ ∀ q ∈ freePrimes n, tag p = tag q →
      ∀ v ∈ H, v+q ∈ H →
        p = q ∨ u = v ∨ u = v+q ∨ u+p = v ∨ u+p = v+q

theorem conflict_bound {n K : ℕ} {S H : Finset ℕ} {tag : ℕ → ℕ}
    (hH : H ⊆ Icc 1 n) (hS : S ⊆ H) (h : Assignable n S)
    (ht : Conflicts n H tag K) :
    S.card ≤ (freePrimes n).card + K := by
  obtain ⟨P,hP,x,hx,hd,hc⟩ := assignable_paired (Subset.trans hS hH) h
  have hw (p : ℕ) (hp : p ∈ P) :=
    ht p (hP hp) (x p) (hS (hx p hp).1) (hS (hx p hp).2)
  have hi : Set.InjOn tag ↑P := by
    intro p hp q hq he
    by_contra hne
    have d := disjoint_left.mp (hd hp hq hne)
    have d₁ : x p ∉ ({x q,x q+q} : Finset ℕ) := d (mem_insert_self _ _)
    have d₂ : x p+p ∉ ({x q,x q+q} : Finset ℕ) :=
      d (mem_insert_of_mem (mem_singleton_self _))
    simp only [mem_insert, mem_singleton, not_or] at d₁ d₂
    exact (hw p hp).2 q (hP hq) he (x q) (hS (hx q hq).1) (hS (hx q hq).2) |>.elim
      hne (fun t => t.elim d₁.1 (fun z => z.elim d₁.2 (fun r => r.elim d₂.1 d₂.2)))
  have hs : P.image tag ⊆ range K := by
    intro t ht
    obtain ⟨p,hp,rfl⟩ := mem_image.mp ht
    exact mem_range.mpr (hw p hp).1
  have bound := card_le_card hs
  rw [card_image_of_injOn hi,card_range] at bound
  exact hc.trans (Nat.add_le_add_left bound _)

end Erdos688.Center

