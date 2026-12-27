import Staircase
import Peak

/-!
# Erdős 688 · Recuento local de pares a ambos lados de un corte

Los segundos primos de los bloques sucesivos pertenecen a intervalos disjuntos.
Cada par incide a lo sumo una vez en cada punto. Si la multiplicidad total no
llega a once o cualquiera de los lados no llega a tres, el coste es a lo sumo
25/9 por incidencia redundante.
-/

namespace Erdos688.Stair

open Bands PrimeBridge Finset

noncomputable def leftCount (b : ℝ) (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :=
  ((hits (primes n) a m).toFinset.filter fun p : ℕ => (p : ℝ) ≤ (n : ℝ) ^ b).card

noncomputable def rightCount (b : ℝ) (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :=
  ((hits (primes n) a m).toFinset.filter fun p : ℕ => ¬ (p : ℝ) ≤ (n : ℝ) ^ b).card

noncomputable def peaks (b : ℝ) (n : ℕ) (a : ℕ → ℕ) :=
  (List.range' 1 n).toFinset.filter fun m =>
    11 ≤ total (primes n) a m ∧ 3 ≤ leftCount b n a m ∧ 3 ≤ rightCount b n a m

noncomputable def atPoint (b : ℝ) (n N : ℕ) (a : ℕ → ℕ) (m : ℕ) :=
  ((stair b n N).filter (pairHit a m)).length

theorem mem_peaks (b : ℝ) (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :
    m ∈ peaks b n a ↔ 1 ≤ m ∧ m ≤ n ∧ 11 ≤ total (primes n) a m ∧
      3 ≤ leftCount b n a m ∧ 3 ≤ rightCount b n a m := by
  simp only [peaks, mem_filter, List.mem_toFinset, List.mem_range'_1]
  omega

theorem counts_eq (b : ℝ) (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :
    leftCount b n a m + rightCount b n a m = total (primes n) a m := by
  rw [leftCount, rightCount, card_filter_add_card_filter_not,
    List.toFinset_card_of_nodup (hits_nodup n a m)]
  rfl

private theorem block_mem {b : ℝ} {n N i : ℕ} {u : ℕ × ℕ} (h : u ∈ block b n N i) :
    u.1 ∈ Q b n N i ∧ u.2 ∈ R b n N i := by
  obtain ⟨p,hp,hm⟩ := List.mem_flatMap.mp h
  obtain ⟨q,hq,rfl⟩ := List.mem_map.mp hm
  exact ⟨hp,hq⟩

private theorem block_nd (b : ℝ) (n N i : ℕ) : (block b n N i).Nodup := by
  have hQ : (Q b n N i).Nodup := nodup_toList _
  have hR : (R b n N i).Nodup := nodup_toList _
  apply List.nodup_flatMap.mpr
  refine ⟨fun p _ => hR.map (fun x y h => (Prod.mk.inj h).2), ?_⟩
  apply List.Pairwise.imp_of_mem _ hQ
  intro p q _ _ hne
  apply List.disjoint_left.mpr
  intro u hp hq
  obtain ⟨x,_,rfl⟩ := List.mem_map.mp hp
  obtain ⟨y,_,he⟩ := List.mem_map.mp hq
  exact hne (Prod.mk.inj he).1.symm

theorem stair_nodup {b : ℝ} {n N : ℕ} (hb' : b ≤ 1 / 2) (hN : 0 < N) (hn : 1 < n) :
    (stair b n N).Nodup := by
  have hn' : 1 ≤ (n : ℝ) := by exact_mod_cast hn.le
  apply List.nodup_flatMap.mpr
  refine ⟨fun i _ => block_nd b n N i, ?_⟩
  apply List.Pairwise.imp_of_mem _ List.pairwise_lt_range
  intro i j _ _ hij
  apply List.disjoint_left.mpr
  intro u hi hj
  have h₁ := ((mem_band _ _ _ _).mp (mem_toList.mp (block_mem hi).2)).1.2
  have h₂ := ((mem_band _ _ _ _).mp (mem_toList.mp (block_mem hj).2)).1.1
  exact h₂.not_ge (h₁.trans (Real.rpow_le_rpow_of_exponent_le hn'
    ((edge_strictMono b N hb' hN).monotone hij)))

private theorem make_admissible {n p : ℕ} (hp : p.Prime)
    (hl : (n : ℝ) ^ ((9 : ℝ)/25) < (p : ℝ)) (hu : (p : ℝ) ≤ (n : ℝ)) :
    Admissible n p := by
  have hc : (n : ℝ) ^ ((9 : ℝ)/25) < (p : ℝ) ↔ n^9 < p^25 := by
    simpa only [Nat.cast_ofNat] using rational_cut_iff n p 9 (k := 25) (by decide)
  exact ⟨(prime_iff_isPrime p).mp hp, hc.mp hl, by exact_mod_cast hu⟩

theorem stair_cut {b : ℝ} {n N : ℕ} (hb : 9/25 < b) (hb' : b ≤ 1 / 2)
    (hN : 0 < N) (hn : 1 < n) {u : ℕ × ℕ} (hu : u ∈ stair b n N) :
    Admissible n u.1 ∧ Admissible n u.2 ∧
      (u.1 : ℝ) ≤ (n : ℝ)^b ∧ (n : ℝ)^b < (u.2 : ℝ) ∧ (u.2 : ℝ) ≤ (n : ℝ)^((16 : ℝ)/25) := by
  obtain ⟨i, hi, hblock⟩ := List.mem_flatMap.mp hu
  obtain ⟨hp,hq⟩ := block_mem hblock
  obtain ⟨⟨hpl,hpu⟩,hp'⟩ := (mem_band _ _ _ _).mp (mem_toList.mp hp)
  obtain ⟨⟨hql,hqu⟩,hq'⟩ := (mem_band _ _ _ _).mp (mem_toList.mp hq)
  have hn' : 1 ≤ (n : ℝ) := by exact_mod_cast hn.le
  have mono := (edge_strictMono b N hb' hN).monotone
  have h₀ : b ≤ edge b N i := by
    simpa only [edge_zero] using mono (Nat.zero_le i)
  have hi' : i+1 ≤ N := by have := List.mem_range.mp hi; omega
  have h₁ : edge b N (i+1) ≤ 1 := by
    have := mono hi'
    rw [edge_last b N hN] at this
    linarith
  have hle : (n : ℝ)^b ≤ (n : ℝ) := by
    simpa using Real.rpow_le_rpow_of_exponent_le hn' (show b ≤ 1 by linarith)
  have hpc := hpu.trans (Real.rpow_le_rpow_of_exponent_le hn' (min_le_left _ _))
  have hqc := (Real.rpow_le_rpow_of_exponent_le hn' h₀).trans_lt hql
  refine ⟨make_admissible hp' hpl (hpc.trans hle), make_admissible hq' ?_ ?_, hpc, hqc, ?_⟩
  · exact (Real.rpow_le_rpow_of_exponent_le hn' hb.le).trans_lt hqc
  · simpa using hqu.trans (Real.rpow_le_rpow_of_exponent_le hn' h₁)

  · apply hqu.trans
    apply Real.rpow_le_rpow_of_exponent_le hn'
    have := mono hi'
    rw [edge_last b N hN] at this
    linarith

noncomputable def shortCount (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :=
  ((hits (primes n) a m).toFinset.filter fun p : ℕ => (p : ℝ) ≤ (n : ℝ)^((16 : ℝ)/25)).card

theorem floor_le {b : ℝ} {n N : ℕ} (a : ℕ → ℕ)
    (hb : 9/25 < b) (hb' : b ≤ 1/2) (hN : 0 < N) (hn : 1 < n) :
    ((stair b n N).map (fun t => n / (t.1 * t.2))).sum ≤ jointCount n a (stair b n N) := by
  refine (joint_bounds n a _ ?_).1
  intro u hu
  obtain ⟨hp,hq,hl,hr,_⟩ := stair_cut hb hb' hN hn hu
  refine ⟨hp.1, hq.1, ?_⟩
  intro he
  rw [he] at hl
  exact hr.not_ge hl

theorem point_bound {b : ℝ} {n N : ℕ} (a : ℕ → ℕ) (m : ℕ)
    (hb : 9/25 < b) (hb' : b ≤ 1/2) (hN : 0 < N) (hn : 1 < n) :
    atPoint b n N a m ≤ leftCount b n a m * rightCount b n a m ∧
    ∃ j k : ℕ, j + k = shortCount n a m ∧ atPoint b n N a m ≤ j*k := by
  let T := (hits (primes n) a m).toFinset
  let U := T.filter fun p : ℕ => (p : ℝ) ≤ (n : ℝ)^((16 : ℝ)/25)
  let L := fun p : ℕ => (p : ℝ) ≤ (n : ℝ)^b
  let R := fun p => ¬L p
  have aux (V : Finset ℕ) (hV : U ⊆ V) :
      atPoint b n N a m ≤ (V.filter L).card * (V.filter R).card := by
    rw [atPoint, ← List.toFinset_card_of_nodup ((stair_nodup hb' hN hn).filter _),
      ← card_product]
    apply card_le_card
    intro u hu
    obtain ⟨h,hh⟩ := List.mem_filter.mp (List.mem_toFinset.mp hu)
    obtain ⟨hp,hq,hpl,hql,hqu⟩ := stair_cut hb hb' hN hn h
    simp only [pairHit, Bool.and_eq_true, beq_iff_eq] at hh
    have hpu : (u.1 : ℝ) ≤ (n : ℝ)^((16 : ℝ)/25) := (hpl.trans hql.le).trans hqu
    have hpt : u.1 ∈ T := List.mem_toFinset.mpr ((mem_hits n a m _).mpr ⟨hp,hh.1⟩)
    have hqt : u.2 ∈ T := List.mem_toFinset.mpr ((mem_hits n a m _).mpr ⟨hq,hh.2⟩)
    exact mem_product.mpr ⟨mem_filter.mpr ⟨hV (mem_filter.mpr ⟨hpt,hpu⟩), hpl⟩,
      mem_filter.mpr ⟨hV (mem_filter.mpr ⟨hqt,hqu⟩), hql.not_ge⟩⟩
  exact ⟨aux T (filter_subset _ _), _, _, card_filter_add_card_filter_not L, aux U (by rfl)⟩

theorem cut_cost (j k : ℕ) (h : j+k ≤ 10 ∨ j ≤ 2 ∨ k ≤ 2) :
    9 * (j*k) ≤ 25 * (j+k-1) := by
  rcases h with h | h | h
  · have hj : j ≤ 10 := by omega
    interval_cases j <;> omega
  · interval_cases j <;> omega
  · interval_cases k <;> omega

theorem shortCount_le (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :
    shortCount n a m ≤ total (primes n) a m := by
  rw [total, ← List.toFinset_card_of_nodup (hits_nodup n a m)]
  exact card_filter_le _ _

/-- El término de error cuenta las incidencias reales en las excepciones. -/
theorem stair_sum_bound {b : ℝ} {n N : ℕ} (a : ℕ → ℕ) (Z : Finset ℕ)
    (hb : 9/25 < b) (hb' : b ≤ 1/2) (hN : 0 < N) (hn : 1 < n)
    (hz : ∀ m, 1 ≤ m → m ≤ n → m ∉ Z →
      shortCount n a m ≤ 10 ∨ leftCount b n a m ≤ 2 ∨ rightCount b n a m ≤ 2) :
    9 * ((stair b n N).map (fun t => n / (t.1 * t.2))).sum + 25*n ≤
      25*capacity n + 25*(Peak.holes n a).length + 9 * (∑ m ∈ Z, atPoint b n N a m) := by
  let T := total (primes n) a
  let X := atPoint b n N a
  let I := (List.range' 1 n).toFinset
  have step : ∀ m ∈ I, 9 * X m + 25 ≤ 25 * T m +
      25 * (if T m = 0 then 1 else 0) + 9 * (if m ∈ Z then X m else 0) := by
    intro m hm
    obtain ⟨hl,hu⟩ := List.mem_range'_1.mp (List.mem_toFinset.mp hm)
    have hbase : 25 * (T m - 1) + 25 ≤ 25 * T m + 25 * (if T m = 0 then 1 else 0) := by
      split <;> omega
    by_cases h : m ∈ Z
    · rw [ite_eq_left h]
      omega
    rw [ite_eq_right h]
    obtain ⟨hx,j,k,he,hx'⟩ := point_bound a m hb hb' hN hn
    have hc : 9 * X m ≤ 25 * (T m - 1) := by
      rcases hz m hl (by omega) h with hshort | hside
      · refine (Nat.mul_le_mul_left 9 hx').trans ((cut_cost j k (Or.inl (he ▸ hshort))).trans ?_)
        rw [he]
        exact Nat.mul_le_mul_left _ (Nat.sub_le_sub_right (shortCount_le n a m) _)
      · unfold T
        rw [← counts_eq b n a m]
        exact (Nat.mul_le_mul_left 9 hx).trans (cut_cost _ _ (Or.inr hside))
    omega
  have sumX : ((stair b n N).map (fun t => n / (t.1 * t.2))).sum ≤ ∑ m ∈ I, X m := by
    rw [List.sum_toFinset _ (List.nodup_range' 1)]
    exact floor_le a hb hb' hN hn
  have sumT : (∑ m ∈ I, T m) ≤ capacity n := by
    rw [List.sum_toFinset _ (List.nodup_range' 1)]
    exact incidences_le_capacity n a
  have cardI : I.card = n := by
    rw [List.toFinset_card_of_nodup (List.nodup_range' 1), List.length_range']
  have sum0 : (∑ m ∈ I, if T m = 0 then 1 else 0) = (Peak.holes n a).length := by
    rw [← card_filter, Peak.holes, ← List.toFinset_card_of_nodup ((List.nodup_range' 1).filter _)]
    congr 1
    ext m
    simp [I, T]
  have sumZ : (∑ m ∈ I, if m ∈ Z then X m else 0) ≤ ∑ m ∈ Z, X m := by
    rw [← sum_filter]
    apply sum_le_sum_of_subset_of_nonneg
    · exact fun m hm => (mem_filter.mp hm).2
    · exact fun _ _ _ => Nat.zero_le _
  have hs := sum_le_sum step
  rw [sum_add_distrib, sum_const, cardI, smul_eq_mul, ← mul_sum, sum_add_distrib,
      sum_add_distrib, ← mul_sum, ← mul_sum, ← mul_sum, sum0] at hs
  change _ ≤ _ + 9 * (∑ m ∈ Z, X m)
  omega

theorem sum_point_le (b : ℝ) (n N : ℕ) (a : ℕ → ℕ) (Z : Finset ℕ) :
    (∑ m ∈ Z, atPoint b n N a m) ≤ Z.card * (stair b n N).length := by
  refine (sum_le_sum (s := Z) (f := atPoint b n N a)
    (g := fun _ => (stair b n N).length) (fun m _ => List.length_filter_le _ _)).trans ?_
  rw [sum_const, smul_eq_mul]

/-- Basta controlar la multiplicidad hasta el exponente 16/25, sin restricciones
    sobre la elección de las clases para primos mayores. -/
theorem stair_exception_bound {b : ℝ} {n N : ℕ} (a : ℕ → ℕ) (Z : Finset ℕ)
    (hb : 9/25 < b) (hb' : b ≤ 1/2) (hN : 0 < N) (hn : 1 < n)
    (hz : ∀ m ≤ n, m ∉ Z → shortCount n a m ≤ 10) :
    9 * ((stair b n N).map (fun t => n / (t.1 * t.2))).sum + 25*n ≤
      25*capacity n + 25*(Peak.holes n a).length + 9 * Z.card * (stair b n N).length := by
  refine (stair_sum_bound a Z hb hb' hN hn
    (fun m _ hm h => Or.inl (hz m hm h))).trans ?_
  rw [Nat.mul_assoc 9 Z.card]
  exact Nat.add_le_add_left (Nat.mul_le_mul_left 9 (sum_point_le b n N a Z)) _

theorem stair_peaks_bound {b : ℝ} {n N : ℕ} (a : ℕ → ℕ)
    (hb : 9/25 < b) (hb' : b ≤ 1/2) (hN : 0 < N) (hn : 1 < n) :
    9 * ((stair b n N).map (fun t => n / (t.1 * t.2))).sum + 25*n ≤
      25*capacity n + 25*(Peak.holes n a).length +
        9 * (∑ m ∈ peaks b n a, atPoint b n N a m) := by
  apply stair_sum_bound a _ hb hb' hN hn
  intro m hl hu h
  rw [mem_peaks] at h
  have := shortCount_le n a m
  omega

theorem peak_mass {b : ℝ} {n N : ℕ} {a : ℕ → ℕ}
    (hb : 9/25 < b) (hb' : b ≤ 1/2) (hN : 0 < N) (hn : 1 < n)
    (hf : 602*n ≤ 10000*((stair b n N).map (fun t => n / (t.1 * t.2))).sum)
    (hc : 100000 * capacity n ≤ 102166*n) (hcov : Covers n a) :
    3*n ≤ 100000 * (∑ m ∈ peaks b n a, atPoint b n N a m) := by
  have hz : Peak.holes n a = [] := by
    apply List.filter_eq_nil_iff.mpr
    intro m hm
    obtain ⟨hl,hu⟩ := List.mem_range'_1.mp hm
    have := (covers_iff_total n a).mp hcov m hl (by omega)
    simp [Nat.ne_of_gt this]
  have h := stair_peaks_bound a hb hb' hN hn
  rw [hz, List.length_nil] at h
  omega

theorem peak_count {b : ℝ} {n N : ℕ} {a : ℕ → ℕ}
    (hb : 9/25 < b) (hb' : b ≤ 1/2) (hN : 0 < N) (hn : 1 < n)
    (hf : 602*n ≤ 10000*((stair b n N).map (fun t => n / (t.1 * t.2))).sum)
    (hc : 100000 * capacity n ≤ 102166*n) (hcov : Covers n a) :
    3*n ≤ 100000 * ((peaks b n a).card * (stair b n N).length) :=
  (peak_mass hb hb' hN hn hf hc hcov).trans
    (Nat.mul_le_mul_left _ (sum_point_le b n N a (peaks b n a)))

#print axioms stair_nodup
#print axioms counts_eq
#print axioms floor_le
#print axioms point_bound
#print axioms cut_cost
#print axioms stair_sum_bound
#print axioms stair_exception_bound
#print axioms stair_peaks_bound
#print axioms peak_mass
#print axioms peak_count
end Erdos688.Stair
