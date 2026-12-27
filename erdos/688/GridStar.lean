import GridSupport

/-!
# Cuatro cuadrículas con un único punto común

Las nueve posiciones de cada cuadrícula pertenecen al núcleo. Dos
cuadrículas de la misma elección solo se encuentran en su centro
de enlace. El centro puede ocupar cualquier lugar de la cuadrícula.
-/
namespace Erdos688.Grid
open Finset Energy Window PrimeBridge Bands Stair Eight Sync Peak Return

def Block (n A B T : ℕ) (e : Pair) (z : ℕ) (S : Finset ℕ) : Prop :=
  ∃ x d g : ℕ, 0 < d ∧ period e ∣ d ∧ d ≤ A*period e ∧
    period e ∣ g ∧ (T+3)*d < g ∧ n < B*g ∧
    S = tile x d g ∧ S.card = 9 ∧ z ∈ S

theorem block_at {n A B T z : ℕ} {a : ℕ → ℕ} {E Z : Finset ℕ} {I : Family} {e : Pair}
    (hn : 1 < n) (hb : 0 < B) (h : Network n a E Z A B (long n A B T) I)
    (he : e ∈ col (pool n a) I z) :
    ∃ S : Finset ℕ, Block n A B T e z S ∧ S ⊆ I e ∧ S ⊆ points n a I := by
  obtain ⟨hp,hz⟩ := mem_col.mp he
  obtain ⟨x,d,g,hd,hq,hl,hq',hg,hs,hc,hu,ht⟩ := shape hn hb h hp hz
  exact ⟨_,⟨x,d,g,hd,hq,hl,hq',hg,hs,rfl,hc,hu⟩,ht,
    fun _ hy => mem_biUnion.mpr ⟨e,hp,ht hy⟩⟩

theorem block_count {z n A B T : ℕ} {M : Finset Pair} {G : Family}
    (hc : M.card = 4) (hb : ∀ e ∈ M, Block n A B T e z (G e))
    (hd : (M : Set Pair).PairwiseDisjoint fun e => (G e).erase z) :
    (M.biUnion G).card = 33 := by
  have ht (e : Pair) (he : e ∈ M) : (G e).card = 9 ∧ z ∈ G e := by
    obtain ⟨_,_,_,_,_,_,_,_,_,_,h⟩ := hb e he
    exact h
  have hz : z ∈ M.biUnion G := by
    obtain ⟨e,he⟩ := card_pos.mp (by omega : 0 < M.card)
    exact mem_biUnion.mpr ⟨e,he,(ht e he).2⟩
  have he : (M.biUnion G).erase z = M.biUnion (fun e => (G e).erase z) := by
    ext y
    simp only [mem_erase,mem_biUnion]
    grind
  have hh : ((M.biUnion G).erase z).card = 32 := by
    rw [he,card_biUnion hd]
    calc
      _ = ∑ _e ∈ M, 8 := by
        apply sum_congr rfl
        intro e h
        rw [card_erase_of_mem (ht e h).2,(ht e h).1]
      _ = 32 := by rw [sum_const,smul_eq_mul,hc]
  rw [card_erase_of_mem hz] at hh
  omega

def Star (n A B T : ℕ) (a : ℕ → ℕ) (I : Family) (z : ℕ) : Prop :=
  ∃ M ⊆ col (pool n a) I z, Matching M ∧ M.card = 4 ∧
    ∃ G : Family, (∀ e ∈ M, Block n A B T e z (G e) ∧ G e ⊆ I e ∧ G e ⊆ points n a I) ∧
      (M : Set Pair).PairwiseDisjoint (fun e => (G e).erase z) ∧ (M.biUnion G).card = 33

theorem four_grids {n A B T z : ℕ} {a : ℕ → ℕ} {E Z : Finset ℕ} {I : Family}
    (hn : 1 < n) (hb : 0 < B) (h : Network n a E Z A B (long n A B T) I)
    (hz : z ∈ points n a I) : Star n A B T a I z := by
  obtain ⟨M,hm,hd,hc⟩ := alternatives hn h hz
  choose! G hg using fun e (he : e ∈ M) => block_at hn hb h (hm he)
  have ht : (M : Set Pair).PairwiseDisjoint fun e => (G e).erase z := by
    intro e he f hf hne
    refine disjoint_left.mpr fun w hw hv => ?_
    have hi := common hn h (mem_col.mp (hm he)).2 ((hg e he).2.1 (mem_erase.mp hw).2)
      (mem_erase.mp hw).1.symm
    have hj := common hn h (mem_col.mp (hm hf)).2 ((hg f hf).2.1 (mem_erase.mp hv).2)
      (mem_erase.mp hv).1.symm
    have hh : tags e = tags f := hi.symm.trans hj
    have hu : e.1 ∈ tags e := by simp [tags]
    exact disjoint_left.mp (hd he hf hne) hu (hh ▸ hu)
  exact ⟨M,hm,hd,hc,G,hg,ht,block_count hc (fun e he => (hg e he).1) ht⟩

#print axioms block_at
#print axioms block_count
#print axioms four_grids
end Erdos688.Grid
