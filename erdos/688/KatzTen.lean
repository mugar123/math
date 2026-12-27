import KatzFive

/-!
# Diez términos y el exponente 7/12

Iteración de Katz y Tao, arXiv:math/0102135, §3. Trabajamos en las fibras de
ν(d,e) = x(d) + 8d − 3e para parejas con x(d) = x(e). La media aritmética
ponderada permite sumar sobre todas las fibras con constante uno.
-/

namespace Erdos688.AP
open Finset

private theorem amTwo (a b : ℕ) : 4*(a*b) ≤ (a+b)^2 := by
  nlinarith [sq_nonneg ((a : ℤ) - b)]

private theorem amFour (a b c d : ℕ) : 4^4*(a*b*(c*d)) ≤ (a+b+(c+d))^4 := by
  calc
    _ = 4^2*(4*(a*b)*(4*(c*d))) := by ring
    _ ≤ 4^2*((a+b)^2*(c+d)^2) := Nat.mul_le_mul_left _
      (Nat.mul_le_mul (amTwo a b) (amTwo c d))
    _ = (4*((a+b)*(c+d)))^2 := by ring
    _ ≤ ((a+b+(c+d))^2)^2 := Nat.pow_le_pow_left (amTwo _ _) _
    _ = _ := by ring

private theorem amSeven (a b c d : ℕ) :
    7^7*(a^2*b^2*c^2*d) ≤ (2*a+2*b+2*c+d)^7 := by
  let s := 2*a+2*b+2*c+d
  by_cases hs : s = 0
  · dsimp [s] at hs
    simp [show a = 0 by omega]
  apply Nat.le_of_mul_le_mul_left _ (show 0 < 8^8*s by positivity)
  have he : 7*a+7*a+(7*b+7*b)+(7*c+7*c+(7*d+s)) = 8*s := by unfold s; ring
  calc
    _ = 4^4 * (4^4*(7*a*(7*a)*(7*b*(7*b))) * (4^4*(7*c*(7*c)*(7*d*s)))) := by ring
    _ ≤ 4^4 * ((7*a+7*a+(7*b+7*b))^4 * (7*c+7*c+(7*d+s))^4) :=
      Nat.mul_le_mul_left _ (Nat.mul_le_mul (amFour ..) (amFour ..))
    _ = (4*((7*a+7*a+(7*b+7*b))*(7*c+7*c+(7*d+s))))^4 := by
      rw [mul_pow, mul_pow]
    _ ≤ ((7*a+7*a+(7*b+7*b)+(7*c+7*c+(7*d+s)))^2)^4 :=
      Nat.pow_le_pow_left (amTwo _ _) _
    _ = _ := by rw [he]; change ((8*s)^2)^4 = _ * s^7; ring

private abbrev Pair := ℕ × ℕ
private def mark (x : ℕ → ℕ) (u : Pair) : ℤ := (x u.1 : ℤ) + 8*u.1 - 3*u.2
private def slice (V : Finset Pair) (x : ℕ → ℕ) (y : ℤ) :=
  V.filter fun u => mark x u = y
private def valAt (x : ℕ → ℕ) (j : ℕ) (u : Pair) := x u.1 + j*u.1
private def width (V : Finset Pair) (x : ℕ → ℕ) (j : ℕ) (y : ℤ) :=
  ((slice V x y).image (valAt x j)).card

private theorem slice_bound (V : Finset Pair) (x : ℕ → ℕ) (y : ℤ) :
    (slice V x y).card ^ 4 ≤
      width V x 2 y ^ 2 * width V x 4 y ^ 2 * width V x 5 y ^ 2 * width V x 6 y := by
  let S := slice V x y
  have hc : (S.image Prod.fst).card = S.card := by
    refine card_image_of_injOn ?_
    rintro ⟨d,e⟩ hu ⟨d',e'⟩ hv he
    change d = d' at he
    subst d'
    have h := (mem_filter.mp hu).2.trans (mem_filter.mp hv).2.symm
    simp only [mark] at h
    simp only [Prod.mk.injEq, true_and]
    omega
  change S.card ^ 4 ≤ _
  rw [← hc]
  apply projection_five_sets _ _ _ _ _ (fun d => x d + 2*d)
  intro d hd
  obtain ⟨⟨d,e⟩,hu,rfl⟩ := mem_image.mp hd
  refine ⟨mem_image.mpr ⟨(d,e),hu,rfl⟩, mem_image.mpr ⟨(d,e),hu,?_⟩,
    mem_image.mpr ⟨(d,e),hu,?_⟩, mem_image.mpr ⟨(d,e),hu,?_⟩⟩ <;>
    dsimp [valAt] <;> omega

