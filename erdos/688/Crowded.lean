import Eleven
import StairEnergy

/-!
# Erdős 688 · Dispersión de los puntos con once o más incidencias

Las cotas de energía controlan uniformemente la pérdida al retirar K√n
excepciones, sin hipótesis alguna sobre las clases elegidas.
-/

open Filter
namespace Erdos688.Stair

open PrimeBridge Peak Bands Finset

theorem eventual_eleven (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, 731*n ≤ 1000000 * (holes n a).length ∨
      K*K*n < (crowded n a).card * (crowded n a).card := by
  filter_upwards [crowded_mass, eventually_atPoint (89/200) 64
    (by norm_num) (by norm_num) (by decide) K 1000000] with n hc he a
  apply or_iff_not_imp_right.mpr
  intro h
  have hp := he a (crowded n a) (fun m hm => ((mem_crowded n a m).mp hm).2.1)
    (Nat.le_of_not_gt h)
  have := hc a
  omega

theorem eventual_cover_eleven (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, Covers n a →
      K*K*n < (crowded n a).card * (crowded n a).card := by
  filter_upwards [eventual_eleven K, eventually_gt_atTop (0:ℕ)] with n he hn a h
  exact (he a).resolve_left (by rw [zero_holes h, List.length_nil]; omega)

/-- Se conservan las incidencias reales en el conjunto excepcional. -/
theorem sum_charge (n : ℕ) (a : ℕ → ℕ) (f : ℕ → ℕ) (Z : Finset ℕ) (C : ℕ)
    (h : ∀ m ≤ n, m ∉ Z → f m ≤ C * (total (primes n) a m - 1)) :
    ((List.range' 1 n).map f).sum + C*n ≤
      C * capacity n + C * (holes n a).length + (∑ m ∈ Z, f m) := by
  let g := fun m => min (f m) (C * (total (primes n) a m - 1))
  have hu : ∀ m, g m ≤ C * (primes n).length := by
    intro m
    have hm : total (primes n) a m ≤ (primes n).length := List.length_filter_le _ _
    exact (min_le_right _ _).trans (Nat.mul_le_mul_left _ (by omega))
  have hg := sum_outside n a g ∅ C _ hu (fun _ _ _ => min_le_right _ _)
  simp only [card_empty, Nat.mul_zero, Nat.add_zero] at hg
  let I := (List.range' 1 n).toFinset
  have hi : ∑ m ∈ I, f m ≤ (∑ m ∈ I, g m) + ∑ m ∈ Z, f m := by
    calc
      _ ≤ ∑ m ∈ I, (g m + if m ∈ Z then f m else 0) := by
        apply sum_le_sum
        intro m hm
        have hm' := List.mem_range'_1.mp (List.mem_toFinset.mp hm)
        split
        · omega
        · rename_i hn
          simp [g, min_eq_left (h m (by omega) hn)]
      _ ≤ _ := by
        rw [sum_add_distrib, ← sum_filter]
        exact Nat.add_le_add_left (sum_le_sum_of_subset_of_nonneg
          (fun m hm => (mem_filter.mp hm).2) (fun _ _ _ => Nat.zero_le _)) _
  unfold I at hi
  rw [List.sum_toFinset _ (List.nodup_range' 1), List.sum_toFinset _ (List.nodup_range' 1)] at hi
  change ((List.range' 1 n).map f).sum ≤ ((List.range' 1 n).map g).sum + ∑ m ∈ Z, f m at hi
  omega

/-- La pérdida por K√n excepciones es o(n) para todos los pesos dominados
    por una combinación fija de pares de primos pequeños y cruces. -/
theorem eventual_weighted_error (K D A B : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (Z : Finset ℕ) (f : ℕ → ℕ),
      (∀ m ∈ Z, m ≤ n) → Z.card*Z.card ≤ K*K*n →
      (∀ m, f m ≤ A * pairs (smallHits n a m).length + B * atPoint (1/2) n 128 a m) →
      D * (∑ m ∈ Z, f m) ≤ (3*A+B)*n := by
  filter_upwards [Energy.eventually_charge K D,
    eventually_atPoint (1/2) 128 (by norm_num) le_rfl (by decide) K D]
      with n hc he a Z f hz hsize h
  have hp := hc a Z hz hsize
  have hr := he a Z hz hsize
  have hh : ∑ m ∈ Z, f m ≤
      ∑ m ∈ Z, (A * Energy.charge n a m + B * atPoint (1/2) n 128 a m) :=
    sum_le_sum fun m _ => (h m).trans
      (Nat.add_le_add_right (Nat.mul_le_mul_left _ (Nat.le_add_right _ _)) _)
  refine (Nat.mul_le_mul_left D hh).trans ?_
  rw [sum_add_distrib, ← mul_sum, ← mul_sum, Nat.mul_add,
    Nat.mul_left_comm D A, Nat.mul_left_comm D B, Nat.add_mul, Nat.mul_comm 3 A, Nat.mul_assoc A]
  exact Nat.add_le_add (Nat.mul_le_mul_left _ hp) (Nat.mul_le_mul_left _ hr)

theorem eventual_weighted_bound (K D A B C : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (Z : Finset ℕ) (f : ℕ → ℕ),
      (∀ m ∈ Z, m ≤ n) → Z.card*Z.card ≤ K*K*n →
      (∀ m, f m ≤ A * pairs (smallHits n a m).length + B * atPoint (1/2) n 128 a m) →
      (∀ m ≤ n, m ∉ Z → f m ≤ C * (total (primes n) a m - 1)) →
      D * (((List.range' 1 n).map f).sum + C*n) ≤
        D * (C * capacity n + C * (holes n a).length) + (3*A+B)*n := by
  filter_upwards [eventual_weighted_error K D A B] with n he a Z f hz hs hf h
  refine (Nat.mul_le_mul_left D (sum_charge n a f Z C h)).trans ?_
  rw [Nat.mul_add D (_ + _) _]
  exact Nat.add_le_add_left (he a Z f hz hs hf) _

#print axioms eventual_eleven
#print axioms eventual_cover_eleven
#print axioms sum_charge
#print axioms eventual_weighted_bound
end Erdos688.Stair
