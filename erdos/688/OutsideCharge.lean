import OutsideProducts
import Mathlib.Data.Nat.Cast.Order.Field
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Push

/-!
# Coste de las excepciones grandes

Cada primo excepcional p ≤ n puede destruir a lo sumo 2n/p
huecos. Se cobra una sola vez por primo aunque haya repeticiones.
-/
namespace Erdos688.Outside
open Finset PrimeBridge

noncomputable def holes (n : ℕ) (P : Finset ℕ) (c : ℕ → ℕ) :=
  (Icc 1 n).filter fun x => ∀ p ∈ P, x%p ≠ c p%p

noncomputable def weight (E : Finset ℕ) : ℝ := ∑ p ∈ E, (1:ℝ)/p

variable {r : Bool} {n a Z p : ℕ} {P : Finset ℕ} {c : ℕ → ℕ}

theorem finite_price (F : Finset Pair) (hz : Z ≤ n)
    (hP : ∀ p ∈ P, p.Prime ∧ p ≤ n)
    (hF : ∀ u ∈ F, Valid r n a Z P c u) :
    F.card ≤ (holes n P c).card +
      ∑ p ∈ exceptions r n a Z P c, (classMembers n p (c p)).length := by
  classical
  let E := exceptions r n a Z P c
  let row := fun p => (classMembers n p (c p)).toFinset
  have hc : (F.image (point r n a)).card = F.card :=
    card_image_of_injOn fun _ hu _ hv he => point_unique hz (hF _ hu) (hF _ hv) he
  have hsub : F.image (point r n a) ⊆ holes n P c ∪ E.biUnion row := by
    intro x hx
    obtain ⟨u,hu,rfl⟩ := mem_image.mp hx
    have hu' := hF u hu
    have hi := point_in hu'
    by_cases h : ∀ p ∈ P, point r n a u % p ≠ c p % p
    · exact mem_union_left _ (mem_filter.mpr ⟨hi,h⟩)
    push Not at h
    obtain ⟨p,hp,he⟩ := h
    obtain ⟨hpr,hpn⟩ := hP p hp
    exact mem_union_right _ (mem_biUnion.mpr
      ⟨p,active_large hu' hp hpr hpn he,List.mem_toFinset.mpr
        ((mem_classMembers ..).mpr ⟨mem_Icc.mp hi,he.symm⟩)⟩)
  have he : (E.biUnion row).card ≤ ∑ p ∈ E, (classMembers n p (c p)).length :=
    card_biUnion_le.trans (sum_le_sum fun _ _ => List.toFinset_card_le _)
  rw [← hc]
  exact ((card_le_card hsub).trans (card_union_le _ _)).trans (Nat.add_le_add_left he _)

theorem one_price (x : ℕ) (hp : p.Prime) (hpn : p ≤ n) :
    ((classMembers n p x).length : ℝ) ≤ (2:ℝ)*n*(1/(p:ℝ)) := by
  have h := (Nat.cast_le (α:=ℝ)).mpr (class_upper n p x hp.pos)
  have hl : n+p-1 ≤ 2*n := by omega
  have hu := (Nat.cast_le (α:=ℝ)).mpr hl
  have hz : (0:ℝ) ≤ p := Nat.cast_nonneg _
  rw [Nat.cast_mul,Nat.cast_ofNat] at hu
  rw [mul_one_div]
  exact h.trans (Nat.cast_div_le.trans (div_le_div_of_nonneg_right hu hz))

theorem price_bound (F : Finset Pair) (hz : Z ≤ n)
    (hP : ∀ p ∈ P, p.Prime ∧ p ≤ n)
    (hF : ∀ u ∈ F, Valid r n a Z P c u) :
    (F.card : ℝ) ≤ (holes n P c).card + 2*n*weight (exceptions r n a Z P c) := by
  classical
  have he := (Nat.cast_le (α:=ℝ)).mpr (finite_price F hz hP hF)
  rw [Nat.cast_add,Nat.cast_sum] at he
  unfold weight
  rw [mul_sum]
  refine he.trans (add_le_add le_rfl ?_)
  apply sum_le_sum
  intro p hp
  have ht := hP p (mem_filter.mp hp).1
  exact one_price _ ht.1 ht.2

#print axioms finite_price
#print axioms one_price
#print axioms price_bound
end Erdos688.Outside
