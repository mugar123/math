import ReturnBlock

/-!
# Bloques de índices y escalas variables

Para cada clase de módulo P se puede escoger una dilatación R.
Al sumar sobre los restos módulo R se pierde como máximo un bloque
de B índices por resto.
-/
namespace Erdos688.Return
open Finset

theorem single_class {S : Finset ℕ} {n Q B D : ℕ} (hb : RothBlock D B)
    (hs : ∀ x ∈ S, x ≤ n) (_hQ : 0 < Q)
    (he : ∀ x ∈ S, ∀ y ∈ S, x % Q = y % Q)
    (h : ∀ x ∈ S, ¬Step S Q B x) : D*S.card ≤ n / Q + B := by
  let f := fun x : ℕ => x / Q / B
  let T := range (n / Q / B + 1)
  have ht : Set.MapsTo f S T := by
    intro x hx
    exact mem_range.mpr (Nat.lt_succ_of_le (Nat.div_le_div_right (Nat.div_le_div_right (hs x hx))))
  have hw (b : ℕ) : D*(S.filter fun x => f x = b).card ≤ B := by
    let F := S.filter fun x => f x = b
    by_cases hF : F.Nonempty
    · obtain ⟨y,hy⟩ := hF
      let g := fun x : ℕ => x / Q % B
      refine one_block hb h (filter_subset _ _) (y%Q + B*b*Q) g ?_
      intro x hx
      obtain ⟨hxs,hxb⟩ := mem_filter.mp hx
      refine ⟨Nat.mod_lt _ hb.1, ?_⟩
      change x/Q/B = b at hxb
      unfold g
      rw [← hxb, ← he x hxs y (mem_filter.mp hy).1, add_assoc, ← add_mul,
        Nat.div_add_mod, mul_comm _ Q, Nat.mod_add_div]
    · change D*F.card ≤ B
      simp [not_nonempty_iff_eq_empty.mp hF]
  rw [card_eq_sum_card_fiberwise ht, mul_sum]
  calc
    _ ≤ ∑ _b ∈ T, B := sum_le_sum fun b _ => hw b
    _ = n/Q/B*B+B := by simp [T,add_mul]
    _ ≤ _ := Nat.add_le_add_right (Nat.div_mul_le_self _ _) _

theorem dilate_class {S : Finset ℕ} {n P R B D : ℕ} (hb : RothBlock D B)
    (hs : ∀ x ∈ S, x ≤ n) (hP : 0 < P) (hR : 0 < R)
    (he : ∀ x ∈ S, ∀ y ∈ S, x % P = y % P)
    (h : ∀ x ∈ S, ¬Step S (P*R) B x) : D*S.card ≤ n / P + R*B := by
  let f := fun x : ℕ => x / P % R
  have ht : Set.MapsTo f S (range R) := fun _ _ => mem_range.mpr (Nat.mod_lt _ hR)
  have hw (r : ℕ) : D*(S.filter fun x => f x = r).card ≤ n/(P*R) + B := by
    refine single_class hb (fun x hx => hs x (mem_filter.mp hx).1) (Nat.mul_pos hP hR) ?_ ?_
    · intro x hx y hy
      obtain ⟨hx1,hx2⟩ := mem_filter.mp hx
      obtain ⟨hy1,hy2⟩ := mem_filter.mp hy
      rw [Nat.mod_mul, Nat.mod_mul, he x hx1 y hy1,
        show x / P % R = y / P % R from hx2.trans hy2.symm]
    · rintro x hx ⟨k,hk,hb',hy,hz⟩
      exact h x (mem_filter.mp hx).1 ⟨k,hk,hb',(mem_filter.mp hy).1,(mem_filter.mp hz).1⟩
  rw [card_eq_sum_card_fiberwise ht,mul_sum]
  calc
    _ ≤ ∑ _r ∈ range R, (n/(P*R) + B) := sum_le_sum fun r _ => hw r
    _ = R*(n/P/R)+R*B := by simp [Nat.div_div_eq_div_mul,mul_add]
    _ ≤ _ := Nat.add_le_add_right (Nat.mul_div_le _ _) _

#print axioms single_class
#print axioms dilate_class
end Erdos688.Return
