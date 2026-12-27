import ChainCount
import Steps

/-!
# Proyecciones para un patrón que se obtiene aplicando Roth dos veces

Los índices 0, h, 2h, k, 2k, ℓ con h + ℓ = 2k y 0 < h < k
admiten el recuento del §3 de Katz y Tao, arXiv:math/0102135.
-/
namespace Erdos688.AP
open Finset

def SixAt (A : Finset ℕ) (h k l d : ℕ) : Prop :=
  ∃ x ∈ A, x+h*d ∈ A ∧ x+2*h*d ∈ A ∧ x+k*d ∈ A ∧ x+2*k*d ∈ A ∧ x+l*d ∈ A

private abbrev Pt := ℕ × ℕ
private def key (x : ℕ → ℕ) (a b : ℕ) (v : Pt) :=
  (x v.1+a*v.1,x v.2+b*v.2)
private def top (x : ℕ → ℕ) (h : ℕ) (v : Pt) := x v.1 + h*v.1

private theorem eq_key {D : Finset ℕ} {x : ℕ → ℕ} {h k l : ℕ}
    (hl : h+l = 2*k) {v : Pt} (hv : v ∈ joined D D x x) :
    k*((key x (2*h) l v).1+(key x (2*h) l v).2) =
      h*(key x (2*k) k v).1+l*(key x (2*k) k v).2 := by
  have he : x v.1 = x v.2 := (mem_joined.mp hv).2
  simp only [key, he]
  linear_combination (x v.2) * hl.symm

private theorem top_inj {D : Finset ℕ} {x : ℕ → ℕ} {h l : ℕ}
    (hh : 0 < h) (hl : 0 < l) {v w : Pt} (hv : v ∈ joined D D x x)
    (hw : w ∈ joined D D x x) (ht : top x h v = top x h w)
    (he : (key x (2*h) l v).1+(key x (2*h) l v).2 =
          (key x (2*h) l w).1+(key x (2*h) l w).2) : v = w := by
  have hv' : x v.1 = x v.2 := (mem_joined.mp hv).2
  have hw' : x w.1 = x w.2 := (mem_joined.mp hw).2
  simp only [key, top, mul_assoc] at he ht
  have hs : v.2 = w.2 := Nat.eq_of_mul_eq_mul_left hl (by omega)
  have := congrArg x hs
  exact Prod.ext (Nat.eq_of_mul_eq_mul_left hh (by omega)) hs

private theorem keys_inj {x : ℕ → ℕ} {h k l : ℕ} (hk : h < k) (hl : 0 < l)
    {v w : Pt} (hf : key x (2*h) l v = key x (2*h) l w)
    (hg : key x (2*k) k v = key x (2*k) k w)
    (hv : x v.1 = x v.2) (hw : x w.1 = x w.2) : v = w := by
  simp only [key, Prod.mk.injEq, mul_assoc] at hf hg
  have he : v.1 = w.1 := by
    apply Nat.eq_of_mul_eq_mul_left (Nat.sub_pos_of_lt hk)
    rw [Nat.sub_mul, Nat.sub_mul]
    omega
  have := congrArg x he
  exact Prod.ext he (Nat.eq_of_mul_eq_mul_left hl (by omega))

theorem projection_six (A D : Finset ℕ) {h k l : ℕ}
    (hh : 0 < h) (hk : h < k) (hl : h+l = 2*k)
    (hd : ∀ d ∈ D, SixAt A h k l d) : D.card ^ 4 ≤ A.card ^ 7 := by
  unfold SixAt at hd
  choose! x hx using hd
  let V := joined D D x x
  let f := key x (2*h) l
  let g := key x (2*k) k
  let T := joined V V f f
  have hp : 0 < l := by omega
  have hf : ∀ v ∈ V, f v ∈ A ×ˢ A := by
    intro v hv
    obtain ⟨⟨hd,he⟩,_⟩ := mem_joined.mp hv
    exact mem_product.mpr ⟨(hx _ hd).2.2.1,(hx _ he).2.2.2.2.2⟩
  have ht : T.card ≤ ((A ×ˢ A) ×ˢ A).card := by
    refine card_le_card_of_injOn (fun z => (g z.1,top x h z.2)) ?_ ?_
    · intro z hz
      obtain ⟨⟨hu,hv⟩,_⟩ := mem_joined.mp hz
      obtain ⟨⟨hd,he⟩,_⟩ := mem_joined.mp hu
      exact mem_product.mpr ⟨mem_product.mpr ⟨(hx _ hd).2.2.2.2.1,(hx _ he).2.2.2.1⟩,
        (hx _ (mem_joined.mp hv).1.1).2.1⟩
    rintro ⟨u,v⟩ hu ⟨w,z⟩ hw he
    obtain ⟨⟨hu',hv'⟩,huv⟩ := mem_joined.mp hu
    obtain ⟨⟨hw',hz'⟩,hwz⟩ := mem_joined.mp hw
    change f u = f v at huv
    change f w = f z at hwz
    obtain ⟨hg,ht⟩ := Prod.mk.inj he
    change g u = g w at hg
    have hvz : v = z := by
      apply top_inj hh hp hv' hz' ht
      apply Nat.eq_of_mul_eq_mul_left (show 0 < k by omega)
      unfold f at huv hwz
      unfold g at hg
      rw [← huv, ← hwz, eq_key hl hu', eq_key hl hw', hg]
    exact Prod.ext (keys_inj hk hp (huv.trans ((congrArg f hvz).trans hwz.symm)) hg
      (mem_joined.mp hu').2 (mem_joined.mp hw').2) hvz
  have ha : ∀ d ∈ D, x d ∈ A := fun _ h => (hx _ h).1
  calc
    _ = (D.card ^ 2)^2 := by ring
    _ ≤ (A.card * V.card)^2 := Nat.pow_le_pow_left (joined_lower ha) _
    _ = A.card ^ 2 * V.card ^ 2 := mul_pow _ _ _
    _ ≤ A.card ^ 2 * ((A ×ˢ A).card * T.card) := Nat.mul_le_mul_left _ (joined_lower hf)
    _ ≤ A.card ^ 2 * ((A ×ˢ A).card * ((A ×ˢ A) ×ˢ A).card) :=
      Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ ht)
    _ = _ := by simp only [card_product]; ring

#print axioms projection_six
end Erdos688.AP
