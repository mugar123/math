import TenLocal

/-!
# Muchas esquinas incluso fuera de una excepción elegida a posteriori

Z puede depender de todas las clases. La suma que se conserva cuenta
esquinas con multiplicidad. El número de posiciones se estima aparte.
-/
open Filter
namespace Erdos688.Ten
open Finset Energy Window PrimeBridge Bands Peak Stair

theorem rect_le_charge {n : ℕ} (hn : 1 < n) (a : ℕ → ℕ) (m : ℕ) :
    rectValue n a m ≤ Energy.charge n a m := by
  refine le_trans ?_ (Nat.le_add_right _ _)
  rw [← lower_middle hn,rectValue]
  generalize degree (lower n) a m = j
  generalize degree (middle n) a m = c
  have he := pair_square (j+c)
  have hj := pair_square j
  have hc := pair_square c
  nlinarith only [he,hj,hc,Nat.zero_le (pairs j),Nat.zero_le (pairs c),Nat.zero_le (j*c)]

theorem sum_cost {n : ℕ} (hn : 1 < n) (a : ℕ → ℕ) (Z : Finset ℕ) :
    30*jointCount n a (stair (89/200) n 64) +
      8*(∑ m ∈ interval n, rectValue n a m) ≤
    90*Rows.redundancy n a + pairCount n a +
      56*(∑ m ∈ interval n \ Z, (points n a m).card) +
      30*(∑ m ∈ Z, atPoint (89/200) n 64 a m) + 8*(∑ m ∈ Z, Energy.charge n a m) := by
  let X := atPoint (89/200) n 64 a
  let Y := rectValue n a
  let V := fun m => 90*(total (primes n) a m - 1) + pairs (smallHits n a m).length
  have h : (∑ m ∈ interval n \ Z, (30*X m + 8*Y m)) ≤
      (∑ m ∈ interval n, V m) + 56*∑ m ∈ interval n \ Z, (points n a m).card := by
    refine (sum_le_sum (fun m _ => point_cost hn a m)).trans ?_
    rw [sum_add_distrib,← mul_sum]
    exact Nat.add_le_add_right (sum_le_sum_of_subset sdiff_subset) _
  have hx : (∑ m ∈ interval n ∩ Z, X m) ≤ ∑ m ∈ Z, X m :=
    sum_le_sum_of_subset inter_subset_right
  have hy : (∑ m ∈ interval n ∩ Z, Y m) ≤ ∑ m ∈ Z, Energy.charge n a m :=
    (sum_le_sum (fun m _ => rect_le_charge hn a m)).trans (sum_le_sum_of_subset inter_subset_right)
  have hv : (∑ m ∈ interval n, V m) = 90*Rows.redundancy n a + pairCount n a := by
    simp only [V,sum_add_distrib,← mul_sum,Rows.redundancy,interval]
    congr 1
    rw [List.sum_toFinset _ (List.nodup_range' 1)]
    rfl
  have hX : jointCount n a (stair (89/200) n 64) = ∑ m ∈ interval n, X m := by
    rw [interval,List.sum_toFinset _ (List.nodup_range' 1)]
    rfl
  rw [sum_add_distrib,← mul_sum,← mul_sum,hv] at h
  rw [hX,← sum_inter_add_sum_sdiff (interval n) Z X,
    ← sum_inter_add_sum_sdiff (interval n) Z Y]
  change _ ≤ _ + 30 * (∑ m ∈ Z, X m) + _
  omega

theorem eventual_margin (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (Z : Finset ℕ), (∀ m ∈ Z, m ≤ n) →
      Z.card*Z.card ≤ K*K*n →
      53*n ≤ 10000*(90*(holes n a).length +
        56*(∑ m ∈ interval n \ Z, (points n a m).card)) := by
  filter_upwards [eventually_gt_atTop (1:ℕ),floor_crossing,Color.eventually_capacity_precise,
    rectangle,pair_ceiling,eventually_atPoint (89/200) 64 (by norm_num)
    (by norm_num) (by decide) K 1000000,Energy.eventually_charge K 1000000]
    with n hn hf hc hr hu hx hy a Z hz hsize
  have h₁ := hf.trans (Nat.mul_le_mul_left _
    (floor_le a (by norm_num) (by norm_num) (by decide) hn))
  have h₂ : 245*n ≤ 10000*∑ m ∈ interval n, rectValue n a m := hr a
  have h₃ := hu a
  have h₄ := hx a Z hz hsize
  have h₅ := hy a Z hz hsize
  have h₆ := Rows.redundancy_le n a
  have h₇ := sum_cost hn a Z
  omega

theorem eventual_corners (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (Z : Finset ℕ), (∀ m ∈ Z, m ≤ n) →
      Z.card*Z.card ≤ K*K*n → 50000*(holes n a).length ≤ n →
      n ≤ 16000*(∑ m ∈ interval n \ Z, (points n a m).card) := by
  filter_upwards [eventual_margin K] with n hh a Z hz hsize hholes
  have h := hh a Z hz hsize
  omega

#print axioms rect_le_charge
#print axioms sum_cost
#print axioms eventual_margin
#print axioms eventual_corners
end Erdos688.Ten
