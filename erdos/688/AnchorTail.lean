import AnchorTriples
import Mathlib.Data.Nat.Choose.Cast

/-!
# Erdős 688 · Redondeo y recorte de las ternas

En (6) de B-171 se pueden conservar la diagonal y los errores sin
normalizar. Al restar dos intervalos iniciales, los dos errores de
las parejas ordenadas dan un coste total de |P|² para las no ordenadas.
-/

namespace Erdos688.Anchor
open Finset Energy PrimeBridge Redundancy

private theorem interval_eq (n : ℕ) : Window.interval n = Icc 1 n := by
  ext x
  simp only [Window.interval, List.mem_toFinset, List.mem_range'_1, mem_Icc]
  omega

/-- Primer momento con una unidad de error por primo. -/
theorem degree_round (L : ℕ) {P : Finset ℕ} (a : ℕ → ℕ) (hP : ∀ p ∈ P, p.Prime) :
    |(∑ x ∈ Icc 1 L, (degree P a x : ℝ)) - L * Sync.weight P| ≤ P.card := by
  have he : (∑ x ∈ Icc 1 L, (degree P a x : ℝ)) =
      ∑ p ∈ P, ((RowMass.row L a p).card : ℝ) := by
    simp only [degree, RowMass.row, interval_eq, card_filter, Nat.cast_sum]
    exact sum_comm
  rw [he, abs_le]
  constructor
  · have hlo : (L : ℝ) * Sync.weight P ≤
        (∑ p ∈ P, ((RowMass.row L a p).card : ℝ)) + P.card := by
      have hc : (P.card : ℝ) = ∑ _p ∈ P, (1 : ℝ) := by simp
      rw [Sync.weight, mul_sum, hc, ← sum_add_distrib]
      refine sum_le_sum fun p hp => ?_
      have hr : RowMass.row L a p = (classMembers L p (a p)).toFinset := by
        ext x
        simp [RowMass.row, Window.interval, classMembers]
      have hnd : (classMembers L p (a p)).Nodup := (List.nodup_range' 1).filter _
      have hpos := (hP p hp).pos
      have hp' : (0 : ℝ) < p := Nat.cast_pos.mpr hpos
      have hd : (L : ℝ) / p ≤ (↑(L / p) : ℝ) + 1 := by
        rw [div_le_iff₀ hp', mul_comm _ (p:ℝ)]
        exact_mod_cast (Nat.lt_mul_div_succ L hpos).le
      rw [hr, List.toFinset_card_of_nodup hnd, ← div_eq_mul_inv]
      exact hd.trans (add_le_add (Nat.cast_le.mpr (class_lower L p (a p) hpos)) le_rfl)
    linarith only [hlo]
  · linarith only [RowMass.length_bound L a hP]

/-- Segundo momento factorial en pares no ordenados, con diagonal explícita. -/
theorem pairs_round (L : ℕ) {P : Finset ℕ} (a : ℕ → ℕ) (hP : ∀ p ∈ P, p.Prime) :
    |2 * (∑ x ∈ Icc 1 L, ((degree P a x).choose 2 : ℝ)) -
      L * (Sync.weight P ^ 2 - Sync.diag P)| ≤ (P.card : ℝ) ^ 2 := by
  have he : Sync.together L P P a =
      2 * (∑ x ∈ Icc 1 L, ((degree P a x).choose 2 : ℝ)) := by
    rw [Sync.together, inter_self, interval_eq, mul_sum]
    refine sum_congr rfl fun x _ => ?_
    rw [Nat.cast_choose_two]
    ring
  simpa only [he, inter_self, pow_two] using Sync.together_round L P P a hP hP

/-- La cuenta de ternas más la pérdida da exactamente las parejas. -/
theorem edges_add_lost {n : ℕ} {P : Finset ℕ} (hP : ∀ p ∈ P, Admissible n p)
    (a : ℕ → ℕ) :
    (edges n P a).card + lost n P a = ∑ x ∈ Icc 1 n, (degree P a x).choose 2 := by
  rw [edges_card hP le_rfl, lost, ← Window.interval, interval_eq, ← sum_add_distrib]
  exact sum_congr rfl fun x _ => B_add (degree P a x)

theorem edges_round {n : ℕ} {P : Finset ℕ} (hP : ∀ p ∈ P, Admissible n p)
    (a : ℕ → ℕ) :
    |2 * (((edges n P a).card : ℝ) + lost n P a) -
      n * (Sync.weight P ^ 2 - Sync.diag P)| ≤ (P.card : ℝ) ^ 2 := by
  rw [← Nat.cast_add, edges_add_lost hP, Nat.cast_sum]
  exact pairs_round n a fun p hp => (prime_iff_isPrime p).mpr (hP p hp).1

/-- A lo sumo H posiciones finales. Si H supera n se admite el intervalo entero. -/
theorem pairs_tail (n H : ℕ) {P : Finset ℕ} (a : ℕ → ℕ) (hP : ∀ p ∈ P, p.Prime) :
    (∑ x ∈ Ioc (n-H) n, ((degree P a x).choose 2 : ℝ)) ≤
      H * Sync.weight P ^ 2 / 2 + (P.card : ℝ) ^ 2 := by
  have hs : Icc 1 (n-H) ⊆ Icc 1 n := by
    intro x hx
    obtain ⟨hl,hu⟩ := mem_Icc.mp hx
    exact mem_Icc.mpr ⟨hl,hu.trans (Nat.sub_le n H)⟩
  have he : Icc 1 n \ Icc 1 (n-H) = Ioc (n-H) n := by
    ext x
    simp only [mem_sdiff, mem_Icc, mem_Ioc]
    omega
  have hadd := sum_sdiff (f:=fun x => ((degree P a x).choose 2 : ℝ)) hs
  rw [he] at hadd
  have hlo := (abs_le.mp (pairs_round (n-H) a hP)).1
  have hhi := (abs_le.mp (pairs_round n a hP)).2
  have hd : 0 ≤ Sync.diag P := sum_nonneg fun _ _ => sq_nonneg _
  have hL : ((n-H : ℕ) : ℝ) ≤ n := Nat.cast_le.mpr (Nat.sub_le n H)
  have hH : (n : ℝ) ≤ ((n-H : ℕ) : ℝ) + H := by
    exact_mod_cast (show n ≤ n-H+H by omega)
  linarith only [hadd, hlo, hhi, mul_le_mul_of_nonneg_right hL hd,
    mul_le_mul_of_nonneg_right hH (sq_nonneg (Sync.weight P))]

/-- Cota de B-171, §3 para el número de ternas descartadas. -/
theorem edges_trim {n : ℕ} {P : Finset ℕ} (hP : ∀ p ∈ P, Admissible n p)
    (a : ℕ → ℕ) (H : ℕ) :
    ((edges n P a).card : ℝ) ≤ (edges (n-H) P a).card +
      (H * Sync.weight P ^ 2 / 2 + (P.card : ℝ) ^ 2) := by
  rw [← edges_cut hP a H, Nat.cast_add, Nat.cast_sum]
  have hp : ∀ p ∈ P, p.Prime := fun p h => (prime_iff_isPrime p).mpr (hP p h).1
  refine add_le_add le_rfl (le_trans ?_ (pairs_tail n H a hp))
  exact sum_le_sum fun _ _ => Nat.cast_le.mpr (Nat.sub_le _ _)

#print axioms degree_round
#print axioms pairs_round
#print axioms edges_add_lost
#print axioms edges_round
#print axioms pairs_tail
#print axioms edges_trim

end Erdos688.Anchor
