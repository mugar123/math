import PrimeBridge
import Mathlib.Data.Nat.ModEq
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Order.Interval.Finset.Nat

/-!
# Distancias a un centro exterior

En la orientación 'false' el centro es -a y en 'true' es a+n+1.
En ambos casos las distancias son exactamente los enteros de (a,a+n].
Las clases siempre se dan en la coordenada original de posiciones.
-/
namespace Erdos688.Outside
open Finset

def place (r : Bool) (n a d : ℕ) :=
  if r then a+n+1-d else d-a

def mark (r : Bool) (n a p c d : ℕ) : Prop :=
  if r then (d+c ≡ a+n+1 [MOD p]) else (d ≡ a+c [MOD p])

abbrev fixedAt (r : Bool) (n a p c : ℕ) := mark r n a p c 0

variable {r : Bool} {n a p c d d' : ℕ}

theorem place_in (hd : d ∈ Ioc a (a+n)) : place r n a d ∈ Icc 1 n := by
  obtain ⟨hl,hu⟩ := mem_Ioc.mp hd
  rw [mem_Icc]
  cases r <;> simp only [place, Bool.false_eq_true, ite_false, ite_true] <;> omega

theorem place_inj (hd : d ∈ Ioc a (a+n)) (hd' : d' ∈ Ioc a (a+n))
    (he : place r n a d = place r n a d') : d=d' := by
  obtain ⟨hl,hu⟩ := mem_Ioc.mp hd
  obtain ⟨hl',hu'⟩ := mem_Ioc.mp hd'
  cases r <;> simp only [place, Bool.false_eq_true, ite_false, ite_true] at he <;> omega

theorem place_bij (r : Bool) (n a : ℕ) :
    (Ioc a (a+n)).image (place r n a) = Icc 1 n := by
  ext x
  constructor
  · intro hx
    obtain ⟨u,hu,rfl⟩ := mem_image.mp hx
    exact place_in hu
  · intro hx
    obtain ⟨hl,hu⟩ := mem_Icc.mp hx
    cases r with
    | false =>
      exact mem_image.mpr ⟨a+x,mem_Ioc.mpr (by omega),by simp [place]⟩
    | true =>
      exact mem_image.mpr ⟨a+n+1-x,mem_Ioc.mpr (by omega),by simp [place]; omega⟩

theorem mark_iff (hd : d ∈ Ioc a (a+n)) :
    mark r n a p c d ↔ place r n a d % p = c % p := by
  obtain ⟨hl,hu⟩ := mem_Ioc.mp hd
  cases r with
  | false =>
    change d ≡ a+c [MOD p] ↔ d-a ≡ c [MOD p]
    have he : a+(d-a) = d := by omega
    constructor
    · intro h
      exact Nat.ModEq.add_left_cancel' a (by rw [he]; exact h)
    · intro h
      simpa only [he] using h.add_left a
  | true =>
    change d+c ≡ a+n+1 [MOD p] ↔ a+n+1-d ≡ c [MOD p]
    have he : d+(a+n+1-d) = a+n+1 := by omega
    constructor
    · intro h
      exact Nat.ModEq.add_left_cancel' d (by rw [he]; exact h.symm)
    · intro h
      simpa only [he] using (h.add_left d).symm

theorem mark_move (hd : d ≡ d' [MOD p]) :
    mark r n a p c d ↔ mark r n a p c d' := by
  cases r with
  | false => exact ⟨fun h => hd.symm.trans h,fun h => hd.trans h⟩
  | true => exact ⟨fun h => (hd.add_right c).symm.trans h,
                    fun h => (hd.add_right c).trans h⟩

theorem mark_same (h : mark r n a p c d) (h' : mark r n a p c d') :
    d ≡ d' [MOD p] := by
  cases r with
  | false =>
    change d ≡ a+c [MOD p] at h
    change d' ≡ a+c [MOD p] at h'
    exact h.trans h'.symm
  | true =>
    change d+c ≡ a+n+1 [MOD p] at h
    change d'+c ≡ a+n+1 [MOD p] at h'
    exact Nat.ModEq.add_right_cancel' c (h.trans h'.symm)

theorem mark_at_center (h : fixedAt r n a p c) :
    mark r n a p c d ↔ p ∣ d :=
  ⟨fun hd => Nat.modEq_zero_iff_dvd.mp (mark_same hd h),
   fun hd => (mark_move (Nat.modEq_zero_iff_dvd.mpr hd)).mpr h⟩

#print axioms place_bij
#print axioms mark_iff
#print axioms mark_at_center
end Erdos688.Outside
