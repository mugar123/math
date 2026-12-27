import EnergyPeak
import FourCenters

/-!
# Erdős 688 · Triples del mismo color para residuos arbitrarios

El exceso del recuento ponderado sobre 16 veces el solapamiento local
solo puede aparecer donde coinciden tres primos pequeños de un mismo color.
La energía impide concentrar un exceso lineal en O(√n) posiciones.
-/

namespace Erdos688.Color

open PrimeBridge Peak Bands Filter Finset

def triples (n : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin 4) :=
  (List.range' 1 n).toFinset.filter fun m => ∃ i : Fin 4, 3 ≤ (colorHits n a χ m i).length

theorem mem_triples (n : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin 4) (m : ℕ) :
    m ∈ triples n a χ ↔ 1 ≤ m ∧ m ≤ n ∧ ∃ i : Fin 4, 3 ≤ (colorHits n a χ m i).length := by
  simp only [triples, mem_filter, List.mem_toFinset, List.mem_range'_1]
  rw [and_assoc]
  have he : m < 1 + n ↔ m ≤ n := by omega
  rw [he]

def weightedExcess (n : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin 4) (m : ℕ) :=
  weighted n a χ m - 16 * (total (primes n) a m - 1)

theorem weighted_le_charge (n : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin 4) (m : ℕ) :
    weighted n a χ m ≤ 8 * Energy.charge n a m := by
  have := sameAt_le n a χ m
  unfold weighted Energy.charge
  omega

/-- Se conserva exactamente el exceso en los puntos con triple monocromo. -/
theorem sum_weighted_excess (n : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin 4) :
    pairCount n a + 7 * same n a χ + 2 * jointCount n a (crosses n) + 16 * n ≤
      16 * capacity n + (∑ m ∈ triples n a χ, weightedExcess n a χ m) +
        16 * (holes n a).length := by
  let f := fun m => min (weighted n a χ m) (16 * (total (primes n) a m - 1))
  have hu : ∀ m, f m ≤ 8 * pairs (smallPrimes n).length + 2 * (crosses n).length :=
    fun m => (min_le_left _ _).trans (weighted_max n a χ m)
  have hlo := sum_outside n a f ∅ 16 _ hu (fun m _ _ => min_le_right _ _)
  simp only [card_empty, Nat.mul_zero, Nat.add_zero] at hlo
  have he : ((List.range' 1 n).map (weighted n a χ)).sum =
      ((List.range' 1 n).map f).sum + ∑ m ∈ triples n a χ, weightedExcess n a χ m := by
    unfold triples
    rw [sum_filter, List.sum_toFinset _ (List.nodup_range' 1), ← List.sum_map_add]
    apply congrArg List.sum
    apply List.map_congr_left
    intro m _
    unfold f weightedExcess
    split
    · omega
    · rename_i h
      have hh := weighted_local n a χ m (fun i => Nat.le_of_not_gt (fun hi => h ⟨i, hi⟩))
      exact (by rw [min_eq_left (show weighted n a χ m ≤ _ from hh), Nat.add_zero])
  rw [weighted_sum] at he
  omega

theorem eventually_weighted_excess :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (χ : ℕ → Fin 4),
      633*n ≤ 100000 * ((∑ m ∈ triples n a χ, weightedExcess n a χ m) +
        16 * (holes n a).length) := by
  filter_upwards [eventual_weighted_pairs, eventually_capacity_le] with n hw hc a χ
  have h₁ := hw a χ
  have h₂ := sum_weighted_excess n a χ
  omega

private theorem covers_no_holes {n : ℕ} {a : ℕ → ℕ} (hc : Covers n a) :
    holes n a = [] := by
  apply List.filter_eq_nil_iff.mpr
  intro m hm
  obtain ⟨hl,hu⟩ := List.mem_range'_1.mp hm
  have := (covers_iff_total n a).mp hc m hl (by omega)
  simp [Nat.ne_of_gt this]

/-- En cobertura completa, incluso descontando todo el solapamiento permitido,
    el exceso suma por lo menos 0,00633 n. -/
theorem eventually_cover_excess :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (χ : ℕ → Fin 4), Covers n a →
      633*n ≤ 100000 * (∑ m ∈ triples n a χ, weightedExcess n a χ m) := by
  filter_upwards [eventually_weighted_excess] with n h a χ hc
  simpa only [covers_no_holes hc, List.length_nil, Nat.mul_zero, Nat.add_zero] using h a χ

theorem eventually_cover_weighted :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (χ : ℕ → Fin 4), Covers n a →
      633*n ≤ 100000 * (∑ m ∈ triples n a χ, weighted n a χ m) := by
  filter_upwards [eventually_cover_excess] with n h a χ hc
  exact (h a χ hc).trans (Nat.mul_le_mul_left _ (sum_le_sum fun _ _ => Nat.sub_le _ _))

/-- Se pueden quitar K√n puntos elegidos después de fijar los residuos y los colores.
    El coste perdido no supera una cienmilésima de n. -/
theorem eventually_residual_excess (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (χ : ℕ → Fin 4) (Z : Finset ℕ),
      Z.card * Z.card ≤ K*K*n →
      632*n ≤ 100000 * ((∑ m ∈ triples n a χ \ Z, weightedExcess n a χ m) +
        16 * (holes n a).length) := by
  filter_upwards [eventually_weighted_excess, Energy.eventually_charge K 2400000]
    with n hw hc a χ Z hz
  have hle : (triples n a χ ∩ Z).card ≤ Z.card := card_le_card inter_subset_right
  have hb := hc a (triples n a χ ∩ Z)
    (fun m hm => ((mem_triples n a χ m).mp (mem_inter.mp hm).1).2.1)
    ((Nat.mul_le_mul hle hle).trans hz)
  have he : (∑ m ∈ triples n a χ ∩ Z, weightedExcess n a χ m) ≤
      8 * (∑ m ∈ triples n a χ ∩ Z, Energy.charge n a m) := by
    rw [mul_sum]
    exact sum_le_sum fun m _ => (Nat.sub_le _ _).trans (weighted_le_charge n a χ m)
  have h := hw a χ
  rw [← sum_inter_add_sum_sdiff (triples n a χ) Z (weightedExcess n a χ)] at h
  omega

theorem eventually_cover_residual (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (χ : ℕ → Fin 4) (Z : Finset ℕ),
      Covers n a → Z.card * Z.card ≤ K*K*n →
      632*n ≤ 100000 * (∑ m ∈ triples n a χ \ Z, weightedExcess n a χ m) := by
  filter_upwards [eventually_residual_excess K] with n h a χ Z hc hz
  simpa only [covers_no_holes hc, List.length_nil, Nat.mul_zero, Nat.add_zero] using h a χ Z hz

/-- La cota es simultánea para todos los residuos y todas las coloraciones. -/
theorem eventually_triples (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (χ : ℕ → Fin 4),
      395*n ≤ 1000000 * (holes n a).length ∨
        K*K*n < (triples n a χ).card * (triples n a χ).card := by
  filter_upwards [eventually_residual_excess K] with n h a χ
  apply or_iff_not_imp_right.mpr
  intro hnot
  have he := h a χ (triples n a χ) (Nat.le_of_not_gt hnot)
  simp at he
  omega

theorem eventually_cover_triples (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (χ : ℕ → Fin 4), Covers n a →
      K*K*n < (triples n a χ).card * (triples n a χ).card := by
  filter_upwards [eventually_triples K, eventually_gt_atTop (0 : ℕ)] with n h hn a χ hc
  exact (h a χ).resolve_left (by rw [covers_no_holes hc, List.length_nil]; omega)

#print axioms sum_weighted_excess
#print axioms eventually_weighted_excess
#print axioms eventually_cover_excess
#print axioms eventually_cover_weighted
#print axioms eventually_residual_excess
#print axioms eventually_cover_residual
#print axioms eventually_triples
#print axioms eventually_cover_triples
end Erdos688.Color
