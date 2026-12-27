import Rectangle
import concentracion.Centers
import Perturbation

/-!
# Erdős 688 · Recuento por bandas fuera de un conjunto excepcional

A diferencia del enfoque que usa solo los pares pequeños, contamos también
las incidencias de la primera banda pequeña con una banda de primos grandes.
-/
namespace Erdos688.Bands

open PrimeBridge Peak Finset

/-- Todos los residuos pequeños pasan por alguno de los centros de B. -/
def Located (n : ℕ) (a : ℕ → ℕ) (B : Finset ℕ) : Prop :=
  ∀ p : ℕ, Admissible n p → p*p ≤ n → ∃ b ∈ B, a p % p = b % p

theorem hits_outside {n m : ℕ} {a : ℕ → ℕ} {B : Finset ℕ}
    (hb : ∀ b ∈ B, b ≤ n) (ha : Located n a B) (hm : m ≤ n) (hmb : m ∉ B) :
    (smallHits n a m).length ≤ 2 * B.card := by
  let S := (smallHits n a m).toFinset
  let U := fun b : ℕ => S.filter (fun p => b % p = m % p)
  have incl : S ⊆ B.biUnion U := by
    intro p hp
    obtain ⟨⟨had,he⟩,hle⟩ := (mem_smallHits n a m p).mp (List.mem_toFinset.mp hp)
    obtain ⟨b,hb',he'⟩ := ha p had hle
    exact mem_biUnion.mpr ⟨b,hb',mem_filter.mpr ⟨hp,he'.symm.trans he⟩⟩
  have two : ∀ b ∈ B, (U b).card ≤ 2 := by
    intro b hb'
    refine Centers.one_center (hb b hb') hm (fun e => hmb (e.symm ▸ hb')) ?_
    intro p hp
    obtain ⟨hp',he⟩ := mem_filter.mp hp
    exact ⟨((mem_smallHits n a m p).mp (List.mem_toFinset.mp hp')).1.1,he⟩
  rw [← List.toFinset_card_of_nodup (smallHits_nodup n a m)]
  exact (card_le_card incl).trans (card_biUnion_le.trans
    ((sum_le_sum two).trans (by simp [Nat.mul_comm])))

/-- El daño al corregir las excepciones se mide en capacidad. -/
theorem move_to_centers {n : ℕ} {a : ℕ → ℕ} {B : Finset ℕ} {ps : List ℕ}
    (hb : B.Nonempty) (ha : Covers n a)
    (hex : ∀ p : ℕ, Admissible n p → p*p ≤ n → (∀ b ∈ B, a p % p ≠ b % p) → p ∈ ps) :
    ∃ a', Located n a' B ∧ (holes n a').length ≤ exceptionCost n ps := by
  obtain ⟨b,hb⟩ := hb
  let a' := fun p => if p ∈ ps then b else a p
  refine ⟨a',?_,holes_le_exceptionCost ha ?_⟩
  · intro p hp hle
    by_cases h : p ∈ ps
    · exact ⟨b,hb,by simp [a',h]⟩
    · simp only [a',h,ite_false]
      by_contra! hno
      exact h (hex p hp hle hno)
  · intro p _ hne
    by_contra h
    exact hne (by simp [a',h])

/-- Cota de cualquier recuento puntual f, a coste K por incidencia redundante.
    El conjunto Z recoge los puntos donde solo conocemos la cota trivial M. -/
theorem sum_outside (n : ℕ) (a : ℕ → ℕ) (f : ℕ → ℕ) (Z : Finset ℕ) (K M : ℕ)
    (hmax : ∀ m, f m ≤ M)
    (h : ∀ m ≤ n, m ∉ Z → f m ≤ K * (total (primes n) a m - 1)) :
    ((List.range' 1 n).map f).sum + K*n ≤
      K * capacity n + M * Z.card + K * (holes n a).length := by
  let t := total (primes n) a
  have step : ∀ m ≤ n, f m + K ≤ K * t m +
      M * (if m ∈ Z then 1 else 0) + K * (if t m == 0 then 1 else 0) := by
    intro m hm
    have ht : K ≤ K*t m + K * (if t m == 0 then 1 else 0) := by
      by_cases hz : t m = 0
      · simp [hz]
      · exact le_add_right (by simpa using Nat.mul_le_mul_left K (Nat.pos_of_ne_zero hz))
    by_cases hz : m ∈ Z
    · rw [ite_eq_left hz, Nat.mul_one]
      have := hmax m
      omega
    · have h' : f m ≤ K * (t m - 1) := h m hm hz
      by_cases ht' : t m = 0
      · simp [ht'] at h'
        omega
      · have hk : K * (t m - 1) + K = K * t m := by
          rw [← Nat.mul_succ, show (t m - 1).succ = t m by omega]
        omega
  have aux (xs : List ℕ) (hx : ∀ m ∈ xs, m ≤ n) :
      (xs.map f).sum + K*xs.length ≤ K * (xs.map t).sum +
      M * (xs.filter fun m => decide (m ∈ Z)).length +
      K * (xs.filter fun m => t m == 0).length := by
    induction xs with
    | nil => simp
    | cons m xs ih =>
      have hh := step m (hx _ (by simp))
      have hi := ih fun y hy => hx y (List.mem_cons_of_mem _ hy)
      by_cases he : m ∈ Z <;> by_cases ht : t m == 0 <;>
        simp [he,ht,Nat.mul_add,Nat.mul_succ] at hh ⊢ <;> omega
  have hc : ((List.range' 1 n).filter fun m => decide (m ∈ Z)).length ≤ Z.card := by
    rw [← List.toFinset_card_of_nodup ((List.nodup_range' 1).filter _)]
    exact card_le_card fun m hm =>
      of_decide_eq_true (List.mem_filter.mp (List.mem_toFinset.mp hm)).2
  have he := aux (List.range' 1 n) fun m hm => by have := List.mem_range'_1.mp hm; omega
  rw [List.length_range'] at he
  exact he.trans (Nat.add_le_add_right (Nat.add_le_add
    (Nat.mul_le_mul_left _ (incidences_le_capacity n a)) (Nat.mul_le_mul_left _ hc)) _)

theorem nsmall_le (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :
    pairs (smallHits n a m).length ≤ pairs (smallPrimes n).length := by
  rw [smallHits_eq]
  have h : (hits (smallPrimes n) a m).length ≤ (smallPrimes n).length :=
    List.length_filter_le _ _
  exact Nat.mul_le_mul h (Nat.sub_le_sub_right h _)

theorem split_large (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :
    (smallHits n a m).length +
      ((hits (primes n) a m).filter (fun q => n < q*q)).length = total (primes n) a m := by
  unfold total smallHits
  induction hits (primes n) a m with
  | nil => rfl
  | cons p xs ih =>
    by_cases h : n < p*p
    · simp [h, Nat.not_le.mpr h]; omega
    · simp [h, Nat.le_of_not_gt h, ih, Nat.succ_add]

theorem rect_local (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :
    ((rect n).filter (pairHit a m)).length ≤
      (smallHits n a m).length * (total (primes n) a m - (smallHits n a m).length) := by
  rw [rect_hits, ← split_large n a m, Nat.add_sub_cancel_left]
  apply Nat.mul_le_mul
  · rw [smallHits_eq]
    exact (List.filter_sublist.filter _).length_le
  · apply (List.Nodup.sublist List.filter_sublist
      (List.Nodup.sublist List.filter_sublist (primes_nodup n))).length_le_of_subset
    intro p hp
    obtain ⟨h,he⟩ := List.mem_filter.mp hp
    obtain ⟨hm,hgt⟩ := List.mem_filter.mp h
    exact List.mem_filter.mpr ⟨List.mem_filter.mpr ⟨hm,he⟩,decide_eq_true
      (of_decide_eq_true hgt).1⟩

theorem square_and_rect (n : ℕ) (a : ℕ → ℕ) (Z : Finset ℕ) (K : ℕ)
    (h : ∀ m ≤ n, m ∉ Z → (smallHits n a m).length ≤ K) :
    pairCount n a + jointCount n a (rect n) + K*n ≤
      K*capacity n + (pairs (smallPrimes n).length + (rect n).length)*Z.card +
      K * (holes n a).length := by
  unfold pairCount jointCount
  rw [← List.sum_map_add]
  refine sum_outside n a _ Z K _ (fun m => Nat.add_le_add (nsmall_le n a m)
    (List.length_filter_le _ _)) ?_
  intro m hm hz
  have ht := split_large n a m
  have hd := h m hm hz
  apply (Nat.add_le_add_left (rect_local n a m) _).trans
  unfold pairs
  rw [← Nat.mul_add]
  by_cases hh : (smallHits n a m).length = 0
  · simp [hh]
  · exact Nat.mul_le_mul hd (by omega)

#print axioms hits_outside
#print axioms move_to_centers
#print axioms square_and_rect
end Erdos688.Bands
