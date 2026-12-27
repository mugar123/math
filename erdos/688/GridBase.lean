import ReturnCover

/-!
# Cuadrículas en una clase

Una cuadrícula tiene tres filas de tres puntos. Se conserva una
incidencia cuando está en cualquiera de los nueve puestos.
-/
namespace Erdos688.Grid
open Finset Return

def line (x d : ℕ) : Finset ℕ := {x,x+d,x+d+d}

def tile (x d g : ℕ) : Finset ℕ :=
  line x d ∪ line (x+g) d ∪ line (x+g+g) d

def Pattern (Q A R B : ℕ) (S : Finset ℕ) (z : ℕ) : Prop :=
  ∃ x k l : ℕ, 0 < k ∧ k ≤ A ∧ 0 < l ∧ l ≤ B ∧
    tile x (k*Q) (l*(Q*R)) ⊆ S ∧ z ∈ tile x (k*Q) (l*(Q*R))

noncomputable def kept (Q A R B : ℕ) (S : Finset ℕ) : Finset ℕ := by
  classical
  exact S.filter (Pattern Q A R B S)

theorem mem_kept {Q A R B z : ℕ} {S : Finset ℕ} :
    z ∈ kept Q A R B S ↔ Pattern Q A R B S z := by
  classical
  unfold kept
  rw [mem_filter]
  exact ⟨And.right,fun h => ⟨by
    obtain ⟨_,_,_,_,_,_,_,ht,hz⟩ := h
    exact ht hz,h⟩⟩

theorem kept_sub (Q A R B : ℕ) (S : Finset ℕ) : kept Q A R B S ⊆ S := by
  classical
  exact filter_subset _ _

theorem kept_mono (Q A R B : ℕ) {S T : Finset ℕ} (h : S ⊆ T) :
    kept Q A R B S ⊆ kept Q A R B T := by
  intro z hz
  obtain ⟨x,k,l,hk,ha,hl,hb,ht,hu⟩ := mem_kept.mp hz
  exact mem_kept.mpr ⟨x,k,l,hk,ha,hl,hb,ht.trans h,hu⟩

theorem kept_closed (Q A R B : ℕ) (S : Finset ℕ) :
    kept Q A R B S = kept Q A R B (kept Q A R B S) := by
  refine Subset.antisymm ?_ (kept_sub ..)
  intro z hz
  obtain ⟨x,k,l,hk,ha,hl,hb,ht,hu⟩ := mem_kept.mp hz
  exact mem_kept.mpr ⟨x,k,l,hk,ha,hl,hb,fun y hy =>
    mem_kept.mpr ⟨x,k,l,hk,ha,hl,hb,ht,hy⟩,hu⟩

theorem no_tile (Q A R B : ℕ) (S : Finset ℕ)
    (x k l : ℕ) (hk : 0 < k) (ha : k ≤ A) (hl : 0 < l) (hb : l ≤ B) :
    ¬tile x (k*Q) (l*(Q*R)) ⊆ S \ kept Q A R B S := by
  intro ht
  have hx : x ∈ tile x (k*Q) (l*(Q*R)) := by simp [tile,line]
  exact (mem_sdiff.mp (ht hx)).2
    (mem_kept.mpr ⟨x,k,l,hk,ha,hl,hb,ht.trans sdiff_subset,hx⟩)

theorem line_in {S : Finset ℕ} {x d : ℕ} :
    line x d ⊆ S ↔ x ∈ S ∧ x+d ∈ S ∧ x+d+d ∈ S := by
  simp [line,insert_subset_iff]

theorem tile_in {S : Finset ℕ} {x d g : ℕ} :
    tile x d g ⊆ S ↔ line x d ⊆ S ∧ line (x+g) d ⊆ S ∧ line (x+g+g) d ⊆ S := by
  simp [tile,union_subset_iff]

#print axioms mem_kept
#print axioms kept_sub
#print axioms kept_mono
#print axioms kept_closed
#print axioms no_tile
#print axioms line_in
#print axioms tile_in
end Erdos688.Grid
