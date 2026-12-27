import LocalProblem
import ColorTight
import Eleven

/-!
# Erdős 688 · Masa mínima de las filas locales

Se toma una sola orientación de cada par de primos pequeños. Se añaden los
pares de la escalera que cruzan la raíz cuadrada. Cuando q > ⌊n/p⌋ el
sumando es cero, de modo que no hace falta incluir q en la fila local.
-/
namespace Erdos688.Local
open Finset Filter PrimeBridge Bands Color Stair

private def smallPairs (n : ℕ) := (offDiag (smallPrimes n)).toFinset

private theorem mem_smallPairs {n : ℕ} {t : ℕ × ℕ} :
    t ∈ smallPairs n ↔ t.1 ∈ smallPrimes n ∧ t.2 ∈ smallPrimes n ∧ t.1 ≠ t.2 := by
  rw [smallPairs, List.mem_toFinset, PrimeBridge.offDiag]
  constructor
  · intro ht
    obtain ⟨p,hp,h⟩ := List.mem_flatMap.mp ht
    obtain ⟨q,hq,rfl⟩ := List.mem_map.mp h
    obtain ⟨hq,hne⟩ := List.mem_filter.mp hq
    exact ⟨hp,hq,(bne_iff_ne.mp hne).symm⟩
  · rintro ⟨hp,hq,hne⟩
    exact List.mem_flatMap.mpr ⟨t.1,hp,List.mem_map.mpr
      ⟨t.2,List.mem_filter.mpr ⟨hq,bne_iff_ne.mpr hne.symm⟩,rfl⟩⟩

private theorem offDiag_nd (n : ℕ) : (offDiag (smallPrimes n)).Nodup := by
  have hn := smallPrimes_nodup n
  apply List.nodup_flatMap.mpr
  refine ⟨fun p _ => (hn.filter _).map (fun _ _ h => (Prod.mk.inj h).2), ?_⟩
  apply List.Pairwise.imp_of_mem _ hn
  intro p q _ _ hne
  apply List.disjoint_left.mpr
  intro t hp hq
  obtain ⟨_,_,rfl⟩ := List.mem_map.mp hp
  obtain ⟨_,_,he⟩ := List.mem_map.mp hq
  exact hne (Prod.mk.inj he).1.symm

private def increasing (n : ℕ) := (smallPairs n).filter fun t => t.1 < t.2

private theorem pairFloor_twice (n : ℕ) :
    pairFloor n = 2 * ∑ t ∈ increasing n, n / (t.1 * t.2) := by
  let f := fun t : ℕ × ℕ => n / (t.1 * t.2)
  have he : ∑ t ∈ increasing n, f t =
      ∑ t ∈ smallPairs n with ¬ t.1 < t.2, f t := by
    refine sum_bij' (fun t _ => t.swap) (fun t _ => t.swap) ?_ ?_
      (fun _ _ => rfl) (fun _ _ => rfl) ?_
    · intro t ht
      obtain ⟨h,hl⟩ := mem_filter.mp ht
      obtain ⟨hp,hq,hne⟩ := mem_smallPairs.mp h
      exact mem_filter.mpr ⟨mem_smallPairs.mpr ⟨hq,hp,hne.symm⟩,not_lt_of_ge hl.le⟩
    · intro t ht
      obtain ⟨h,hl⟩ := mem_filter.mp ht
      obtain ⟨hp,hq,hne⟩ := mem_smallPairs.mp h
      exact mem_filter.mpr ⟨mem_smallPairs.mpr ⟨hq,hp,hne.symm⟩,
        lt_of_le_of_ne (le_of_not_gt hl) hne.symm⟩
    · intro t _
      simp [f, Nat.mul_comm]
  rw [pairFloor, ← List.sum_toFinset _ (offDiag_nd n), two_mul]
  change ∑ t ∈ smallPairs n, f t = (∑ t ∈ increasing n, f t) + ∑ t ∈ increasing n, f t
  exact (sum_filter_add_sum_filter_not (smallPairs n) (fun t => t.1 < t.2) f).symm.trans
    (congrArg ((∑ t ∈ increasing n, f t) + ·) he.symm)

