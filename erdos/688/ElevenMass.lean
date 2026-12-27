import ElevenCost
import ElevenBandCost

/-!
# Suma de la desigualdad por columnas y margen tras eliminar posiciones

Se mantiene el coste de los huecos en la desigualdad intermedia.
-/
open Filter
namespace Erdos688.Prefix
open Finset Energy Window PrimeBridge Bands Peak Stair

variable (c : Parameters)

noncomputable def found (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :=
  groups n (Ten.incident (lowBand c n) a m) (targets n a m)

theorem local_cost {n : ℕ} (hn : 1 < n) (a : ℕ → ℕ) (m : ℕ) :
    lowPairs c n a m + 10*atPoint c.b n 128 a m ≤
      30*(total (primes n) a m-1) + 30*(found c n a m).card := by
  have hc := weighted_cost (low_sub c hn a m)
    (fun _ hp _ hq => low_product c hn (mem_filter.mp hp).1 (mem_filter.mp hq).1)
    (upper_links c hn a m)
  rw [crossing_size c hn] at hc
  have hs : (targets n a m).card ≤ total (primes n) a m := by
    change degree (band n (9/25) (16/25)) a m ≤ _
    exact (Sync.degree_mono (band_primes hn (by norm_num)) a m).trans_eq
      (degree_hits a m (primes_nodup n))
  exact hc.trans (Nat.add_le_add_right
    (Nat.mul_le_mul_left _ (Nat.sub_le_sub_right hs 1)) _)

theorem cost_sum {n : ℕ} (hn : 1 < n) (a : ℕ → ℕ) (Z : Finset ℕ) :
    (∑ m ∈ interval n, lowPairs c n a m) + 10*jointCount n a (stair c.b n 128) ≤
      30*Rows.redundancy n a + 30*(∑ m ∈ interval n \ Z, (found c n a m).card) +
      (∑ m ∈ Z, Energy.charge n a m) + 10*(∑ m ∈ Z, atPoint c.b n 128 a m) := by
  let X := atPoint c.b n 128 a
  let Y := lowPairs c n a
  let V := fun m => 30*(total (primes n) a m-1)
  have h : (∑ m ∈ interval n \ Z, (Y m + 10*X m)) ≤
      (∑ m ∈ interval n, V m) + 30*∑ m ∈ interval n \ Z, (found c n a m).card := by
    refine (sum_le_sum (fun m _ => local_cost c hn a m)).trans ?_
    rw [sum_add_distrib,Finset.mul_sum]
    exact Nat.add_le_add_right (sum_le_sum_of_subset (f:=V) sdiff_subset) _
  have hx : (∑ m ∈ interval n ∩ Z, X m) ≤ ∑ m ∈ Z, X m :=
    sum_le_sum_of_subset inter_subset_right
  have hy : (∑ m ∈ interval n ∩ Z, Y m) ≤ ∑ m ∈ Z, Energy.charge n a m :=
    (sum_le_sum (fun m _ => low_charge c hn a m)).trans (sum_le_sum_of_subset inter_subset_right)
  have hv : (∑ m ∈ interval n, V m) = 30*Rows.redundancy n a := by
    simp only [V,← mul_sum,Rows.redundancy,interval]
  have hX : jointCount n a (stair c.b n 128) = ∑ m ∈ interval n, X m := by
    rw [interval,List.sum_toFinset _ (List.nodup_range' 1)]
    rfl
  rw [sum_add_distrib,← mul_sum,hv] at h
  change (∑ m ∈ interval n, Y m) + 10*jointCount n a (stair c.b n 128) ≤
    _ + 10*(∑ m ∈ Z, X m)
  rw [hX,← sum_inter_add_sum_sdiff (interval n) Z X,
    ← sum_inter_add_sum_sdiff (interval n) Z Y]
  omega

theorem margin (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (Z : Finset ℕ), (∀ m ∈ Z, m ≤ n) →
      Z.card*Z.card ≤ K*K*n →
      c.M*c.M*n + 100000*(c.L*n) ≤ 6495704400*n +
        300000000000*((holes n a).length + ∑ m ∈ interval n \ Z, (found c n a m).card) := by
  filter_upwards [eventually_gt_atTop (1:ℕ),stair_floor c,Color.eventually_capacity_precise,
    low_limit c,eventually_atPoint c.b 128 c.start c.stop (by decide) K 1000000,Energy.eventually_charge K 1000000]
    with n hn hf hc hr hx hy a Z hz hsize
  have h₁ := hf.trans (Nat.mul_le_mul_left _
    (floor_le a c.start c.stop (by decide) hn))
  have h₂ := hr a
  have h₃ := hx a Z hz hsize
  have h₄ := hy a Z hz hsize
  have h₅ := Rows.redundancy_le n a
  have h₆ := cost_sum c hn a Z
  omega

theorem many (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (Z : Finset ℕ), (∀ m ∈ Z, m ≤ n) →
      Z.card*Z.card ≤ K*K*n → 50000*(holes n a).length ≤ n →
      n ≤ c.D*(∑ m ∈ interval n \ Z, (found c n a m).card) := by
  filter_upwards [margin c K] with n hh a Z hz hsize hholes
  have h := hh a Z hz hsize
  have hn := Nat.mul_le_mul_right n c.ok
  have hD := Nat.mul_le_mul_right c.D h
  have hhD := Nat.mul_le_mul_right c.D hholes
  apply Nat.le_of_mul_le_mul_left _ (by decide : 0 < 300000000000)
  linarith only [hn,hD,hhD]

#print axioms local_cost
#print axioms cost_sum
#print axioms margin
#print axioms many
end Erdos688.Prefix
