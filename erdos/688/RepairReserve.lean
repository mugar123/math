import RepairGreedy
import CenterMatching

/-!
# Borrar las clases de los mayores primos y emplear la reserva al final

Al borrar m clases se pueden perder como máximo 2m posiciones. Después de
aplicar el lema voraz solo se necesita una posición por primo de reserva.
-/

namespace Erdos688.Repair
open Finset Center PrimeBridge

theorem top_card {n p : ℕ} (a : ℕ) (hp : p ∈ freePrimes n) :
    ((Icc 1 n).filter fun i => a % p = i % p).card ≤ 2 := by
  have hp' := (mem_filter.mp hp).2.pos
  have hlo := (mem_Ioc.mp (mem_filter.mp hp).1).1
  have hs : ((Icc 1 n).filter fun i => a % p = i % p) ⊆
      (classMembers n p a).toFinset := by
    intro i hi
    obtain ⟨hm,he⟩ := mem_filter.mp hi
    exact List.mem_toFinset.mpr ((mem_classMembers ..).mpr ⟨mem_Icc.mp hm,he⟩)
  refine (card_le_card hs).trans ((List.toFinset_card_le _).trans ((class_upper n p a hp').trans ?_))
  exact Nat.le_of_lt_succ ((Nat.div_lt_iff_lt_mul hp').mpr (by omega))

theorem erase_top (n : ℕ) (A : Finset ℕ) (f : ℕ → ℕ) :
    (missed (Icc 1 n) (A \ freePrimes n) f).card ≤
      (missed (Icc 1 n) A f).card + 2 * (freePrimes n).card := by
  let S := fun p => (Icc 1 n).filter fun i => f p % p = i % p
  have hs : missed (Icc 1 n) (A \ freePrimes n) f ⊆
      missed (Icc 1 n) A f ∪ (freePrimes n).biUnion S := by
    intro i hi
    obtain ⟨hx,hn⟩ := mem_missed.mp hi
    by_cases h : Hit A f i
    · obtain ⟨p,hp,he⟩ := h
      have ht : p ∈ freePrimes n :=
        Classical.byContradiction fun hbad => hn ⟨p,mem_sdiff.mpr ⟨hp,hbad⟩,he⟩
      exact mem_union_right _ (mem_biUnion.mpr ⟨p,ht,mem_filter.mpr ⟨hx,he⟩⟩)
    · exact mem_union_left _ (mem_missed.mpr ⟨hx,h⟩)
  refine (card_le_card hs).trans ((card_union_le _ _).trans (Nat.add_le_add_left ?_ _))
  calc
    _ ≤ ∑ p ∈ freePrimes n, (S p).card := card_biUnion_le
    _ ≤ ∑ _p ∈ freePrimes n, 2 := sum_le_sum (fun p hp => top_card (f p) hp)
    _ = _ := by simp [Nat.mul_comm]

theorem singles {n : ℕ} {Y : Finset ℕ} (h : Y.card ≤ (freePrimes n).card) :
    ∃ a : ℕ → ℕ, ∀ i ∈ Y, Hit (freePrimes n) a i := by
  apply paired_assignable
  refine ⟨∅,empty_subset _,fun _ => 0,?_,?_,?_⟩
  · simp
  · simp
  · simpa using h

/-- El conjunto A es el de primos de la asignación inicial y P es una franja
    adicional, disjunta tanto de A como de la reserva. -/
theorem patch {n : ℕ} {A P : Finset ℕ} (f : ℕ → ℕ)
    (hp : ∀ p ∈ P, 0 < p) (hpa : Disjoint P A) (hpt : Disjoint P (freePrimes n))
    (hbudget : rate P * (((missed (Icc 1 n) A f).card:ℝ) + 2 * (freePrimes n).card) ≤
      (freePrimes n).card) :
    ∃ g : ℕ → ℕ, ∀ i ∈ Icc 1 n, Hit ((A ∪ P) ∪ freePrimes n) g i := by
  let X := missed (Icc 1 n) (A \ freePrimes n) f
  obtain ⟨g,hg⟩ := greedy X P hp
  have hx : (X.card:ℝ) ≤ ((missed (Icc 1 n) A f).card:ℝ) + 2 * (freePrimes n).card := by
    exact_mod_cast erase_top n A f
  have hcard : (missed X P g).card ≤ (freePrimes n).card := by
    exact_mod_cast hg.trans ((mul_le_mul_of_nonneg_left hx (rate_pos P).le).trans hbudget)
  obtain ⟨a,ha⟩ := singles hcard
  let b := fun p => if p ∈ freePrimes n then a p else if p ∈ P then g p else f p
  refine ⟨b,?_⟩
  intro i hi
  by_cases h : Hit (A \ freePrimes n) f i
  · obtain ⟨p,hp',he⟩ := h
    obtain ⟨hA,hT⟩ := mem_sdiff.mp hp'
    have hP : p ∉ P := fun hmem => disjoint_left.mp hpa hmem hA
    exact ⟨p,mem_union_left _ (mem_union_left _ hA),by simpa only [b,ite_eq_right hT,ite_eq_right hP] using he⟩
  have hi' : i ∈ X := mem_missed.mpr ⟨hi,h⟩
  by_cases h' : Hit P g i
  · obtain ⟨p,hP,he⟩ := h'
    have ht := disjoint_left.mp hpt hP
    exact ⟨p,mem_union_left _ (mem_union_right _ hP),by simpa only [b,ite_eq_right ht,ite_eq_left hP] using he⟩
  obtain ⟨p,ht,he⟩ := ha i (mem_missed.mpr ⟨hi',h'⟩)
  exact ⟨p,mem_union_right _ ht,by simpa only [b,ite_eq_left ht] using he⟩

end Erdos688.Repair

