import LocalFloor
import LocalRow
import APScales
import Results

/-!
# Erdős 688 · Una condición de unión para primos mayores que L^(9/16)

Toda cobertura para n grande fuerza muchas infracciones de la desigualdad
local en longitudes L = ⌊n/p⌋. La masa de infracciones se define sin usar
los residuos de la supuesta cobertura.
-/

open Filter
namespace Erdos688.Local
open PrimeBridge Peak Finset

def Fails (L p : ℕ) : Prop :=
  ∃ b : ℕ → ℕ, 1000000 * (covered L p b).card + L < 221000 * floorSum L p

noncomputable def counterMass (n : ℕ) : ℕ := by
  classical
  exact ∑ p ∈ (smallPrimes n).toFinset with Fails (n/p) p, floorSum (n/p) p

theorem row_parameters {n p : ℕ} (hp : p ∈ (smallPrimes n).toFinset) :
    p.Prime ∧ p ≤ n/p ∧ (n/p)^9 < p^16 := by
  obtain ⟨h,hh⟩ := List.mem_filter.mp (List.mem_toFinset.mp hp)
  obtain ⟨hprime,hcut,_⟩ := (mem_primes n p).mp h
  have hpr := (prime_iff_isPrime p).mpr hprime
  refine ⟨hpr, (Nat.le_div_iff_mul_le hpr.pos).mpr (of_decide_eq_true hh), ?_⟩
  apply lt_of_mul_lt_mul_right _ (Nat.zero_le (p^9))
  rw [← mul_pow, ← pow_add]
  exact (Nat.pow_le_pow_left (Nat.div_mul_le_self n p) 9).trans_lt hcut

theorem row_length {n p M : ℕ} (hp : p ∈ (smallPrimes n).toFinset) (hn : M^2 ≤ n) :
    M ≤ n/p := by
  obtain ⟨hpr,hle,_⟩ := row_parameters hp
  rcases Nat.le_total M p with h|h
  · exact h.trans hle
  · exact (Nat.le_div_iff_mul_le hpr.pos).mpr
      ((Nat.mul_le_mul_left M h).trans (by rwa [← pow_two]))

theorem row_transfer (n : ℕ) (a : ℕ → ℕ) :
    221000 * (∑ p ∈ (smallPrimes n).toFinset, floorSum (n/p) p) ≤
      1000000 * Rows.redundancy n a + simpleSum n + 221000 * counterMass n := by
  classical
  let Q := (smallPrimes n).toFinset
  have step : ∀ p ∈ Q, 221000 * floorSum (n/p) p ≤
      1000000 * rowActive n a p + n/p +
        221000 * (if Fails (n/p) p then floorSum (n/p) p else 0) := by
    intro p hp
    obtain ⟨b,hb⟩ := transfer n p a hp
    split
    · exact Nat.le_add_left _ _
    · rename_i h
      have hh := Nat.le_of_not_gt (fun hlt => h ⟨b,hlt⟩)
      omega
  have hs : ∑ p ∈ Q, n/p = simpleSum n := by
    unfold Q
    rw [List.sum_toFinset _ (smallPrimes_nodup n)]
    rfl
  have hu := sum_le_sum step
  rw [← mul_sum, sum_add_distrib, sum_add_distrib, ← mul_sum, ← mul_sum,
    hs, ← sum_filter] at hu
  exact hu.trans (Nat.add_le_add_right
    (Nat.add_le_add_right (Nat.mul_le_mul_left _ (sum_active n a)) _) _)

theorem eventual_local_obstruction :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ,
      7400881*n ≤ 1000000000000 * (holes n a).length + 221000000000 * counterMass n := by
  filter_upwards [eventual_floor_sum, AP.eventually_scale 1, Color.eventually_capacity_precise]
    with n hf hs hc a
  obtain ⟨_,_,_,_,hsum,_⟩ := hs
  have h₁ := row_transfer n a
  have h₂ := Rows.redundancy_le n a
  omega

/-- Incluso si hay excepciones, han de sumar al menos 0,000033488 n
    incidencias mínimas para que se pueda cubrir. -/
theorem eventually_bad_mass :
    ∀ᶠ n : ℕ in atTop, (∃ a : ℕ → ℕ, Covers n a) →
      33488*n ≤ 1000000000 * counterMass n := by
  filter_upwards [eventual_local_obstruction] with n he h
  obtain ⟨a,ha⟩ := h
  have hh := he a
  rw [Stair.zero_holes ha, List.length_nil] at hh
  omega

theorem no_counter_of_union (h : LocalUnion) :
    ∀ᶠ n : ℕ in atTop, counterMass n = 0 := by
  classical
  obtain ⟨M,hM⟩ := eventually_atTop.1 h
  filter_upwards [eventually_ge_atTop (M^2)] with n hn
  have he : ((smallPrimes n).toFinset.filter fun p => Fails (n/p) p) = ∅ := by
    apply eq_empty_of_forall_notMem
    intro p hp
    obtain ⟨hp,b,hb⟩ := mem_filter.mp hp
    obtain ⟨hpr,hle,hcut⟩ := row_parameters hp
    exact hb.not_ge (hM (n/p) (row_length hp hn) p b hpr hle hcut)
  simp [counterMass, he]

theorem holes_of_union (h : LocalUnion) :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, 74*n ≤ 10000000 * (holes n a).length := by
  filter_upwards [eventual_local_obstruction, no_counter_of_union h] with n he hu a
  have hh := he a
  rw [hu] at hh
  omega

/-- Una hipótesis de media más débil también sería suficiente. -/
theorem limsup_le_of_few_failures
    (h : ∀ᶠ n : ℕ in atTop, 1000000000 * counterMass n ≤ 33487*n) :
    limsup epsilonFunction atTop ≤ (9 : ℝ) / 25 := by
  apply limsup_le_of_excess
  filter_upwards [eventually_bad_mass, h, eventually_gt_atTop (0:ℕ)] with n he hu hn a ha
  have hh := he ⟨a,ha⟩
  omega

/-- La implicación se prueba sin presuponer la desigualdad local como axioma. -/
theorem limsup_le_of_union (h : LocalUnion) :
    limsup epsilonFunction atTop ≤ (9 : ℝ) / 25 := by
  apply limsup_le_of_few_failures
  filter_upwards [no_counter_of_union h] with n he
  omega

#print axioms row_parameters
#print axioms row_transfer
#print axioms eventual_local_obstruction
#print axioms eventually_bad_mass
#print axioms holes_of_union
#print axioms limsup_le_of_few_failures
#print axioms limsup_le_of_union
end Erdos688.Local
