import StairLocal
import EnergyPeak

/-!
# Erdős 688 · Energía de los pares que cruzan el corte

Se aplica la cota de energía a cada rectángulo de la partición.
El número de bloques está fijado antes de tomar el límite. Por eso se
puede descartar cualquier conjunto de K√n puntos a coste o(n).
-/

namespace Erdos688.Stair

open Bands PrimeBridge Finset Filter

theorem atPoint_le (b : ℝ) (n N : ℕ) (a : ℕ → ℕ) (m : ℕ) :
    atPoint b n N a m ≤ (stair b n N).length := List.length_filter_le _ _

private theorem le_half (n p : ℕ) :
    (p : ℝ) ≤ (n : ℝ)^((1 : ℝ)/2) ↔ p*p ≤ n := by
  rw [← Real.sqrt_eq_rpow, Real.le_sqrt (Nat.cast_nonneg _) (Nat.cast_nonneg _), pow_two]
  exact_mod_cast Iff.rfl

theorem leftCount_half (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :
    leftCount (1/2) n a m = (smallHits n a m).length := by
  rw [leftCount, ← List.toFinset_card_of_nodup (smallHits_nodup n a m)]
  congr 1
  ext p
  simp only [mem_filter, List.mem_toFinset, smallHits, List.mem_filter, decide_eq_true_iff,
    le_half]

/-- En el corte 1/2 basta contar los primos hasta el exponente 16/25. -/
theorem atPoint_half (a : ℕ → ℕ) (m : ℕ) {n N : ℕ} (hN : 0 < N) (hn : 1 < n) :
    atPoint (1/2) n N a m ≤ (smallHits n a m).length *
      (shortCount n a m - (smallHits n a m).length) := by
  let T := (hits (primes n) a m).toFinset
  let U := T.filter fun p : ℕ => (p : ℝ) ≤ (n : ℝ)^((16 : ℝ)/25)
  let L := fun p : ℕ => (p : ℝ) ≤ (n : ℝ)^((1 : ℝ)/2)
  have hn' : 1 ≤ (n : ℝ) := by exact_mod_cast hn.le
  have he : U.filter L = T.filter L := by
    ext p
    simp only [U, mem_filter, L]
    exact ⟨fun h => ⟨h.1.1,h.2⟩, fun h => ⟨⟨h.1, h.2.trans
      (Real.rpow_le_rpow_of_exponent_le hn' (by norm_num))⟩, h.2⟩⟩
  have he' : (U.filter L).card = (smallHits n a m).length := by
    rw [he]
    exact leftCount_half n a m
  rw [← he', show shortCount n a m = U.card by rfl,
    ← card_filter_add_card_filter_not (s := U) L, Nat.add_sub_cancel_left, ← card_product, atPoint,
    ← List.toFinset_card_of_nodup ((stair_nodup (le_refl _) hN hn).filter _)]
  apply card_le_card
  intro u hu
  obtain ⟨h,hh⟩ := List.mem_filter.mp (List.mem_toFinset.mp hu)
  obtain ⟨hp,hq,hpl,hql,hqu⟩ := stair_cut (by norm_num) (le_refl _) hN hn h
  simp only [pairHit, Bool.and_eq_true, beq_iff_eq] at hh
  have hpt : u.1 ∈ T := List.mem_toFinset.mpr ((mem_hits n a m _).mpr ⟨hp,hh.1⟩)
  have hqt : u.2 ∈ T := List.mem_toFinset.mpr ((mem_hits n a m _).mpr ⟨hq,hh.2⟩)
  rw [he]
  exact mem_product.mpr ⟨mem_filter.mpr ⟨hpt,hpl⟩,
    mem_filter.mpr ⟨mem_filter.mpr ⟨hqt,hqu⟩, hql.not_ge⟩⟩

theorem atPoint_sum (b : ℝ) (n N : ℕ) (a : ℕ → ℕ) (m : ℕ) :
    atPoint b n N a m =
      ∑ i ∈ Finset.range (N - 1), (hits (Q b n N i) a m).length * (hits (R b n N i) a m).length := by
  rw [atPoint, stair, List.filter_flatMap, List.length_flatMap, ← List.sum_toFinset _
    List.nodup_range, List.toFinset_range]
  exact sum_congr rfl fun _ _ => cross_hits _ _ a m

private theorem block_energy {b : ℝ} {n N i K D : ℕ} (a : ℕ → ℕ) (Z : Finset ℕ)
    (hb : 9/25 < b) (hb' : b ≤ 1/2) (hN : 0 < N) (hn : 1 < n) (hi : i < N-1)
    (hz : ∀ m ∈ Z, m ≤ n) (hsize : Z.card * Z.card ≤ K*K*n)
    (hs : (smallPrimes n).length * (smallPrimes n).length ≤ n)
    (hle : Energy.factor D K * (stair b n N).length ≤ n) :
    D * (∑ m ∈ Z, (hits (Q b n N i) a m).length * (hits (R b n N i) a m).length) ≤ n := by
  by_cases hQ : Q b n N i = []
  · simp [hQ, hits]
  by_cases hR : R b n N i = []
  · simp [hR, hits]
  have hmem {p q : ℕ} (hp : p ∈ Q b n N i) (hq : q ∈ R b n N i) : (p,q) ∈ stair b n N := by
    exact List.mem_flatMap.mpr ⟨i, List.mem_range.mpr hi,
      List.mem_flatMap.mpr ⟨p,hp,List.mem_map.mpr ⟨q,hq,rfl⟩⟩⟩
  obtain ⟨p,hp⟩ := List.exists_mem_of_ne_nil _ hQ
  obtain ⟨q,hq⟩ := List.exists_mem_of_ne_nil _ hR
  let S := (Q b n N i).toFinset
  let T := (R b n N i).toFinset
  have hS (x : ℕ) (hx : x ∈ S) : Admissible n x ∧ x * x ≤ n := by
    obtain ⟨had,_,hcut,_⟩ := stair_cut hb hb' hN hn (hmem (List.mem_toFinset.mp hx) hq)
    have hn' : 1 ≤ (n : ℝ) := by exact_mod_cast hn.le
    exact ⟨had, (le_half n x).mp (hcut.trans (Real.rpow_le_rpow_of_exponent_le hn' hb'))⟩
  have hT (y : ℕ) (hy : y ∈ T) : Admissible n y :=
    (stair_cut hb hb' hN hn (hmem hp (List.mem_toFinset.mp hy))).2.1
  have hsub : S ⊆ (smallPrimes n).toFinset := by
    intro x hx
    exact List.mem_toFinset.mpr (List.mem_filter.mpr ⟨(mem_primes n x).mpr (hS x hx).1,
      decide_eq_true (hS x hx).2⟩)
  have hc := card_le_card hsub
  rw [List.toFinset_card_of_nodup (smallPrimes_nodup n)] at hc
  have hst : Energy.factor D K * S.card * T.card ≤ n := by
    have hu : (block b n N i).length ≤ (stair b n N).length := by
      rw [stair, List.length_flatMap]
      exact List.le_sum_of_mem (List.mem_map.mpr ⟨i,List.mem_range.mpr hi,rfl⟩)
    rw [block, cross_length] at hu
    rw [Nat.mul_assoc]
    exact (Nat.mul_le_mul_left _ ((Nat.mul_le_mul (List.toFinset_card_le _)
      (List.toFinset_card_le _)).trans hu)).trans hle
  have h := Energy.local_cross_bound a (fun x hx => (hS x hx).1) hT hz hsize
    ((Nat.mul_le_mul hc hc).trans hs) hst
  have hqn : (Q b n N i).Nodup := nodup_toList _
  have hrn : (R b n N i).Nodup := nodup_toList _
  simpa only [S, T, Energy.degree_hits a _ hqn, Energy.degree_hits a _ hrn] using h

/-- Uniformidad en los residuos y en la elección de las excepciones. -/
theorem eventually_atPoint (b : ℝ) (N : ℕ) (hb : 9/25 < b) (hb' : b ≤ 1/2)
    (hN : 0 < N) (K D : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (Z : Finset ℕ), (∀ m ∈ Z, m ≤ n) →
      Z.card*Z.card ≤ K*K*n → D * (∑ m ∈ Z, atPoint b n N a m) ≤ n := by
  filter_upwards [eventually_gt_atTop (1 : ℕ), eventually_small_product 1,
    eventually_length_upper b N hb hb' hN (Energy.factor (N*D) K)]
    with n hn hs hle a Z hz hsize
  rw [Nat.one_mul] at hs
  have he := sum_le_sum (s := Finset.range (N - 1)) (fun i hi =>
    block_energy a Z hb hb' hN hn (mem_range.mp hi) hz hsize hs hle)
  rw [← mul_sum, sum_const, card_range, smul_eq_mul] at he
  apply Nat.le_of_mul_le_mul_left _ hN
  simp only [atPoint_sum]
  rw [← Nat.mul_assoc, sum_comm]
  exact he.trans (Nat.mul_le_mul_right _ (Nat.sub_le _ _))

/-- Para a lo sumo K√n excepciones, el término de error puede hacerse
    menor o igual que 9n/D para cualquier D positivo fijado de antemano. -/
theorem eventually_stair_bound (b : ℝ) (N : ℕ) (hb : 9/25 < b) (hb' : b ≤ 1/2)
    (hN : 0 < N) (K D : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (Z : Finset ℕ), (∀ m ∈ Z, m ≤ n) →
      Z.card*Z.card ≤ K*K*n →
      (∀ m, 1 ≤ m → m ≤ n → m ∉ Z →
        shortCount n a m ≤ 10 ∨ leftCount b n a m ≤ 2 ∨ rightCount b n a m ≤ 2) →
      D * (9 * ((stair b n N).map (fun t => n / (t.1 * t.2))).sum + 25*n) ≤
        D * (25*capacity n + 25*(Peak.holes n a).length) + 9*n := by
  filter_upwards [eventually_gt_atTop (1 : ℕ), eventually_atPoint b N hb hb' hN K D]
    with n hn he a Z hz hsize h
  refine (Nat.mul_le_mul_left D (stair_sum_bound a Z hb hb' hN hn h)).trans ?_
  rw [Nat.mul_add D (_ + _) (9 * _), Nat.mul_left_comm D 9]
  exact Nat.add_le_add_left (Nat.mul_le_mul_left 9 (he a Z hz hsize)) _

#print axioms atPoint_half
#print axioms atPoint_le
#print axioms leftCount_half
#print axioms atPoint_sum
#print axioms eventually_atPoint
#print axioms eventually_stair_bound
end Erdos688.Stair
