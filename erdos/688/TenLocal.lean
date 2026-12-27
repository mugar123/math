import TenCost
import TenBands

/-!
# De los índices a las clases elegidas por los primos

Se consideran solamente parejas con producto ≤ n. Los primos
de exponente mayor que 16/25 sí entran en la pérdida total.
-/
namespace Erdos688.Ten
open Finset Energy Window PrimeBridge Bands Stair

def incident (S : Finset ℕ) (a : ℕ → ℕ) (m : ℕ) :=
  S.filter (fun p => a p % p = m % p)

noncomputable def points (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :=
  corners n (incident (lower n) a m) (incident (upper n) a m)

noncomputable def links (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :=
  ((stair (89/200) n 64).filter (pairHit a m)).toFinset

noncomputable def rectValue (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :=
  degree (lower n) a m * degree (middle n) a m

theorem links_size {n : ℕ} (hn : 1 < n) (a : ℕ → ℕ) (m : ℕ) :
    (links n a m).card = atPoint (89/200) n 64 a m :=
  List.toFinset_card_of_nodup ((stair_nodup (by norm_num) (by decide) hn).filter _)

theorem links_product {n : ℕ} (hn : 1 < n) (a : ℕ → ℕ) (m : ℕ)
    (e : ℕ × ℕ) (he : e ∈ links n a m) : e.1*e.2 ≤ n := by
  obtain ⟨hl,_⟩ := List.mem_filter.mp (List.mem_toFinset.mp he)
  obtain ⟨i,_,ht⟩ := List.mem_flatMap.mp hl
  obtain ⟨p,hp,ht'⟩ := List.mem_flatMap.mp ht
  obtain ⟨q,hq,rfl⟩ := List.mem_map.mp ht'
  have hn' : 0 < (n:ℝ) := by exact_mod_cast zero_lt_one.trans hn
  let v := edge (89/200) 64 (i+1)
  have hp' : (p:ℝ) ≤ (n:ℝ)^(1-v) := (((mem_band ..).mp (mem_toList.mp hp)).1.2).trans
    (Real.rpow_le_rpow_of_exponent_le (by exact_mod_cast hn.le) (min_le_right _ _))
  have hq' : (q:ℝ) ≤ (n:ℝ)^v := ((mem_band ..).mp (mem_toList.mp hq)).1.2
  have hh := mul_le_mul hp' hq' (Nat.cast_nonneg _) (by positivity)
  rw [← Real.rpow_add hn',sub_add_cancel,Real.rpow_one] at hh
  change p*q ≤ n
  exact_mod_cast hh

theorem links_subset {n : ℕ} (hn : 1 < n) (a : ℕ → ℕ) (m : ℕ) :
    links n a m ⊆ incident (lower n) a m ×ˢ incident (upper n) a m := by
  intro e he
  obtain ⟨hl,hh⟩ := List.mem_filter.mp (List.mem_toFinset.mp he)
  obtain ⟨hp,hq,hpl,hql,hqu⟩ := stair_cut (by norm_num) (by norm_num) (by decide) hn hl
  simp only [pairHit, Bool.and_eq_true, beq_iff_eq] at hh
  have hp' := List.mem_toFinset.mpr ((mem_primes ..).mpr hp)
  have hq' := List.mem_toFinset.mpr ((mem_primes ..).mpr hq)
  rw [primes_eq_band n hn, mem_band] at hp' hq'
  exact mem_product.mpr ⟨mem_filter.mpr ⟨(mem_band ..).mpr
    ⟨⟨hp'.1.1,hpl⟩,hp'.2⟩,hh.1⟩,mem_filter.mpr
    ⟨(mem_band ..).mpr ⟨⟨hql,hqu⟩,hq'.2⟩,hh.2⟩⟩

theorem lower_middle {n : ℕ} (hn : 1 < n) (a : ℕ → ℕ) (m : ℕ) :
    degree (lower n) a m + degree (middle n) a m = (smallHits n a m).length := by
  rw [lower,middle,← Pack.degree_partition (by norm_num) (by norm_num) hn.le,
    ← smallPrimes_eq_band n hn,degree_hits a m (smallPrimes_nodup n),smallHits_eq]

theorem lower_upper {n : ℕ} (hn : 1 < n) (a : ℕ → ℕ) (m : ℕ) :
    degree (lower n) a m + degree (upper n) a m ≤ total (primes n) a m := by
  rw [lower,upper,← Pack.degree_partition (by norm_num) (by norm_num) hn.le]
  have hs : band n (9/25) (16/25) ⊆ (primes n).toFinset := by
    rw [primes_eq_band n hn]
    intro p hp
    obtain ⟨⟨hl,hu⟩,hp'⟩ := (mem_band ..).mp hp
    exact (mem_band ..).mpr ⟨⟨hl,hu.trans (Real.rpow_le_rpow_of_exponent_le
      (by exact_mod_cast hn.le) (by norm_num))⟩,hp'⟩
  exact (Sync.degree_mono hs a m).trans_eq (degree_hits a m (primes_nodup n))

theorem point_cost {n : ℕ} (hn : 1 < n) (a : ℕ → ℕ) (m : ℕ) :
    30*atPoint (89/200) n 64 a m + 8*rectValue n a m ≤
    90*(total (primes n) a m-1) + pairs (smallHits n a m).length + 56*(points n a m).card := by
  have hc : incident (middle n) a m ⊆ incident (upper n) a m :=
    filter_subset_filter _ (middle_sub hn)
  have hprod : ∀ e ∈ incident (lower n) a m ×ˢ incident (middle n) a m, e.1*e.2 ≤ n := by
    intro e he
    obtain ⟨hp,hq⟩ := mem_product.mp he
    exact middle_prod hn (mem_filter.mp hp).1 (mem_filter.mp hq).1
  have h := cost hc hprod (links_subset hn a m) (links_product hn a m)
  rw [links_size hn] at h
  change _ ≤ 90*(degree (lower n) a m+degree (upper n) a m-1) +
    pairs (degree (lower n) a m+degree (middle n) a m) + 56*(points n a m).card at h
  rw [lower_middle hn] at h
  refine h.trans ?_
  exact Nat.add_le_add_right (Nat.add_le_add_right
    (Nat.mul_le_mul_left _ (Nat.sub_le_sub_right (lower_upper hn a m) 1)) _) _

#print axioms links_size
#print axioms links_product
#print axioms links_subset
#print axioms lower_middle
#print axioms lower_upper
#print axioms point_cost
end Erdos688.Ten
