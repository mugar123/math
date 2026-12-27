import ChainCount

/-!
# Cuatro proyecciones en una progresión de cinco términos

Adaptación de Katz y Tao, arXiv:math/9906097, §4. Usamos los índices
0, 2, 3 y 4. Con a = x y b = x + 2d, los dos últimos valores c, f
cumplen 2c + a = 3b y f + a = 2b. La diferencia se codifica por el
propio paso d, para el que elegimos un único origen.
-/
namespace Erdos688.AP
open Finset

private def pairKey (x : ℕ → ℕ) (v : ℕ × ℕ) :=
  (x v.1 + 4*v.1, x v.2 + 2*v.2)

private def tripleKey (x : ℕ → ℕ) (w : (ℕ × ℕ) × (ℕ × ℕ)) :=
  ((x w.1.1 + 3*w.1.1, x w.1.2 + 3*w.1.2), x w.2.1 + 2*w.2.1)

private theorem tripleKey_inj (D : Finset ℕ) (x : ℕ → ℕ) :
    let V := joined D D x x
    Set.InjOn (tripleKey x) (joined V V (pairKey x) (pairKey x) : Set _) := by
  dsimp only
  rintro ⟨⟨d,e⟩,p,q⟩ hu ⟨⟨d',e'⟩,p',q'⟩ hv he
  simp only [mem_coe, mem_joined, pairKey, tripleKey, Prod.mk.injEq] at hu hv he ⊢
  -- Las igualdades lineales determinan q. Al conocer q también conocemos x q.
  have hq : q = q' := by omega
  have hxq := congrArg x hq
  omega

/-- Se pueden acotar por separado los cuatro conjuntos de valores. -/
theorem projection_five_sets (D A B C F : Finset ℕ) (x : ℕ → ℕ)
    (hx : ∀ d ∈ D, x d ∈ A ∧ x d+2*d ∈ B ∧ x d+3*d ∈ C ∧ x d+4*d ∈ F) :
    D.card ^ 4 ≤ A.card ^ 2 * B.card ^ 2 * C.card ^ 2 * F.card := by
  let V := joined D D x x
  let T := joined V V (pairKey x) (pairKey x)
  have ha : ∀ d ∈ D, x d ∈ A := fun d hd => (hx d hd).1
  have hf : ∀ v ∈ V, pairKey x v ∈ F ×ˢ B := by
    intro v hv
    obtain ⟨⟨hd,he⟩,_⟩ := mem_joined.mp hv
    exact mem_product.mpr ⟨(hx _ hd).2.2.2, (hx _ he).2.1⟩
  have ht : T.card ≤ ((C ×ˢ C) ×ˢ B).card := by
    refine card_le_card_of_injOn (tripleKey x) ?_ (tripleKey_inj D x)
    intro w hw
    obtain ⟨⟨hu,hv⟩,_⟩ := mem_joined.mp hw
    obtain ⟨⟨hd,he⟩,_⟩ := mem_joined.mp hu
    have hp := (mem_joined.mp hv).1.1
    exact mem_product.mpr ⟨mem_product.mpr ⟨(hx _ hd).2.2.1, (hx _ he).2.2.1⟩,
      (hx _ hp).2.1⟩
  calc
    _ = (D.card ^ 2) ^ 2 := by ring
    _ ≤ (A.card * V.card) ^ 2 := Nat.pow_le_pow_left (joined_lower ha) _
    _ = A.card ^ 2 * V.card ^ 2 := mul_pow _ _ _
    _ ≤ A.card ^ 2 * ((F ×ˢ B).card * T.card) := Nat.mul_le_mul_left _ (joined_lower hf)
    _ ≤ A.card ^ 2 * ((F ×ˢ B).card * ((C ×ˢ C) ×ˢ B).card) :=
      Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ ht)
    _ = _ := by simp only [card_product]; ring

/-- Basta que estén presentes cuatro de los cinco términos para cada paso. -/
theorem projection_five (D A : Finset ℕ)
    (h : ∀ d ∈ D, ∃ x : ℕ, x ∈ A ∧ x+2*d ∈ A ∧ x+3*d ∈ A ∧ x+4*d ∈ A) :
    D.card ^ 4 ≤ A.card ^ 7 := by
  choose! x hx using h
  simpa only [show A.card ^ 2 * A.card ^ 2 * A.card ^ 2 * A.card = A.card ^ 7 by ring]
    using projection_five_sets D A A A A x hx

#print axioms projection_five_sets
#print axioms projection_five
end Erdos688.AP