private theorem slice_card (D A : Finset ℕ) (x : ℕ → ℕ)
    (hx : ∀ d ∈ D, ∀ j : ℕ, j < 10 → x d+j*d ∈ A) (y : ℤ) :
    (slice (joined D D x x) x y).card ≤ A.card := by
  refine card_le_card_of_injOn (valAt x 8) ?_ ?_
  · intro u hu
    exact hx _ (mem_joined.mp (mem_filter.mp hu).1).1.1 8 (by decide)
  rintro ⟨d,e⟩ hu ⟨p,q⟩ hv he
  obtain ⟨hu₁,hu₂⟩ := mem_filter.mp hu
  obtain ⟨hv₁,hv₂⟩ := mem_filter.mp hv
  have huv := hu₂.trans hv₂.symm
  have hx := (mem_joined.mp hu₁).2
  have hy := (mem_joined.mp hv₁).2
  simp only [mark, valAt, Prod.mk.injEq] at huv hx hy he ⊢
  have heq : e = q := by omega
  have h := congrArg x heq
  omega

private theorem width_sum (D A : Finset ℕ) (x : ℕ → ℕ)
    (hx : ∀ d ∈ D, ∀ j : ℕ, j < 10 → x d+j*d ∈ A) (Y : Finset ℤ)
    (j t : ℕ) (hj : j < 10) (ht : t < 10) (f : Pair → ℤ)
    (hf : ∀ a d e : ℕ, f (a+j*d, a+t*e) = (a : ℤ) + 8*d - 3*e) :
    ∑ y ∈ Y, width (joined D D x x) x j y ≤ A.card ^ 2 := by
  calc
    _ ≤ ∑ y ∈ Y, ((A ×ˢ A).filter fun z => f z = y).card := by
      refine sum_le_sum fun y _ => ?_
      apply le_trans _ (card_image_le (f := Prod.fst))
      apply card_le_card
      intro a ha
      obtain ⟨⟨d,e⟩,hu,rfl⟩ := mem_image.mp ha
      obtain ⟨hv,hy⟩ := mem_filter.mp hu
      obtain ⟨⟨hd,he⟩,hde⟩ := mem_joined.mp hv
      change x d = x e at hde
      refine mem_image.mpr ⟨(x d+j*d,x e+t*e),mem_filter.mpr
        ⟨mem_product.mpr ⟨hx d hd j hj,hx e he t ht⟩,?_⟩,rfl⟩
      rw [← hde,hf]
      exact hy
    _ ≤ _ := by
      rw [sum_card_fiberwise_eq_card_filter, sq, ← card_product]
      exact card_filter_le _ _

private theorem mean_bound (Y : Finset ℤ) (M W : ℤ → ℕ) (N : ℕ)
    (hp : ∀ y ∈ Y, 0 < M y)
    (hm : ∀ y ∈ Y, (7*M y)^7 ≤ N^3 * W y^7)
    (hw : ∑ y ∈ Y, W y ≤ 7*N^2) :
    (∑ y ∈ Y, M y)^7 ≤ N^17 := by
  by_cases h : Y.Nonempty
  · let V := ∑ y ∈ Y, M y
    have hs : ∑ y ∈ Y, V * W y ≤ ∑ y ∈ Y, 7*N^2 * M y := by
      rw [← mul_sum, ← mul_sum, mul_comm (7*N^2)]
      exact Nat.mul_le_mul_left V hw
    obtain ⟨y,hy,he⟩ := exists_le_of_sum_le h hs
    have hp' := hp y hy
    apply Nat.le_of_mul_le_mul_left _ (show 0 < (7*M y)^7 by positivity)
    calc
      _ ≤ N^3 * W y^7 * V^7 := Nat.mul_le_mul_right _ (hm y hy)
      _ = N^3 * (V * W y)^7 := by ring
      _ ≤ N^3 * (7*N^2 * M y)^7 := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left he _)
      _ = _ := by ring
  · simp [not_nonempty_iff_eq_empty.mp h]

