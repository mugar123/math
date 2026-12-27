import RecycleFinish

/-!
# Reasignación con una lista residual

Las posiciones que excedan la capacidad de la reserva se apartan antes de
aplicar el lema de cobertura. Quitar posiciones solo puede liberar más filas.
-/

namespace Erdos688.Dilation
open Finset Repair

theorem release_mono {X Y : Finset ℕ} (h : X ⊆ Y) (T P : Finset ℕ) (f g : ℕ → ℕ) :
    released T P g (cells Y f) ⊆ released T P g (cells X f) := by
  intro q hq
  obtain ⟨ht,he⟩ := mem_filter.mp hq
  refine mem_filter.mpr ⟨ht,eq_empty_iff_forall_notMem.mpr ?_⟩
  intro x hx
  obtain ⟨hc,hn⟩ := mem_missed.mp hx
  obtain ⟨hm,hm'⟩ := mem_filter.mp hc
  have hh : x ∈ missed (cells Y f q) P g :=
    mem_missed.mpr ⟨mem_filter.mpr ⟨h hm,hm'⟩,hn⟩
  rw [he] at hh
  exact notMem_empty _ hh

theorem drop_survivors (X B P D : Finset ℕ) (f g : ℕ → ℕ) :
    missed (missed (X \ D) B f) P g = missed (missed X B f) P g \ D := by
  ext x
  simp only [mem_missed,mem_sdiff]
  tauto

theorem partial_reassign {X B P T : Finset ℕ} (hT : T ⊆ B) (hd : Disjoint P B)
    (f g : ℕ → ℕ) :
    ∃ a : ℕ → ℕ, (missed X (B ∪ P) a).card ≤
      (missed (missed X B f) P g).card - (released T P g (cells X f)).card := by
  let U := missed (missed X B f) P g
  let R := released T P g (cells X f)
  obtain ⟨D,hD,hc⟩ := le_card_iff_exists_subset_card.mp (Nat.sub_le U.card R.card)
  have he : (missed (missed (X \ D) B f) P g).card ≤
      (released T P g (cells (X \ D) f)).card := by
    refine le_trans ?_ (card_le_card
      (release_mono (sdiff_subset (s := X) (t := D)) T P f g))
    rw [drop_survivors]
    change (U \ D).card ≤ R.card
    rw [card_sdiff_of_subset hD,hc]
    omega
  obtain ⟨a,ha⟩ := reassign hT hd f g he
  refine ⟨a, ?_⟩
  change (missed X (B ∪ P) a).card ≤ U.card - R.card
  rw [← hc]
  apply card_le_card
  intro x hx
  obtain ⟨hx',hn⟩ := mem_missed.mp hx
  by_contra h
  exact hn (ha x (mem_sdiff.mpr ⟨hx',h⟩))

theorem cast_deficit (x y : ℕ) :
    ((x-y:ℕ):ℝ) = max 0 ((x:ℝ) - y) := by
  rcases le_total y x with h|h
  · rw [Nat.cast_sub h,max_eq_right (sub_nonneg.mpr (Nat.cast_le.mpr h))]
  · rw [Nat.sub_eq_zero_of_le h,Nat.cast_zero,max_eq_left (sub_nonpos.mpr (Nat.cast_le.mpr h))]

end Erdos688.Dilation
