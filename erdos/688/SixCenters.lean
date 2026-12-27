import SixColor
import ColorTight
import Crowded

/-!
# Erdős 688 · Seis centros hasta el exponente 16/25

Los tres recuentos se ponderan por 13, 178 y 341. Es esencial descontar
los colores que ya contienen un primo mayor que la raíz cuadrada de n.
-/

open Filter
namespace Erdos688.Color

open PrimeBridge Peak Bands Stair Finset

/-- S cuenta pares ordenados y X pares de lados distintos en una sola dirección. -/
theorem six_local {j k S X : ℕ} (ht : j+k ≤ 12) (hs : S ≤ j) (hs' : S + 2*k ≤ 12)
    (hp : S ≤ pairs j) (hx : X ≤ j*k) :
    13 * pairs j + 178 * X + 341 * S ≤ 708 * (j+k-1) := by
  have hj : j ≤ 12 := by omega
  unfold pairs at *
  interval_cases j <;> omega

noncomputable def sixWeight (n : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin 6) (m : ℕ) :=
  13 * pairs (smallHits n a m).length + 178 * atPoint (1/2) n 128 a m +
    341 * sixSameAt n a χ m

theorem six_weight_sum (n : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin 6) :
    ((List.range' 1 n).map (sixWeight n a χ)).sum =
      13 * pairCount n a + 178 * jointCount n a (stair (1/2) n 128) + 341 * same n a χ := by
  unfold sixWeight
  rw [List.sum_map_add, List.sum_map_add, List.sum_map_mul_left, List.sum_map_mul_left,
    List.sum_map_mul_left]
  rfl

/-- No se exige que el color proceda de un centro. -/
def SixCondition (n : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin 6) (m : ℕ) : Prop :=
  let j := (smallHits n a m).length
  let k := shortCount n a m - j
  let S := sixSameAt n a χ m
  j+k ≤ 12 ∧ S ≤ j ∧ S + 2*k ≤ 12 ∧ j ≤ shortCount n a m

theorem six_weight_local {n : ℕ} (a : ℕ → ℕ) (χ : ℕ → Fin 6) (m : ℕ)
    (hn : 1 < n) (h : SixCondition n a χ m) :
    sixWeight n a χ m ≤ 708 * (total (primes n) a m - 1) := by
  obtain ⟨ht,hs,hs',hl⟩ := h
  refine (six_local ht hs hs' (sixSameAt_le n a χ m)
    (atPoint_half a m (by decide : 0 < 128) hn)).trans ?_
  have := shortCount_le n a m
  omega

theorem eventual_holes_six_colors (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (χ : ℕ → Fin 6) (Z : Finset ℕ),
      (∀ m ∈ Z, m ≤ n) → Z.card*Z.card ≤ K*K*n →
      (∀ m ≤ n, m ∉ Z → SixCondition n a χ m) →
      67*n ≤ 1000000 * (holes n a).length := by
  filter_upwards [eventual_weighted_bound K 100000000 354 178 708, eventually_gt_atTop (1:ℕ),
    half_joint, eventually_pairCount_lower, eventually_same_precise 6 (by decide),
    eventually_capacity_precise] with n he hn hr hp hs hc a χ Z hz hsize h
  have h₀ : ∀ m, sixWeight n a χ m ≤
      354 * pairs (smallHits n a m).length + 178 * atPoint (1/2) n 128 a m := by
    intro m
    have := sixSameAt_le n a χ m
    unfold sixWeight
    omega
  have hh := he a Z (sixWeight n a χ) hz hsize h₀
    (fun m hm h' => six_weight_local a χ m hn (h m hm h'))
  rw [six_weight_sum] at hh
  have h₁ := hr a
  have h₂ := hp a
  have h₃ := hs a χ
  omega

/-- Los primos mayores que n^(16/25) son libres. -/
theorem eventual_holes_six_centers :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (B : Finset ℕ), B.card ≤ 6 →
      (∀ b ∈ B, b ≤ n) → ShortLocated n a B → 67*n ≤ 1000000 * (holes n a).length := by
  filter_upwards [eventual_holes_six_colors 6, eventually_gt_atTop (0:ℕ)]
    with n he hn a B hc hb ha
  obtain ⟨χ,hχ⟩ := color_centers_six hc hb ha
  refine he a χ B hb ((Nat.mul_le_mul hc hc).trans (by omega)) ?_
  intro m hm h
  obtain ⟨ht,hs,hs',hl,_⟩ := hχ m hm h
  exact ⟨ht,hs,hs',hl⟩

theorem eventual_cost_six_centers :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (B : Finset ℕ) (ps : List ℕ), B.Nonempty →
      B.card ≤ 6 → (∀ b ∈ B, b ≤ n) → Covers n a →
      (∀ p : ℕ, Admissible n p → (p:ℝ) ≤ (n:ℝ)^((16:ℝ)/25) →
        (∀ b ∈ B, a p % p ≠ b % p) → p ∈ ps) →
      67*n ≤ 1000000 * exceptionCost n ps := by
  filter_upwards [eventual_holes_six_centers] with n h a B ps hne hz hb ha hex
  obtain ⟨a',hr,hc⟩ := move_short hne ha hex
  exact (h a' B hz hb hr).trans (Nat.mul_le_mul_left _ hc)

#print axioms six_local
#print axioms eventual_holes_six_colors
#print axioms eventual_holes_six_centers
#print axioms eventual_cost_six_centers
end Erdos688.Color
