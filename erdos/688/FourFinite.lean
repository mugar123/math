import ThreeCenters
import ColorPairs

/-!
# Erdős 688 · Recuento ponderado de pares en cuatro colores

Los pares ordenados de primos pequeños del mismo color cuentan ocho veces.
El coste total por incidencia redundante fuera de los centros es a lo sumo 16.
-/
namespace Erdos688.Color

open PrimeBridge Peak Bands Finset

/-- El color de cada primo pequeño codifica un centro por el que pasa su clase. -/
theorem color_centers {n : ℕ} {a : ℕ → ℕ} {B : Finset ℕ}
    (hc : B.card ≤ 4) (hb : ∀ b ∈ B, b ≤ n) (ha : Located n a B) :
    ∃ χ : ℕ → Fin 4, ∀ m ≤ n, m ∉ B → ∀ i, (colorHits n a χ m i).length ≤ 2 := by
  obtain ⟨f⟩ : Nonempty (↥B ↪ Fin 4) :=
    Function.Embedding.nonempty_of_card_le (by simpa using hc)
  have pick : ∀ p : ℕ, ∃ i : Fin 4, Admissible n p → p*p ≤ n →
      ∃ b : ↥B, f b = i ∧ a p % p = b.val % p := by
    intro p
    by_cases h : Admissible n p ∧ p*p ≤ n
    · obtain ⟨b,hb',he⟩ := ha p h.1 h.2
      exact ⟨f ⟨b,hb'⟩,fun _ _ => ⟨⟨b,hb'⟩,rfl,he⟩⟩
    · exact ⟨0,fun h' h'' => (h ⟨h',h''⟩).elim⟩
  choose χ hχ using pick
  refine ⟨χ,?_⟩
  intro m hm hz i
  have nd : (colorHits n a χ m i).Nodup := (smallHits_nodup n a m).filter _
  rw [← List.toFinset_card_of_nodup nd]
  let S := (colorHits n a χ m i).toFinset
  have color : ∀ p ∈ S, Admissible n p ∧ ∃ b : ↥B, f b = i ∧ b.val % p = m % p := by
    intro p hp
    obtain ⟨h,hi⟩ := List.mem_filter.mp (List.mem_toFinset.mp hp)
    obtain ⟨⟨had,he⟩,hle⟩ := (mem_smallHits n a m p).mp h
    obtain ⟨b,hf,he'⟩ := hχ p had hle
    exact ⟨had,b,hf.trans (of_decide_eq_true hi),he'.symm.trans he⟩
  change S.card ≤ 2
  rcases S.eq_empty_or_nonempty with h | ⟨p,hp⟩
  · simp [h]
  obtain ⟨b,hf,_⟩ := (color p hp).2
  refine Centers.one_center (hb b b.property) hm (fun e => hz (e.symm ▸ b.property)) ?_
  intro q hq
  obtain ⟨had,c,hc',he'⟩ := color q hq
  have eq := f.injective (hc'.trans hf.symm)
  exact ⟨had,eq ▸ he'⟩

def sameAt (n : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin 4) (m : ℕ) :=
  ∑ i : Fin 4, pairs (colorHits n a χ m i).length

theorem sameAt_le (n : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin 4) (m : ℕ) :
    sameAt n a χ m ≤ pairs (smallHits n a m).length := by
  unfold sameAt
  have h : ∀ i : Fin 4, (colorHits n a χ m i).length ≤ (smallHits n a m).length :=
    fun i => List.length_filter_le _ _
  apply le_trans (b := ∑ i : Fin 4, (colorHits n a χ m i).length *
    ((smallHits n a m).length - 1))
  · exact sum_le_sum fun i _ => Nat.mul_le_mul_left _ (Nat.sub_le_sub_right (h i) 1)
  · rw [← Finset.sum_mul, colorHits_sum]
    exact le_rfl

theorem sameAt_cost (n : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin 4) (m : ℕ)
    (h : ∀ i, (colorHits n a χ m i).length ≤ 2) :
    sameAt n a χ m ≤ (smallHits n a m).length ∧ (smallHits n a m).length ≤ 8 := by
  constructor
  · unfold sameAt
    rw [← colorHits_sum n a χ m]
    exact sum_le_sum fun i _ => (Nat.mul_le_mul_left (colorHits n a χ m i).length
      (show (colorHits n a χ m i).length - 1 ≤ 1 by have := h i; omega)).trans
        (Nat.mul_one _).le
  · rw [← colorHits_sum n a χ m]
    apply (sum_le_sum (fun i (_ : i ∈ (univ : Finset (Fin 4))) => h i)).trans
    simp

private theorem color_cost {d s : ℕ} (h : s ≤ pairs d) (hs : s ≤ d) (hd : d ≤ 8) :
    pairs d + 7*s ≤ 16*(d-1) := by
  unfold pairs at *
  interval_cases d <;> omega

theorem weighted_local (n : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin 4) (m : ℕ)
    (h : ∀ i, (colorHits n a χ m i).length ≤ 2) :
    pairs (smallHits n a m).length + 7 * sameAt n a χ m +
      2 * ((crosses n).filter (pairHit a m)).length ≤
      16 * (total (primes n) a m - 1) := by
  obtain ⟨hs,hd⟩ := sameAt_cost n a χ m h
  have hh := color_cost (sameAt_le n a χ m) hs hd
  have he := (crosses_local n a m).trans (Nat.mul_le_mul_right _ hd)
  have hdt := split_large n a m
  by_cases hz : (smallHits n a m).length = 0
  · have := crosses_local n a m
    rw [hz, Nat.zero_mul] at this
    omega
  · omega

def weighted (n : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin 4) (m : ℕ) :=
  pairs (smallHits n a m).length + 7 * sameAt n a χ m +
    2 * ((crosses n).filter (pairHit a m)).length

theorem weighted_max (n : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin 4) (m : ℕ) :
    weighted n a χ m ≤ 8 * pairs (smallPrimes n).length + 2 * (crosses n).length := by
  have h₁ := nsmall_le n a m
  have h₂ := sameAt_le n a χ m
  have h₃ := List.length_filter_le (pairHit a m) (crosses n)
  unfold weighted
  omega

theorem weighted_sum (n : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin 4) :
    ((List.range' 1 n).map (weighted n a χ)).sum =
      pairCount n a + 7 * same n a χ + 2 * jointCount n a (crosses n) := by
  unfold weighted
  rw [List.sum_map_add, List.sum_map_add, List.sum_map_mul_left, List.sum_map_mul_left]
  rfl

theorem weighted_bound (n : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin 4) (Z : Finset ℕ)
    (h : ∀ m ≤ n, m ∉ Z → ∀ i, (colorHits n a χ m i).length ≤ 2) :
    pairCount n a + 7 * same n a χ + 2 * jointCount n a (crosses n) + 16 * n ≤
      16 * capacity n + (8 * pairs (smallPrimes n).length + 2 * (crosses n).length) * Z.card +
        16 * (holes n a).length := by
  rw [← weighted_sum]
  exact sum_outside n a _ Z 16 _ (weighted_max n a χ)
    (fun m hm hz => weighted_local n a χ m (h m hm hz))

#print axioms color_centers
#print axioms weighted_bound
end Erdos688.Color
