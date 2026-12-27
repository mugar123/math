import FanScales
import FanRow
import TripleMass
import WeightedPairs

/-!
# Masa de las fibras en un conjunto pequeño

El número de bloques que hay que sumar es el mismo que para las ternas.
La diferencia aparece en el factor que multiplica la masa de las filas.
Con el corte 21/50, la pérdida baja de 7/50 a 38/275.
-/
open Filter
namespace Erdos688.AP
open Window Bands PrimeBridge Finset
open Energy (degree)

theorem eventual_fan_square (D : ℕ) {b : ℝ} (hb : b < 199/275) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (U : Finset ℕ), U ⊆ interval n →
      (U.card:ℝ) ≤ (n:ℝ)^b →
      D * (∑ m ∈ U, (jB n a m)^2) ≤ n := by
  obtain ⟨B,M,J,hc⟩ := fan_row (5*D)
  filter_upwards [eventually_gt_atTop (1:ℕ),eventual_fan_sizes B M,
    eventual_floors,short_sum_weight J (w := 76/550) (b := b) (by norm_num)
    (by linarith)] with n hn hs hf he a U hh hU
  let H := ⌈(n:ℝ)^((3:ℝ)/550)⌉₊
  let W := ⌈(n:ℝ)^((76:ℝ)/550)⌉₊
  let R := H^5*W^4
  let S := base n
  obtain ⟨hh0,hw,hsize,hc',ht,hl⟩ := hs
  have hsub : S ⊆ (smallPrimes n).toFinset := by
    unfold S base
    rw [show (21:ℝ)/50 = 3*(7/50) by norm_num]
    exact low_subset hn (by norm_num)
  have hp (p : ℕ) (h : p ∈ S) : Admissible n p :=
    (mem_primes n p).mp (List.mem_filter.mp (List.mem_toFinset.mp (hsub h))).1
  have hrow (q : ℕ) (hq : q ∈ S) (i : ℕ) :=
    hc (n := n) (H := H) (W := W) (b := i*(R*q)) (q := q) a (chunk a U q R i) S
      hh0 hw hsize hc' (hf S hsub R) hp hl (hp q hq) (hl q hq)
      (chunk_inside a U q R i (Nat.mul_pos (by unfold R; positivity)
        ((prime_iff_isPrime q).mpr (hp q hq).1).pos))
      (chunk_property a q R i hh)
  have hu := sum_le_sum (s := S)
    (fun q hq => row_bound a q R (5*D) (J*W) (degree S a) hh (hrow q hq))
  rw [← mul_sum, subfamily_sum, sum_add_distrib, ← mul_sum] at hu
  have hi := subfamily_sum S a U (fun _ => 1)
  simp only [sum_const, smul_eq_mul, Nat.mul_one] at hi
  rw [hi] at hu
  have hb' : (5*D)*(∑ m ∈ U, (degree S a m)^2) ≤
      4*n + J*W*(∑ m ∈ U, degree S a m) := by
    simp only [sq]
    exact hu.trans (Nat.add_le_add_right (subfamily_chunks (hf S hsub n) ht) _)
  have hx : J*W*(∑ m ∈ U, degree S a m) ≤ n := by
    refine le_trans (Nat.mul_le_mul ?_ ?_) (he a U hh hU)
    · exact Nat.le_add_right _ _
    · exact sum_le_sum fun m _ => degree_small_le hsub a m
  rw [Nat.mul_assoc 5 D] at hb'
  exact Nat.le_of_mul_le_mul_left (le_trans hb'
    ((Nat.add_le_add_left hx _).trans (le_of_eq (by ring)))) (by decide : 0 < 5)

theorem eventual_fan_mixed (D : ℕ) {b : ℝ} (hb : b < 199/275) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (H : Finset ℕ), H ⊆ interval n →
      (H.card:ℝ) ≤ (n:ℝ)^b →
      D * (∑ m ∈ H, d n a m * jB n a m) ≤ n := by
  filter_upwards [eventual_fan_square (2*D^2) hb,eventually_d_sq]
    with n hs he a H hh hH
  let S := base n
  have hd : (∑ m ∈ H, (d n a m)^2) ≤ 2*n := (sum_le_sum_of_subset hh).trans (he a)
  have hcs := sum_mul_sq_le_sq_mul_sq H (d n a) (degree S a)
  apply (Nat.pow_le_pow_iff_left (by decide : 2 ≠ 0)).mp
  rw [mul_pow]
  calc
    _ ≤ D^2 * ((2*n) * ∑ m ∈ H, (degree S a m)^2) :=
      Nat.mul_le_mul_left _ (hcs.trans (Nat.mul_le_mul_right _ hd))
    _ = n * (2*D^2 * ∑ m ∈ H, (degree S a m)^2) := by ring
    _ ≤ n*n := Nat.mul_le_mul_left n (hs a H hh hH)
    _ = n^2 := (sq _).symm

#print axioms eventual_fan_square
#print axioms eventual_fan_mixed
end Erdos688.AP