private theorem row_le (n : ℕ) (T : Finset (ℕ × ℕ))
    (hT : ∀ t ∈ T, t.1 ∈ smallPrimes n ∧ t.1 < t.2 ∧ t.2.Prime) :
    ∑ t ∈ T, n / (t.1 * t.2) ≤ ∑ p ∈ (smallPrimes n).toFinset, floorSum (n/p) p := by
  have hfst : ∀ t ∈ T, t.1 ∈ (smallPrimes n).toFinset :=
    fun t ht => List.mem_toFinset.mpr (hT t ht).1
  rw [← sum_fiberwise_of_maps_to hfst]
  refine sum_le_sum fun p _ => ?_
  let U := T.filter fun t => t.1 = p
  have hinj : Set.InjOn Prod.snd (U : Set (ℕ × ℕ)) := by
    intro x hx y hy hxy
    exact Prod.ext ((mem_filter.mp hx).2.trans (mem_filter.mp hy).2.symm) hxy
  have hsub : ((U.image Prod.snd).filter fun q => q ≤ n / p) ⊆ mods (n/p) p := by
    intro q hq
    obtain ⟨hm,hle⟩ := mem_filter.mp hq
    obtain ⟨t,ht,rfl⟩ := mem_image.mp hm
    obtain ⟨ht',he⟩ := mem_filter.mp ht
    obtain ⟨_,hlt,hpr⟩ := hT t ht'
    exact mem_filter.mpr ⟨mem_Ioc.mpr ⟨he ▸ hlt, hle⟩, hpr⟩
  calc
    _ = ∑ q ∈ U.image Prod.snd, n / p / q := by
      rw [sum_image hinj]
      refine sum_congr rfl fun t ht => ?_
      rw [(mem_filter.mp ht).2, Nat.div_div_eq_div_mul]
    _ = ∑ q ∈ U.image Prod.snd with q ≤ n / p, n / p / q := by
      symm
      exact sum_filter_of_ne fun q _ h => le_of_not_gt fun hq => h (Nat.div_eq_of_lt hq)
    _ ≤ _ := sum_le_sum_of_subset hsub

private theorem stair_pair {n : ℕ} (hn : 1 < n) {t : ℕ × ℕ}
    (ht : t ∈ stair (1/2) n 128) :
    t.1 ∈ smallPrimes n ∧ t.1 < t.2 ∧ t.2.Prime ∧ n < t.2 * t.2 := by
  obtain ⟨hp,hq,hpl,hql,_⟩ :=
    stair_cut (by norm_num : (9:ℝ)/25 < 1/2) le_rfl (by decide : 0 < 128) hn ht
  have he (r : ℕ) : (r:ℝ) ≤ (n:ℝ)^((1:ℝ)/2) ↔ r*r ≤ n := by
    rw [← Real.sqrt_eq_rpow, Real.le_sqrt (Nat.cast_nonneg _) (Nat.cast_nonneg _), pow_two]
    exact_mod_cast Iff.rfl
  exact ⟨List.mem_filter.mpr ⟨(mem_primes n _).mpr hp, decide_eq_true ((he _).mp hpl)⟩,
    Nat.cast_lt.mp (hpl.trans_lt hql), (prime_iff_isPrime _).mpr hq.1,
    lt_of_not_ge fun h => hql.not_ge ((he _).mpr h)⟩

theorem floor_sum_lower {n : ℕ} (hn : 1 < n) :
    pairFloor n + 2 * ((stair (1/2) n 128).map (fun t => n / (t.1 * t.2))).sum ≤
      2 * (∑ p ∈ (smallPrimes n).toFinset, floorSum (n/p) p) := by
  let T := (stair (1/2) n 128).toFinset
  have hdis : Disjoint (increasing n) T := by
    refine disjoint_left.mpr fun t ht ht' => ?_
    have hq := (mem_smallPairs.mp (mem_filter.mp ht).1).2.1
    have hle : t.2 * t.2 ≤ n := of_decide_eq_true (List.mem_filter.mp hq).2
    exact (stair_pair hn (List.mem_toFinset.mp ht')).2.2.2.not_ge hle
  have hnd := stair_nodup (le_refl ((1:ℝ)/2)) (by decide : 0 < 128) hn
  rw [pairFloor_twice, ← List.sum_toFinset _ hnd, ← Nat.mul_add, ← sum_union hdis]
  apply Nat.mul_le_mul_left
  apply row_le
  intro t ht
  rcases mem_union.mp ht with ht|ht
  · obtain ⟨ht',hlt⟩ := mem_filter.mp ht
    obtain ⟨hp,hq,_⟩ := mem_smallPairs.mp ht'
    exact ⟨hp,hlt,(prime_iff_isPrime _).mpr
      ((mem_primes n _).mp (List.mem_filter.mp hq).1).1⟩
  · obtain ⟨hp,hlt,hq,_⟩ := stair_pair hn (List.mem_toFinset.mp ht)
    exact ⟨hp,hlt,hq⟩

theorem eventual_floor_sum :
    ∀ᶠ n : ℕ in atTop, 98007461*n ≤
      1000000000 * (∑ p ∈ (smallPrimes n).toFinset, floorSum (n / p) p) := by
  filter_upwards [eventually_gt_atTop (1:ℕ), floor_half,
    tendsto_pairFloor.eventually_const_lt log_small_sq_precise] with n hn hs h
  have hh := (div_lt_div_iff₀ (by norm_num) (Nat.cast_pos.mpr (Nat.zero_lt_of_lt hn))).mp h
  rw [mul_comm _ (1000000000:ℝ)] at hh
  have hf : 107914922 * n ≤ 1000000000 * pairFloor n := by exact_mod_cast hh.le
  have hl := floor_sum_lower hn
  omega

#print axioms floor_sum_lower
#print axioms eventual_floor_sum
end Erdos688.Local
