import GapPrices

/-!
# Trasladar una elección entera y conservar sus huecos interiores
-/

namespace Erdos688.Gap
open Finset Repair Bands Fractional

noncomputable def holes (n : ℕ) (P : Finset ℕ) (a : ℕ → ℕ) :=
  missed (Icc 1 n) P a

theorem mem_holes {n x : ℕ} {P : Finset ℕ} {a : ℕ → ℕ} :
    x ∈ holes n P a ↔ (1 ≤ x ∧ x ≤ n) ∧ ¬ Hit P a x := by
  rw [holes, mem_missed, mem_Icc]

theorem subset_holes (n : ℕ) {P Q : Finset ℕ} (h : Q ⊆ P) (a : ℕ → ℕ) :
    holes n P a ⊆ holes n Q a := by
  intro i hi
  obtain ⟨hb,hnot⟩ := mem_holes.mp hi
  refine mem_holes.mpr ⟨hb,?_⟩
  rintro ⟨p,hp,he⟩
  exact hnot ⟨p,h hp,he⟩

theorem shift_subset (n j : ℕ) (P : Finset ℕ) (a : ℕ → ℕ) :
    holes n P (fun p => a p + j) ⊆
      Icc 1 j ∪ (holes n P a).image (fun i => i + j) := by
  intro x hx
  obtain ⟨⟨hl,hu⟩,hne⟩ := mem_holes.mp hx
  rcases le_or_gt x j with h|h
  · exact mem_union_left _ (mem_Icc.mpr ⟨hl,h⟩)
  · refine mem_union_right _ (mem_image.mpr ⟨x-j,mem_holes.mpr ⟨by omega,?_⟩,
      Nat.sub_add_cancel h.le⟩)
    rintro ⟨p,hp,he⟩
    refine hne ⟨p,hp,?_⟩
    change (a p + j) % p = x % p
    have hc : (a p + j) % p = (x-j+j) % p := by
      rw [Nat.add_mod, he, ← Nat.add_mod]
    rwa [Nat.sub_add_cancel h.le] at hc

theorem shift_card (n j : ℕ) (P : Finset ℕ) (a : ℕ → ℕ) :
    (holes n P (fun p => a p + j)).card ≤ j + (holes n P a).card := by
  have he : (Icc 1 j).card = j := by simp
  exact (card_le_card (shift_subset n j P a)).trans
    ((card_union_le _ _).trans (Nat.add_le_add he.le card_image_le))

theorem integer_empty {n : ℕ} {c : ℝ} (h : Erdos688Prop n c) :
    ∃ a : ℕ → ℕ, holes n (band n c 1) a = ∅ := by
  obtain ⟨a,ha⟩ := h
  refine ⟨a,eq_empty_of_forall_notMem fun i hi => ?_⟩
  obtain ⟨⟨hl,hu⟩,hne⟩ := mem_holes.mp hi
  obtain ⟨p,hp,hpc,hpn,hm⟩ := ha i hl hu
  exact hne ⟨p,(mem_primes n p c).mpr ⟨⟨hpc,hpn⟩,hp⟩,hm⟩

#print axioms mem_holes
#print axioms subset_holes
#print axioms shift_subset
#print axioms shift_card
#print axioms integer_empty

end Erdos688.Gap
