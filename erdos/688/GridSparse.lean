import GridBase

/-!
# Dos aplicaciones de Roth en direcciones distintas

En una clase sin cuadrícula se cuentan los comienzos de cada
posible fila corta. No pueden formar una progresión larga.
-/
namespace Erdos688.Grid
open Finset Return

def rows (S : Finset ℕ) (Q k : ℕ) : Finset ℕ :=
  S.filter fun x => line x (k*Q) ⊆ S

theorem mem_rows {x k Q : ℕ} {S : Finset ℕ} :
    x ∈ rows S Q k ↔ line x (k*Q) ⊆ S := by
  simp [rows,line_in]

theorem rows_sum (S : Finset ℕ) (Q A : ℕ) :
    S.card ≤ (missed S A Q).card + ∑ k ∈ Icc 1 A, (rows S Q k).card := by
  classical
  have hh : S ⊆ missed S A Q ∪ (Icc 1 A).biUnion (rows S Q) := by
    intro x hx
    by_cases h : Step S Q A x
    · obtain ⟨k,hk,ha,h₁,h₂⟩ := h
      exact mem_union_right _ (mem_biUnion.mpr ⟨k,mem_Icc.mpr ⟨hk,ha⟩,
        mem_rows.mpr (line_in.mpr ⟨hx,h₁,h₂⟩)⟩)
    · exact mem_union_left _ (mem_filter.mpr ⟨hx,h⟩)
  exact (card_le_card hh).trans ((card_union_le _ _).trans
    (Nat.add_le_add_left card_biUnion_le _))

theorem sparse_grid {S : Finset ℕ} {n Q R D A B : ℕ}
    (ha : RothBlock D A) (hb : RothBlock (A*D) B)
    (hs : ∀ x ∈ S, x ≤ n) (hq : 0 < Q) (hr : 0 < R)
    (he : ∀ x ∈ S, ∀ y ∈ S, x % Q = y % Q)
    (h : ∀ x k l : ℕ, 0 < k → k ≤ A → 0 < l → l ≤ B →
      ¬tile x (k*Q) (l*(Q*R)) ⊆ S) :
    D*S.card ≤ n / Q + A + (n / Q + R*B) := by
  classical
  have key (T : Finset ℕ) (ht : T ⊆ S) {U V L : ℕ} (hu : RothBlock U V) (hl : 0 < L)
      (hm : ∀ x ∈ T, ¬Step T (Q*L) V x) :
      U*T.card ≤ n / Q + L*V :=
    dilate_class hu (fun x hx => hs x (ht hx)) hq hl
      (fun x hx y hy => he x (ht hx) y (ht hy)) hm
  have hm : D*(missed S A Q).card ≤ n / Q + A := by
    have hh := key (missed S A Q) (filter_subset _ _) ha Nat.one_pos
    rw [mul_one,one_mul] at hh
    apply hh
    rintro x hx ⟨k,hk,hb',hy,hz⟩
    exact (mem_filter.mp hx).2 ⟨k,hk,hb',(mem_filter.mp hy).1,(mem_filter.mp hz).1⟩
  have hf (k : ℕ) (hk : k ∈ Icc 1 A) : A*D*(rows S Q k).card ≤ n / Q + R*B := by
    apply key _ (filter_subset _ _) hb hr
    rintro x hx ⟨l,hl,hb',hy,hz⟩
    exact h x k l (mem_Icc.mp hk).1 (mem_Icc.mp hk).2 hl hb'
      (tile_in.mpr ⟨mem_rows.mp hx,mem_rows.mp hy,mem_rows.mp hz⟩)
  have ht := sum_le_sum hf
  rw [← mul_sum, mul_assoc A, sum_const, Nat.card_Icc, Nat.add_sub_cancel, smul_eq_mul] at ht
  have hh := Nat.mul_le_mul_left D (rows_sum S Q A)
  rw [mul_add] at hh
  exact hh.trans (Nat.add_le_add hm (Nat.le_of_mul_le_mul_left ht ha.1))

theorem discarded_grid {S : Finset ℕ} {n Q R D A B : ℕ}
    (ha : RothBlock D A) (hb : RothBlock (A*D) B)
    (hs : ∀ x ∈ S, x ≤ n) (hq : 0 < Q) (hr : 0 < R)
    (he : ∀ x ∈ S, ∀ y ∈ S, x % Q = y % Q) :
    D*(S \ kept Q A R B S).card ≤ n / Q + A + (n / Q + R*B) :=
  sparse_grid ha hb (fun x hx => hs x (mem_sdiff.mp hx).1) hq hr
    (fun x hx y hy => he x (mem_sdiff.mp hx).1 y (mem_sdiff.mp hy).1)
    (no_tile Q A R B S)

#print axioms mem_rows
#print axioms rows_sum
#print axioms sparse_grid
#print axioms discarded_grid
end Erdos688.Grid
