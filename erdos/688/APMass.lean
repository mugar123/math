import PatternCost
import ProjectionCost
import APScales
import KatzTao

/-!
# Erdős 688 · Control uniforme de E₄ con las proyecciones de Katz y Tao

La primera prueba da b < 133/220. Con el patrón de seis índices se obtiene
b < 439/700 = 1 - 2·(87/200)·(3/7). En todo H de hasta n^b posiciones,
los pares con al menos un primo en la franja inferior aportan o(n).
Los pares restantes están controlados por el límite de la franja superior.
-/

open Filter
namespace Erdos688.AP

open Window PrimeBridge Bands Finset
open Peak (holes)

/-- El término mixto d·j también incluye la diagonal. -/
theorem eventual_mixed (D : ℕ) {b : ℝ} (hb : b < 133/220) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (H : Finset ℕ), H ⊆ interval n →
      (H.card:ℝ) ≤ (n:ℝ)^b → D * (∑ m ∈ H, d n a m * j n a m) ≤ n := by
  obtain ⟨P,hp⟩ := projection
  obtain ⟨C,hc⟩ := projection_bound (5*D) P hp
  let F := factor (5*D) C P
  filter_upwards [eventually_scale C, eventually_short_sum (F+5*D) hb]
    with n hs he a H hh hH
  obtain ⟨hpos,hcl,hl,hf,hq,ht⟩ := hs
  have hh' := hc n (scale n) (weight n) a H hh hpos (scale_pow n) hcl hl hf hq ht
  have hx : (F * weight n + 5*D) * (∑ m ∈ H, d n a m) ≤ n := by
    refine le_trans (Nat.mul_le_mul_right _ ?_) (he a H hh hH)
    rw [Nat.add_mul]
    omega
  rw [Nat.add_mul] at hx
  have ht' : (∑ m ∈ H, d n a m * j n a m) ≤
      (∑ m ∈ H, d n a m * (j n a m - 1)) + (∑ m ∈ H, d n a m) := by
    rw [← sum_add_distrib]
    refine sum_le_sum fun m _ => ?_
    rw [← Nat.mul_succ]
    exact Nat.mul_le_mul_left _ (by omega)
  unfold F at hx
  have h5 := Nat.mul_le_mul_left (5*D) ht'
  rw [Nat.mul_add, Nat.mul_assoc 5 D] at h5
  omega

theorem mass_mixed (n : ℕ) (a : ℕ → ℕ) (H : Finset ℕ) :
    mass n a H ≤ (∑ m ∈ H, pairs (k n a m)) + 2 * ∑ m ∈ H, d n a m * j n a m := by
  rw [mass, mul_sum, ← sum_add_distrib]
  apply sum_le_sum
  intro m _
  have h := local_excess (j n a m) (k n a m)
  rwa [j_add_k, Nat.mul_assoc 2, Nat.mul_comm (j n a m)] at h

theorem eventual_mass_bound {b : ℝ} (hb : b < 439/700) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (H : Finset ℕ), H ⊆ interval n →
      (H.card:ℝ) ≤ (n:ℝ)^b → 1000000 * mass n a H ≤ 19395 * n := by
  filter_upwards [eventual_pattern_mixed 2000000 hb, eventually_upper_pairs_precise]
    with n hj hp a H hh hs
  have hp' : 1000000 * (∑ m ∈ H, pairs (k n a m)) ≤ 19394*n :=
    (Nat.mul_le_mul_left _ (sum_le_sum_of_subset_of_nonneg hh
      (fun _ _ _ => Nat.zero_le _))).trans (hp a)
  have hj' := hj a H hh hs
  have := mass_mixed n a H
  omega

theorem eventual_outside {b : ℝ} (hb : b < 439/700) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (H : Finset ℕ), H ⊆ interval n →
      (H.card:ℝ) ≤ (n:ℝ)^b →
      19149*n ≤ 10000000 * (mass n a (interval n \ H) + 4*(holes n a).length) := by
  filter_upwards [eventual_mass_bound hb, eventually_excess_holes] with n he hu a H hh hs
  have := he a H hh hs
  have hl := hu a
  rw [← mass_split n a hh] at hl
  omega

theorem eventual_cover_support {b : ℝ} (hb : b < 439/700) :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, Covers n a →
      (n:ℝ)^b < (((interval n).filter fun m => 5 ≤ d n a m).card:ℝ) := by
  filter_upwards [eventual_mass_bound hb, eventually_excess_of_cover, eventually_gt_atTop (0:ℕ)]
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

#print axioms eventual_mixed
#print axioms eventual_mass_bound
#print axioms eventual_outside
#print axioms eventual_cover_support
end Erdos688.AP
