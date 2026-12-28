import FixedCost

/-!
# Erdős 688 · Logaritmo de la parte del divisor fijo en una franja

La normalización asintótica de la suma de exponentes es M, y la del
logaritmo del producto es M log M. Los factores de comparación son
exactamente los extremos a y b de la franja.
-/

namespace Erdos688.Fixed
open Finset Bands RowFraction

/-- Producto de las potencias de los primos de la franja en el divisor. -/
noncomputable def part (a b : ℝ) (M : ℕ) (T : Finset ℕ) : ℕ :=
  ∏ p ∈ band M a b, p ^ (divisor T).factorization p

theorem part_pos (a b : ℝ) (M : ℕ) (T : Finset ℕ) : 0 < part a b M T :=
  prod_pos fun _ hp => Nat.pow_pos ((mem_band ..).mp hp).2.pos

theorem log_part (a b : ℝ) (M : ℕ) (T : Finset ℕ) :
    Real.log (part a b M T) =
      ∑ p ∈ band M a b, ((divisor T).factorization p : ℝ) * Real.log (p : ℝ) := by
  rw [part, Nat.cast_prod, Real.log_prod]
  · exact sum_congr rfl fun p _ => by rw [Nat.cast_pow, Real.log_pow]
  · intro p hp
    exact Nat.cast_ne_zero.mpr (pow_ne_zero _ ((mem_band ..).mp hp).2.ne_zero)

theorem log_bounds (a b : ℝ) {M : ℕ} (hm : 0 < M) (T : Finset ℕ) :
    (orderSum a b M T : ℝ) * (a * Real.log M) ≤ Real.log (part a b M T) ∧
    Real.log (part a b M T) ≤ (orderSum a b M T : ℝ) * (b * Real.log M) := by
  have hm' : (0:ℝ) < M := Nat.cast_pos.mpr hm
  rw [orderSum, Nat.cast_sum, sum_mul, log_part, sum_mul]
  constructor
  · refine sum_le_sum fun p hp => mul_le_mul_of_nonneg_left ?_ (Nat.cast_nonneg _)
    have h := ((mem_band ..).mp hp).1.1
    simpa only [Real.log_rpow hm'] using Real.log_le_log (Real.rpow_pos_of_pos hm' a) h.le
  · refine sum_le_sum fun p hp => mul_le_mul_of_nonneg_left ?_ (Nat.cast_nonneg _)
    have h := (mem_band ..).mp hp
    simpa only [Real.log_rpow hm'] using Real.log_le_log (Nat.cast_pos.mpr h.2.pos) h.1.2

theorem part_subsites {a b : ℝ} {M : ℕ} {z : ℕ → ℕ} {T : Finset ℕ}
    (ht : T ⊆ Icc 1 M \ sites a b M z) : part a b M T = 1 := by
  classical
  refine prod_eq_one fun p hp => ?_
  have h : (divisor T).factorization p = 0 := by
    apply order_zero_of_miss (c := z p) ((mem_band ..).mp hp).2
    intro x hx he
    obtain ⟨hi,hno⟩ := mem_sdiff.mp (ht hx)
    exact hno (mem_filter.mpr ⟨hi,p,hp,he.symm⟩)
  rw [h,pow_zero]

theorem part_sites (a b : ℝ) (M : ℕ) (z : ℕ → ℕ) :
    part a b M (Icc 1 M \ sites a b M z) = 1 :=
  part_subsites (Subset.refl _)

/-- Si toda unión cuesta al menos δM y S ya contiene a lo sumo εM
    puntos, se necesitan al menos (δ-ε)M factores contados con repetición. -/
theorem log_lower {a b δ ε : ℝ} {M : ℕ} (hm : 0 < M) (ha : 0 ≤ a)
    (hu : ∀ z, δ * M ≤ ((sites a b M z).card : ℝ))
    {S : Finset ℕ} (hs : (S.card : ℝ) ≤ ε * M) :
    (a * (δ - ε)) * M * Real.log M ≤ Real.log (part a b M (Icc 1 M \ S)) := by
  obtain ⟨z,hz⟩ := attained a b M
  have hz' := hu z
  rw [hz] at hz'
  have hc : (minimum a b M : ℝ) ≤
      S.card + (orderSum a b M (Icc 1 M \ S) : ℝ) := by
    exact_mod_cast minimum_le_cost a b M S
  have h : (δ - ε) * M ≤ (orderSum a b M (Icc 1 M \ S) : ℝ) := by
    linarith only [hs,hz',hc]
  refine le_trans ?_ (log_bounds a b hm (Icc 1 M \ S)).1
  rw [show (a * (δ - ε)) * M * Real.log M = (δ - ε) * M * (a * Real.log M) by ring]
  exact mul_le_mul_of_nonneg_right h (mul_nonneg ha (Real.log_natCast_nonneg M))

#print axioms part_pos
#print axioms log_part
#print axioms log_bounds
#print axioms part_subsites
#print axioms part_sites
#print axioms log_lower
end Erdos688.Fixed
