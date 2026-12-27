import BandProducts
import PairLimit

/-!
# Erdős 688 · Pares que cruzan el corte b

Dividimos el intervalo de exponentes (b, 1 − 9/25] en N partes iguales.
Cada primo del intervalo i se empareja con los primos de la franja
(9/25, min(b, 1 − v_{i+1})]. El último rectángulo es vacío y se omite.
-/

open Filter Topology
namespace Erdos688.Stair
open Bands PrimeBridge

noncomputable def edge (b : ℝ) (N i : ℕ) : ℝ := b + (1 - 9 / 25 - b) * i / N

noncomputable def Q (b : ℝ) (n N i : ℕ) :=
  (band n (9 / 25) (min b (1 - edge b N (i + 1)))).toList

noncomputable def R (b : ℝ) (n N i : ℕ) :=
  (band n (edge b N i) (edge b N (i + 1))).toList

noncomputable def block (b : ℝ) (n N i : ℕ) :=
  (Q b n N i).flatMap (fun p => (R b n N i).map (fun q => (p,q)))

noncomputable def stair (b : ℝ) (n N : ℕ) :=
  (List.range (N - 1)).flatMap (block b n N)

noncomputable def constant (b : ℝ) (N : ℕ) : ℝ :=
  ∑ i ∈ Finset.range (N - 1),
    Real.log (min b (1 - edge b N (i + 1)) / (9 / 25)) *
      Real.log (edge b N (i + 1) / edge b N i)

theorem edge_zero (b : ℝ) (N : ℕ) : edge b N 0 = b := by simp [edge]

