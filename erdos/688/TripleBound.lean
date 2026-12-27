import RowCost
import RowOrder
import FewColors
import Results

/-!
# Erdős 688 · Una condición de tercer orden con excepciones

La suma de ternas se corta por una función cuadrática de las incidencias.
Así se puede retirar cualquier conjunto de K√n puntos sin que las ternas
de una sola posición de multiplicidad extrema falseen la estimación.
-/

open Filter
namespace Erdos688.Rows

open Bands PrimeBridge Peak Finset Stair

noncomputable def pairWeight (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :=
  73 * pairs (smallHits n a m).length + 199 * atPoint (1/2) n 128 a m

noncomputable def clipped (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :=
  min (27 * pointWedges n a m) (pairWeight n a m)

/-- Suma truncada, multiplicada por 27, sobre el complemento de Z. -/
noncomputable def residual (n : ℕ) (a : ℕ → ℕ) (Z : Finset ℕ) :=
  ∑ m ∈ (List.range' 1 n).toFinset \ Z, clipped n a m

theorem weight_le_clipped {n : ℕ} (a : ℕ → ℕ) (m : ℕ) (hn : 1 < n) :
    pairWeight n a m ≤ clipped n a m + 448 * (total (primes n) a m - 1) := by
  let j := (smallHits n a m).length
  let t := total (primes n) a m
  have hj : j ≤ t := List.length_filter_le _ _
  have hx : atPoint (1/2) n 128 a m ≤ j * (t - j) :=
    (atPoint_half a m (by decide) hn).trans (Nat.mul_le_mul_left _
      (Nat.sub_le_sub_right (shortCount_le n a m) _))
  have h := row_cost j (t-j) _ _ hx (fun r => point_tangent a m r hn)
  rw [Nat.add_sub_of_le hj] at h
  change pairWeight n a m ≤ 27 * pointWedges n a m + 448 * (total (primes n) a m - 1) at h
  unfold clipped
  omega

theorem weight_sum (n : ℕ) (a : ℕ → ℕ) :
    (∑ m ∈ (List.range' 1 n).toFinset, pairWeight n a m) =
      73 * pairCount n a + 199 * jointCount n a (stair (1/2) n 128) := by
  rw [List.sum_toFinset _ (List.nodup_range' 1)]
  unfold pairWeight
  rw [List.sum_map_add, List.sum_map_mul_left, List.sum_map_mul_left]
  rfl

theorem clipped_bound {n : ℕ} (a : ℕ → ℕ) (hn : 1 < n) :
    73 * pairCount n a + 199 * jointCount n a (stair (1/2) n 128) ≤
      (∑ m ∈ (List.range' 1 n).toFinset, clipped n a m) + 448 * redundancy n a := by
  rw [← weight_sum, redundancy, mul_sum, ← sum_add_distrib]
  exact sum_le_sum fun m _ => weight_le_clipped a m hn

theorem split_clipped (n : ℕ) (a : ℕ → ℕ) (Z : Finset ℕ) :
    (∑ m ∈ (List.range' 1 n).toFinset, clipped n a m) =
      residual n a Z + ∑ m ∈ Z ∩ (List.range' 1 n).toFinset, clipped n a m := by
  rw [residual, inter_comm, Nat.add_comm]
  exact (sum_inter_add_sum_sdiff _ _ _).symm

theorem residual_le (n : ℕ) (a : ℕ → ℕ) (Z : Finset ℕ) :
    residual n a Z ≤ 27 * (eligibleTriples n a).card := by
  rw [eligibleTriples_card, ← pointWedges_sum, mul_sum]
  exact (sum_le_sum (s := (List.range' 1 n).toFinset \ Z)
    (fun m _ => min_le_left (27 * pointWedges n a m) (pairWeight n a m))).trans
      (sum_le_sum_of_subset_of_nonneg sdiff_subset (fun _ _ _ => Nat.zero_le _))

theorem eventual_residual (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (Z : Finset ℕ), Z.card*Z.card ≤ K*K*n →
      6943976*n ≤ 1000000 * (residual n a Z + 448 * (holes n a).length) := by
  filter_upwards [eventually_gt_atTop (1:ℕ), FewColors.eventually_pairCount_precise,
    half_joint, Color.eventually_capacity_precise, eventual_weighted_error K 100000000 73 199]
    with n hn hp hr hc he a Z hsize
  let I := (List.range' 1 n).toFinset
  have hcard : (Z ∩ I).card ≤ Z.card := card_le_card inter_subset_left
  have hz : ∀ m ∈ Z ∩ I, m ≤ n := by
    intro m hm
    have := List.mem_range'_1.mp (List.mem_toFinset.mp (mem_inter.mp hm).2)
    omega
  have hu := he a (Z ∩ I) (clipped n a) hz ((Nat.mul_le_mul hcard hcard).trans hsize)
    (fun m => min_le_right _ _)
  have hw := clipped_bound a hn
  rw [split_clipped n a Z] at hw
  have h₁ := hp a
  have h₂ := hr a
  have h₃ := redundancy_le n a
  unfold I at hu
  omega

theorem eventual_cover_residual (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (Z : Finset ℕ), Z.card*Z.card ≤ K*K*n →
      Covers n a → 6943976*n ≤ 1000000 * residual n a Z := by
  filter_upwards [eventual_residual K] with n he a Z hz h
  simpa only [zero_holes h, List.length_nil, Nat.mul_zero, Nat.add_zero] using he a Z hz

theorem eventual_many_triples :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, Covers n a →
      257184*n ≤ 1000000 * (eligibleTriples n a).card := by
  filter_upwards [eventual_cover_residual 0] with n he a h
  have := (he a ∅ (by simp) h).trans (Nat.mul_le_mul_left _ (residual_le n a ∅))
  omega

/-- Bajar la cota superior a 9/25 se reduce a acotar el recuento truncado.
    La hipótesis de anticoncentración sigue abierta. -/
theorem limsup_le_of_triple_bound (K : ℕ)
    (h : ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, Covers n a →
      ∃ Z : Finset ℕ, Z.card*Z.card ≤ K*K*n ∧ 100 * residual n a Z ≤ 694*n) :
    limsup epsilonFunction atTop ≤ (9 : ℝ) / 25 := by
  apply limsup_le_of_excess
  filter_upwards [h, eventual_cover_residual K, eventually_gt_atTop (0:ℕ)] with n he hr hn a ha
  obtain ⟨Z,hz,hh⟩ := he a ha
  have := hr a Z hz ha
  omega

#print axioms weight_le_clipped
#print axioms eventual_residual
#print axioms eventual_cover_residual
#print axioms eventual_many_triples
#print axioms limsup_le_of_triple_bound
end Erdos688.Rows
