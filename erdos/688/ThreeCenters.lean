import ThreeFinite
import ExtraBand

/-!
# Erdős 688 · Tres centros arbitrarios para las clases pequeñas

Sumamos dos rectángulos disjuntos al cuadrado de primos pequeños.
Obtenemos un obstáculo cuantitativo aun para centros que dependen de n.
-/

open Filter
namespace Erdos688.Bands

open PrimeBridge Peak

def crosses (n : ℕ) := rect n ++ extraRect n

theorem crosses_length (n : ℕ) :
    (crosses n).length = (leftPrimes n).length * (rightPrimes n).length +
      (extraLeft n).length * (extraRight n).length := by
  rw [crosses, List.length_append, rect_length, extra_length]

theorem crosses_hits (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :
    ((crosses n).filter (pairHit a m)).length =
      (hits (leftPrimes n) a m).length * (hits (rightPrimes n) a m).length +
      (hits (extraLeft n) a m).length * (hits (extraRight n) a m).length := by
  rw [crosses, List.filter_append, List.length_append, rect_hits, extra_hits]

theorem crosses_local (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :
    ((crosses n).filter (pairHit a m)).length ≤
      (smallHits n a m).length * (total (primes n) a m - (smallHits n a m).length) := by
  have h₁ : (hits (leftPrimes n) a m).length ≤ (smallHits n a m).length := by
    rw [smallHits_eq]
    exact (List.filter_sublist.filter _).length_le
  have h₂ : (hits (extraLeft n) a m).length ≤ (smallHits n a m).length := by
    rw [smallHits_eq]
    exact (List.filter_sublist.filter _).length_le
  have h₃ : (hits (rightPrimes n) a m).length + (hits (extraRight n) a m).length ≤
      ((hits (primes n) a m).filter (fun q => n < q*q)).length := by
    have nd : (rightPrimes n ++ extraRight n).Nodup := List.nodup_append.mpr
      ⟨List.Nodup.sublist List.filter_sublist (primes_nodup n),
       List.Nodup.sublist List.filter_sublist (primes_nodup n),
       fun _ hu _ hv he => extra_disjoint n hu (he.symm ▸ hv)⟩
    rw [← List.length_append, hits, hits, ← List.filter_append]
    apply (List.Nodup.sublist List.filter_sublist nd).length_le_of_subset
    intro p hp
    obtain ⟨h,he⟩ := List.mem_filter.mp hp
    rcases List.mem_append.mp h with h | h <;>
      obtain ⟨hm,hgt⟩ := List.mem_filter.mp h <;>
      exact List.mem_filter.mpr ⟨List.mem_filter.mpr ⟨hm,he⟩,
        decide_eq_true (of_decide_eq_true hgt).1⟩
  rw [crosses_hits, ← split_large n a m, Nat.add_sub_cancel_left]
  refine (Nat.add_le_add (Nat.mul_le_mul_right _ h₁) (Nat.mul_le_mul_right _ h₂)).trans ?_
  rw [← Nat.mul_add]
  exact Nat.mul_le_mul_left _ h₃

theorem eventually_cross :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, 28345 * n ≤ 1000000 * jointCount n a (crosses n) := by
  filter_upwards [eventually_gt_atTop (0:ℕ), eventually_left, eventually_right, eventually_product,
    eventually_extra_strong] with n hn hl hr hs he a
  have h := rectangle_lower n a hn hl hr hs
  have := he a
  rw [crosses, jointCount_eq, List.map_append, List.sum_append,
    ← jointCount_eq, ← jointCount_eq]
  omega

theorem eventually_cross_length :
    ∀ᶠ n : ℕ in atTop, 50000 * (crosses n).length ≤ n := by
  filter_upwards [eventually_product, eventually_extra_product] with n h₁ h₂
  rw [crosses_length]
  rw [Nat.mul_assoc] at h₁ h₂
  omega

theorem square_and_crosses (n : ℕ) (a : ℕ → ℕ) (Z : Finset ℕ) (K : ℕ)
    (h : ∀ m ≤ n, m ∉ Z → (smallHits n a m).length ≤ K) :
    pairCount n a + jointCount n a (crosses n) + K*n ≤
      K*capacity n + (pairs (smallPrimes n).length + (crosses n).length)*Z.card +
      K * (holes n a).length := by
  unfold pairCount jointCount
  rw [← List.sum_map_add]
  refine sum_outside n a _ Z K _ (fun m => Nat.add_le_add (nsmall_le n a m)
    (List.length_filter_le _ _)) ?_
  intro m hm hz
  have ht := split_large n a m
  have hd := h m hm hz
  apply (Nat.add_le_add_left (crosses_local n a m) _).trans
  unfold pairs
  rw [← Nat.mul_add]
  by_cases hh : (smallHits n a m).length = 0
  · simp [hh]
  · exact Nat.mul_le_mul hd (by omega)

/-- La multiplicidad pequeña puede desbordar seis en tres lugares arbitrarios. -/
theorem eventual_holes_six :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (Z : Finset ℕ), Z.card ≤ 3 →
      (∀ m ≤ n, m ∉ Z → (smallHits n a m).length ≤ 6) →
      1037 * n ≤ 1000000 * (holes n a).length := by
  filter_upwards [eventually_pairCount_lower, eventually_cross, eventually_capacity_le,
    eventually_smallPrimes_length_sq, eventually_cross_length] with n hp hr hc hl he a Z hz hd
  have hh := square_and_crosses n a Z 6 hd
  have hm := Nat.mul_le_mul_left (pairs (smallPrimes n).length + (crosses n).length) hz
  have hs := pairs_error_strong n hl
  have hs₁ := hp a
  have hs₂ := hr a
  omega

/-- B-03. Las clases de los primos mayores que √n son completamente libres. -/
theorem eventual_holes_three_centers :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (B : Finset ℕ), B.card ≤ 3 →
      (∀ b ∈ B, b ≤ n) → Located n a B → 1037 * n ≤ 1000000 * (holes n a).length := by
  filter_upwards [eventual_holes_six] with n h a B hz hb ha
  exact h a B hz fun _ hm hz' => (hits_outside hb ha hm hz').trans (by omega)

theorem eventual_cost_three_centers :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (B : Finset ℕ) (ps : List ℕ), B.Nonempty →
      B.card ≤ 3 → (∀ b ∈ B, b ≤ n) → Covers n a →
      (∀ p : ℕ, Admissible n p → p*p ≤ n → (∀ b ∈ B, a p % p ≠ b % p) → p ∈ ps) →
      1037 * n ≤ 1000000 * exceptionCost n ps := by
  filter_upwards [eventual_holes_three_centers] with n h a B ps hne hz hb ha hex
  obtain ⟨a',hr,hc⟩ := move_to_centers hne ha hex
  exact (h a' B hz hb hr).trans (Nat.mul_le_mul_left _ hc)

#print axioms eventually_cross
#print axioms eventual_holes_six
#print axioms eventual_holes_three_centers
#print axioms eventual_cost_three_centers
end Erdos688.Bands