theorem edge_last (b : ℝ) (N : ℕ) (hN : 0 < N) : edge b N N = 1 - 9 / 25 := by
  rw [edge, mul_div_cancel_right₀ _ (Nat.cast_pos.mpr hN).ne']
  ring

theorem edge_strictMono (b : ℝ) (N : ℕ) (hb' : b ≤ 1 / 2) (hN : 0 < N) :
    StrictMono (edge b N) := by
  intro i j hij
  unfold edge
  exact add_lt_add_right (div_lt_div_of_pos_right
    (mul_lt_mul_of_pos_left (Nat.cast_lt.mpr hij) (by linarith)) (Nat.cast_pos.mpr hN)) _

private theorem edge_bounds (b : ℝ) (N i : ℕ) (hb : 9 / 25 < b) (hb' : b ≤ 1 / 2)
    (hN : 0 < N) (hi : i < N - 1) :
    9 / 25 < min b (1 - edge b N (i + 1)) ∧
      0 < edge b N i ∧ edge b N i < edge b N (i + 1) := by
  have hm := edge_strictMono b N hb' hN
  have hl := hm.monotone (Nat.zero_le i)
  have hr := hm (show i + 1 < N by omega)
  rw [edge_zero] at hl
  rw [edge_last b N hN] at hr
  exact ⟨lt_min hb (by linarith), by linarith, hm (Nat.lt_succ_self i)⟩

private theorem block_mass (b : ℝ) (n N i : ℕ) :
    pairMass (block b n N i) =
      (∑ p ∈ band n (9 / 25) (min b (1 - edge b N (i + 1))), (p:ℝ)⁻¹) *
        ∑ q ∈ band n (edge b N i) (edge b N (i + 1)), (q:ℝ)⁻¹ := by
  rw [pairMass, block, List.map_flatMap, List.flatMap_def, List.sum_flatten]
  simp only [List.map_map, Function.comp_def, List.sum_map_mul_left, List.sum_map_mul_right]
  rw [Q, R, ← List.sum_toFinset _ (Finset.nodup_toList _),
    ← List.sum_toFinset _ (Finset.nodup_toList _), Finset.toList_toFinset, Finset.toList_toFinset]

theorem tendsto_mass (b : ℝ) (N : ℕ) (hb : 9 / 25 < b) (hb' : b ≤ 1 / 2) (hN : 0 < N) :
    Tendsto (fun n : ℕ => pairMass (stair b n N)) atTop (𝓝 (constant b N)) := by
  have hmass (n : ℕ) : pairMass (stair b n N) =
      ∑ i ∈ Finset.range (N - 1), pairMass (block b n N i) := by
    rw [pairMass, stair, List.map_flatMap, List.flatMap_def, List.sum_flatten,
      List.map_map, ← List.sum_toFinset _ List.nodup_range, List.toFinset_range]
    rfl
  simp only [hmass, constant]
  refine tendsto_finsetSum _ (fun i hi => ?_)
  obtain ⟨h₁, h₂, h₃⟩ := edge_bounds b N i hb hb' hN (Finset.mem_range.mp hi)
  simp only [block_mass]
  exact (tendsto_band_mass (by norm_num) h₁).mul (tendsto_band_mass h₂ h₃)

private theorem tendsto_block_length (b : ℝ) (N i : ℕ) (hb : 9 / 25 < b) (hb' : b ≤ 1 / 2)
    (hN : 0 < N) (hi : i < N - 1) :
    Tendsto (fun n : ℕ => ((block b n N i).length : ℝ) / n) atTop (𝓝 0) := by
  obtain ⟨h₁, h₂, h₃⟩ := edge_bounds b N i hb hb' hN hi
  simp only [block, cross_length, Nat.cast_mul]
  exact tendsto_band_length_product (P := fun n => Q b n N i) (Q := fun n => R b n N i)
    (fun _ => Finset.nodup_toList _) (fun _ _ => Finset.toList_toFinset _)
    (fun _ => Finset.nodup_toList _) (fun _ _ => Finset.toList_toFinset _)
    ((by norm_num : (0:ℝ) < 9 / 25).trans h₁) (h₂.trans h₃)
    (by linarith [min_le_right b (1 - edge b N (i + 1))])

theorem tendsto_length (b : ℝ) (N : ℕ) (hb : 9 / 25 < b) (hb' : b ≤ 1 / 2) (hN : 0 < N) :
    Tendsto (fun n : ℕ => ((stair b n N).length : ℝ) / n) atTop (𝓝 0) := by
  have he (n : ℕ) : ((stair b n N).length : ℝ) / n =
      ∑ i ∈ Finset.range (N - 1), ((block b n N i).length : ℝ) / n := by
    rw [stair, List.length_flatMap, ← List.sum_toFinset _ List.nodup_range,
      List.toFinset_range, Nat.cast_sum, Finset.sum_div]
  have h := tendsto_finsetSum (Finset.range (N - 1))
    (f := fun i n => ((block b n N i).length : ℝ) / n) (a := fun _ => 0)
    (fun i hi => tendsto_block_length b N i hb hb' hN (Finset.mem_range.mp hi))
  simpa only [he, Finset.sum_const_zero] using h

private theorem primePair_stair_aux (b : ℝ) (N : ℕ) (hb' : b ≤ 1 / 2) (hN : 0 < N) :
    ∀ᶠ n in atTop, ∀ t ∈ stair b n N, primePair t := by
  filter_upwards [eventually_gt_atTop (1:ℕ)] with n hn t ht
  obtain ⟨i, _, h⟩ := List.mem_flatMap.mp ht
  obtain ⟨p, hp, hmap⟩ := List.mem_flatMap.mp h
  obtain ⟨q, hq, rfl⟩ := List.mem_map.mp hmap
  rw [Q, Finset.mem_toList, mem_band] at hp
  rw [R, Finset.mem_toList, mem_band] at hq
  refine ⟨(prime_iff_isPrime p).mp hp.2, (prime_iff_isPrime q).mp hq.2, ?_⟩
  have hbi := (edge_strictMono b N hb' hN).monotone (Nat.zero_le i)
  rw [edge_zero] at hbi
  have hn' : 1 ≤ (n:ℝ) := by exact_mod_cast hn.le
  have hpq := hp.1.2.trans_lt ((Real.rpow_le_rpow_of_exponent_le hn'
    ((min_le_left _ _).trans hbi)).trans_lt hq.1.1)
  exact (Nat.cast_lt.mp hpq).ne

theorem tendsto_floor (b : ℝ) (N : ℕ) (hb : 9 / 25 < b) (hb' : b ≤ 1 / 2) (hN : 0 < N) :
    Tendsto (fun n : ℕ => (((stair b n N).map (fun t => n / (t.1 * t.2))).sum : ℝ) / n)
      atTop (𝓝 (constant b N)) := by
  have hp := primePair_stair_aux b N hb' hN
  refine tendsto_pair_round hp (tendsto_mass b N hb hb' hN) (tendsto_length b N hb hb' hN) ?_
  filter_upwards [hp] with n h
  have hh := joint_bounds n (fun _ => 0) _ h
  exact ⟨le_rfl, hh.1.trans hh.2⟩

theorem tendsto_joint (b : ℝ) (N : ℕ) (hb : 9 / 25 < b) (hb' : b ≤ 1 / 2) (hN : 0 < N)
    (a : ℕ → ℕ → ℕ) :
    Tendsto (fun n : ℕ => (jointCount n (a n) (stair b n N) : ℝ) / n)
      atTop (𝓝 (constant b N)) := by
  have hp := primePair_stair_aux b N hb' hN
  exact tendsto_pair_round hp (tendsto_mass b N hb hb' hN) (tendsto_length b N hb hb' hN)
    (hp.mono fun n h => joint_bounds n (a n) _ h)

theorem eventually_floor_lower (b : ℝ) (N : ℕ) (hb : 9 / 25 < b) (hb' : b ≤ 1 / 2)
    (hN : 0 < N) {A B : ℕ} (hB : 0 < B) (hc : (A:ℝ) / B < constant b N) :
    ∀ᶠ n : ℕ in atTop, A * n ≤ B * ((stair b n N).map (fun t => n / (t.1 * t.2))).sum := by
  filter_upwards [eventually_gt_atTop (0:ℕ),
    (tendsto_floor b N hb hb' hN).eventually_const_lt hc] with n hn h
  have hh := (div_lt_div_iff₀ (Nat.cast_pos.mpr hB) (Nat.cast_pos.mpr hn)).mp h
  rw [mul_comm _ (B:ℝ)] at hh
  exact_mod_cast hh.le

theorem eventually_length_upper (b : ℝ) (N : ℕ) (hb : 9 / 25 < b) (hb' : b ≤ 1 / 2)
    (hN : 0 < N) (C : ℕ) :
    ∀ᶠ n : ℕ in atTop, C * (stair b n N).length ≤ n := by
  have h := (tendsto_length b N hb hb' hN).const_mul (C:ℝ)
  rw [mul_zero] at h
  filter_upwards [eventually_gt_atTop (0:ℕ), h.eventually_lt_const zero_lt_one] with n hn hc
  rw [← mul_div_assoc, div_lt_one (Nat.cast_pos.mpr hn)] at hc
  exact_mod_cast hc.le

#print axioms tendsto_mass
#print axioms tendsto_length
#print axioms tendsto_floor
#print axioms tendsto_joint
#print axioms eventually_floor_lower
#print axioms eventually_length_upper

end Erdos688.Stair