private theorem joined_bound (D A : Finset ℕ) (x : ℕ → ℕ)
    (hx : ∀ d ∈ D, ∀ j : ℕ, j < 10 → x d+j*d ∈ A) :
    (joined D D x x).card ^ 7 ≤ A.card ^ 17 := by
  let V := joined D D x x
  let Y := V.image (mark x)
  let M := fun y => (slice V x y).card
  let w := width V x
  let W := fun y => 2*w 2 y + 2*w 4 y + 2*w 5 y + w 6 y
  have he : ∑ y ∈ Y, M y = V.card := by
    unfold M slice
    rw [sum_card_fiberwise_eq_card_filter, filter_true_of_mem]
    exact fun u hu => mem_image_of_mem _ hu
  change V.card ^ 7 ≤ _
  rw [← he]
  apply mean_bound Y M W
  · intro y hy
    obtain ⟨u,hu,rfl⟩ := mem_image.mp hy
    exact card_pos.mpr ⟨u,mem_filter.mpr ⟨hu,rfl⟩⟩
  · intro y _
    have hm : M y ≤ A.card := slice_card D A x hx y
    calc
      _ = M y ^ 3 * (7^7 * M y ^ 4) := by ring
      _ ≤ A.card ^ 3 * (7^7 * (w 2 y ^ 2 * w 4 y ^ 2 * w 5 y ^ 2 * w 6 y)) :=
        Nat.mul_le_mul (Nat.pow_le_pow_left hm _) (Nat.mul_le_mul_left _ (slice_bound V x y))
      _ ≤ A.card ^ 3 * W y ^ 7 := Nat.mul_le_mul_left _ (amSeven ..)
  · have h₂ : ∑ y ∈ Y, w 2 y ≤ A.card^2 := width_sum D A x hx Y 2 1 (by decide)
      (by decide) (fun z => 4*(z.1 : ℤ)-3*z.2) (by intro a d e; dsimp; omega)
    have h₄ : ∑ y ∈ Y, w 4 y ≤ A.card^2 := width_sum D A x hx Y 4 3 (by decide)
      (by decide) (fun z => 2*(z.1 : ℤ)-z.2) (by intro a d e; dsimp; omega)
    have h₅ : ∑ y ∈ Y, w 5 y ≤ A.card^2 := width_sum D A x hx Y 5 5 (by decide)
      (by decide) (fun z => (8*(z.1 : ℤ)-3*z.2)/5) (by intro a d e; dsimp; omega)
    have h₆ : ∑ y ∈ Y, w 6 y ≤ A.card^2 := width_sum D A x hx Y 6 9 (by decide)
      (by decide) (fun z => (4*(z.1 : ℤ)-z.2)/3) (by intro a d e; dsimp; omega)
    simp only [W, sum_add_distrib, ← mul_sum]
    omega

/-- Progresiones de longitud diez con pasos distintos. -/
theorem projection_ten (D A : Finset ℕ)
    (h : ∀ d ∈ D, ∃ x : ℕ, ∀ j : ℕ, j < 10 → x+j*d ∈ A) :
    D.card ^ 7 ≤ A.card ^ 12 := by
  choose! x hx using h
  have ha : ∀ d ∈ D, x d ∈ A := fun d hd => by simpa using hx d hd 0 (by decide)
  apply (Nat.pow_le_pow_iff_left (n := 2) (by decide)).mp
  calc
    _ = (D.card ^ 2)^7 := by ring
    _ ≤ (A.card * (joined D D x x).card)^7 := Nat.pow_le_pow_left (joined_lower ha) _
    _ = A.card ^ 7 * (joined D D x x).card ^ 7 := mul_pow _ _ _
    _ ≤ A.card ^ 7 * A.card ^ 17 := Nat.mul_le_mul_left _ (joined_bound D A x hx)
    _ = _ := by ring

#print axioms projection_ten
end Erdos688.AP
