import UpperPairs
import Results
import PairLimit

/-!
# Erdős 688 · Control de E₄ en conjuntos de hasta n^(113/200) puntos

El término puramente superior se cuenta en todo el intervalo. En el mixto
se aprovecha que la energía de las incidencias inferiores en H es o(n).
-/

open Filter
namespace Erdos688.Window

open PrimeBridge Peak Bands Finset

def interval (n : ℕ) := (List.range' 1 n).toFinset

noncomputable def mass (n : ℕ) (a : ℕ → ℕ) (H : Finset ℕ) :=
  ∑ m ∈ H, excess 4 (d n a m)

theorem mass_interval (n : ℕ) (a : ℕ → ℕ) :
    mass n a (interval n) = excessCount n 4 a := by
  rw [mass, interval, List.sum_toFinset _ (List.nodup_range' 1)]
  rfl

theorem mass_split (n : ℕ) (a : ℕ → ℕ) {H : Finset ℕ} (h : H ⊆ interval n) :
    mass n a (interval n \ H) + mass n a H = excessCount n 4 a := by
  rw [← mass_interval]
  exact sum_sdiff h

private theorem pair_eq (x : ℕ) : pairs x + x = x^2 := by
  cases x with
  | zero => rfl
  | succ x => simpa [pairs, pow_two] using (Nat.mul_succ (x+1) x).symm

theorem local_excess (x y : ℕ) :
    excess 4 (x+y) ≤ pairs y + 2 * x * (x+y) := by
  have he : excess 4 (x+y) ≤ pairs (x+y) := Nat.mul_le_mul_right _ (Nat.sub_le _ _)
  nlinarith [pair_eq y, pair_eq (x+y)]

private theorem young (x y : ℕ) :
    3000000 * (2 * x * y) ≤ 9000000000000 * x^2 + y^2 := by
  nlinarith [sq_nonneg ((3000000:ℤ)*x-y)]

theorem local_energy (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :
    3000000 * excess 4 (d n a m) ≤ 3000000 * pairs (k n a m) +
      (9000000000000 * (j n a m)^2 + (d n a m)^2) := by
  have h := local_excess (j n a m) (k n a m)
  rw [j_add_k] at h
  have := young (j n a m) (d n a m)
  omega

theorem mass_energy (n : ℕ) (a : ℕ → ℕ) (H : Finset ℕ) :
    3000000 * mass n a H ≤ 3000000 * (∑ m ∈ H, pairs (k n a m)) +
      (9000000000000 * (∑ m ∈ H, (j n a m)^2) + (∑ m ∈ H, (d n a m)^2)) := by
  have h := sum_le_sum (s := H) (fun m _ => local_energy n a m)
  rw [← mul_sum, sum_add_distrib, ← mul_sum, sum_add_distrib, ← mul_sum] at h
  exact h

theorem eventual_mass :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (H : Finset ℕ), H ⊆ interval n →
      (H.card:ℝ) ≤ (n:ℝ)^((113:ℝ)/200) → 1000000 * mass n a H ≤ 19395 * n := by
  filter_upwards [eventually_d_sq, eventually_j_sq 9000000000000, eventually_upper_pairs_precise]
    with n hd hj hp a H hh hs
  have hm : ∀ m ∈ H, m ≤ n := by
    intro m h
    have := List.mem_range'_1.mp (List.mem_toFinset.mp (hh h))
    omega
  have hd' : ∑ m ∈ H, (d n a m)^2 ≤ 2*n :=
    (sum_le_sum_of_subset_of_nonneg hh (fun _ _ _ => Nat.zero_le _)).trans (hd a)
  have hp' : 1000000 * (∑ m ∈ H, pairs (k n a m)) ≤ 19394*n :=
    (Nat.mul_le_mul_left _ (sum_le_sum_of_subset_of_nonneg hh
      (fun _ _ _ => Nat.zero_le _))).trans (hp a)
  have hj' := hj a H hm hs
  have := mass_energy n a H
  omega

theorem eventual_mass_outside :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (H : Finset ℕ), H ⊆ interval n →
      (H.card:ℝ) ≤ (n:ℝ)^((113:ℝ)/200) →
      19149*n ≤ 10000000 * (mass n a (interval n \ H) + 4*(holes n a).length) := by
  filter_upwards [eventual_mass, eventually_excess_holes] with n he hu a H hh hs
  have := he a H hh hs
  have hl := hu a
  rw [← mass_split n a hh] at hl
  omega

theorem high_cardinality :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, Covers n a →
      (n:ℝ)^((113:ℝ)/200) < (((interval n).filter fun m => 5 ≤ d n a m).card:ℝ) := by
  filter_upwards [eventual_mass, eventually_excess_of_cover, eventually_gt_atTop (0:ℕ)]
    with n he hu hn a ha
  by_contra! h
  have hh := he a _ (filter_subset _ _) h
  have h₀ : mass n a ((interval n).filter fun m => 5 ≤ d n a m) = excessCount n 4 a := by
    rw [← mass_interval, mass, mass, sum_filter]
    refine sum_congr rfl ?_
    intro m _
    split
    · rfl
    · rename_i hnot
      simp [excess, Nat.sub_eq_zero_of_le (show d n a m ≤ 4 by omega)]
  rw [h₀] at hh
  have := hu a ha
  omega

#print axioms mass_energy
#print axioms eventual_mass
#print axioms eventual_mass_outside
#print axioms high_cardinality
end Erdos688.Window
