import ReturnMass

/-!
# Progresiones que parten de una posición común

Cada escala puede depender del par de primos. Restamos solo los
comienzos que fracasan para alguna de las escalas solicitadas.
-/
open Filter Topology
namespace Erdos688.Return
open Finset Energy Window PrimeBridge Bands Stair Eight Sync Peak

noncomputable def fibre (n : ℕ) (a : ℕ → ℕ) (E Z : Finset ℕ) (e : ℕ × ℕ) :=
  (sites n a E Z).filter fun x => e ∈ available n a E x

noncomputable def missed (S : Finset ℕ) (B Q : ℕ) : Finset ℕ := by
  classical
  exact S.filter fun x => ¬Step S Q B x

noncomputable def launch (S : Finset ℕ) (e : ℕ × ℕ) (B : ℕ)
    (C : Finset (ℕ × ℕ → ℕ)) :=
  S \ C.biUnion (fun R => missed S B (period e * R e))

theorem mem_launch {S : Finset ℕ} {e : ℕ × ℕ} {x B : ℕ} {C : Finset (ℕ × ℕ → ℕ)} :
    x ∈ launch S e B C ↔ x ∈ S ∧ ∀ R ∈ C, Step S (period e * R e) B x := by
  classical
  unfold launch missed
  grind

theorem site_in {n x : ℕ} {a : ℕ → ℕ} {E Z : Finset ℕ} (h : x ∈ sites n a E Z) :
    x ∈ interval n := (mem_filter.mp (mem_sdiff.mp h).1).1

theorem fibre_mass (n : ℕ) (a : ℕ → ℕ) (E Z : Finset ℕ) :
    (∑ e ∈ pool n a, (fibre n a E Z e).card) =
      ∑ x ∈ sites n a E Z, (available n a E x).card := by
  simp only [fibre,card_filter]
  rw [sum_comm]
  apply sum_congr rfl
  intro x hx
  have hh : available n a E x ⊆ pool n a := fun e he =>
    mem_biUnion.mpr ⟨x,site_in hx,(mem_filter.mp he).1⟩
  rw [← card_filter,filter_mem_eq_inter,inter_eq_right.mpr hh]

theorem miss_period {n B D : ℕ} {a : ℕ → ℕ} {e : ℕ × ℕ} (E Z : Finset ℕ)
    (hn : 1 < n) (hb : RothBlock D B) (he : e ∈ pool n a) {R : ℕ} (hr : 0 < R) :
    D*(missed (fibre n a E Z e) B (period e*R)).card ≤ n / period e + R*B := by
  classical
  let S := fibre n a E Z e
  let T := missed S B (period e*R)
  have ht : T ⊆ S := filter_subset _ _
  have hx (x : ℕ) (h : x ∈ T) : x ∈ interval n ∧ e ∈ links n a x := by
    obtain ⟨hi,hl⟩ := mem_filter.mp (ht h)
    exact ⟨site_in hi,(mem_filter.mp hl).1⟩
  refine dilate_class hb ?_ (period_info hn he).1 hr ?_ ?_
  · intro x h
    obtain ⟨_,h'⟩ := List.mem_range'_1.mp (List.mem_toFinset.mp (hx x h).1)
    omega
  · intro x h y k
    exact link_class hn (hx x h).2 (hx y k).2
  · rintro x h ⟨k,hk,hb',hy,hz⟩
    exact (mem_filter.mp h).2 ⟨k,hk,hb',ht hy,ht hz⟩

theorem launch_bound (S : Finset ℕ) (e : ℕ × ℕ) (B : ℕ) (C : Finset (ℕ × ℕ → ℕ)) :
    S.card ≤ (launch S e B C).card + ∑ R ∈ C, (missed S B (period e*R e)).card := by
  let U := C.biUnion (fun R => missed S B (period e * R e))
  have ih : (S ∩ U).card ≤ ∑ R ∈ C, (missed S B (period e*R e)).card :=
    (card_le_card inter_subset_right).trans card_biUnion_le
  rw [launch,← card_sdiff_add_card_inter S U]
  exact Nat.add_le_add_left ih _

#print axioms mem_launch
#print axioms site_in
#print axioms fibre_mass
#print axioms miss_period
#print axioms launch_bound
end Erdos688.Return
