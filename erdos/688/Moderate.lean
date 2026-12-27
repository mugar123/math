import WindowBound
import Eleven

/-!
# Erdős 688 · El tramo de multiplicidad que queda por controlar

Fuera del conjunto de grados extremos, basta acotar el exceso en
5 ≤ d y d² < 2 n^(87/200). Este último paso permanece abierto.
-/

open Filter
namespace Erdos688.Window

open PrimeBridge Peak Bands Finset

noncomputable def extreme (n : ℕ) (a : ℕ → ℕ) :=
  (interval n).filter fun m => 2 * (n:ℝ)^((87:ℝ)/200) ≤ (d n a m:ℝ)^2

noncomputable def moderate (n : ℕ) (a : ℕ → ℕ) :=
  (interval n).filter fun m => 5 ≤ d n a m ∧ (d n a m:ℝ)^2 < 2 * (n:ℝ)^((87:ℝ)/200)

theorem extreme_size {n : ℕ} (a : ℕ → ℕ) (hn : 0 < n)
    (hd : ∑ m ∈ interval n, (d n a m)^2 ≤ 2*n) :
    ((extreme n a).card:ℝ) ≤ (n:ℝ)^((113:ℝ)/200) := by
  have hn' : 0 < (n:ℝ) := Nat.cast_pos.mpr hn
  have h₀ : ∑ m ∈ extreme n a, (d n a m)^2 ≤ 2*n :=
    (sum_le_sum_of_subset_of_nonneg (filter_subset _ _) (fun _ _ _ => Nat.zero_le _)).trans hd
  have h₁ : ∑ m ∈ extreme n a, (d n a m:ℝ)^2 ≤ 2*(n:ℝ) := by exact_mod_cast h₀
  apply le_of_mul_le_mul_right _ (show (0:ℝ) < 2 * (n:ℝ)^((87:ℝ)/200) by positivity)
  have he : (n:ℝ)^((113:ℝ)/200) * (n:ℝ)^((87:ℝ)/200) = n := by
    rw [← Real.rpow_add hn', show (113:ℝ)/200 + 87/200 = 1 by norm_num, Real.rpow_one]
  rw [mul_left_comm ((n:ℝ)^((113:ℝ)/200)) (2:ℝ), he]
  exact (by simpa only [sum_const, nsmul_eq_mul] using
    (sum_le_sum (s := extreme n a) (f := fun _ => 2 * (n:ℝ)^((87:ℝ)/200))
      (g := fun m => (d n a m:ℝ)^2) (fun _ hm => (mem_filter.mp hm).2)).trans h₁)

theorem mass_moderate (n : ℕ) (a : ℕ → ℕ) :
    mass n a (moderate n a) = mass n a (interval n \ extreme n a) := by
  have he : interval n \ extreme n a =
      (interval n).filter fun m => (d n a m:ℝ)^2 < 2 * (n:ℝ)^((87:ℝ)/200) := by
    ext m
    rw [Finset.mem_sdiff, extreme, Finset.mem_filter, Finset.mem_filter, ← not_le]
    tauto
  rw [he, mass, mass, moderate, sum_filter, sum_filter]
  apply sum_congr rfl
  intro m _
  by_cases h : 5 ≤ d n a m
  · simp [h]
  · simp [h, excess, Nat.sub_eq_zero_of_le (show d n a m ≤ 4 by omega)]

theorem eventual_moderate :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, 19149*n ≤
      10000000 * (mass n a (moderate n a) + 4*(holes n a).length) := by
  filter_upwards [eventual_mass_outside, eventually_d_sq, eventually_gt_atTop (0:ℕ)]
    with n he hd hn a
  rw [mass_moderate]
  exact he a _ (filter_subset _ _) (extreme_size a hn (hd a))

theorem eventual_cover_moderate :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, Covers n a →
      19149*n ≤ 10000000 * mass n a (moderate n a) := by
  filter_upwards [eventual_moderate] with n he a ha
  simpa only [Stair.zero_holes ha, List.length_nil, Nat.mul_zero, Nat.add_zero] using he a

/-- Hipótesis suficiente para H-01, centrada en los grados intermedios. -/
theorem limsup_le_of_moderate_bound
    (h : ∀ᶠ n : ℕ in atTop, ∀ a, Covers n a →
      100000 * mass n a (moderate n a) ≤ 191*n) :
    limsup epsilonFunction atTop ≤ (9 : ℝ) / 25 := by
  apply limsup_le_of_excess
  filter_upwards [eventual_cover_moderate, h, eventually_gt_atTop (0:ℕ)] with n he hu hn a ha
  have := he a ha
  have := hu a ha
  omega

#print axioms extreme_size
#print axioms eventual_moderate
#print axioms eventual_cover_moderate
#print axioms limsup_le_of_moderate_bound
end Erdos688.Window
