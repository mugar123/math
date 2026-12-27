import SmallWindow
import PairLimit

/-!
# Erdős 688 · Pares de la franja superior

La contribución de los pares con ambos primos en (n^0,435, √n] es
asintóticamente log²(100/87) n, uniformemente en todas las clases.
-/

open Filter Topology
namespace Erdos688.Window
open PrimeBridge Bands

theorem upper_pairs_eq (n : ℕ) (a : ℕ → ℕ) :
    (∑ m ∈ (List.range' 1 n).toFinset, pairs (k n a m)) =
      jointCount n a (offDiag (upper n)) := by
  rw [List.sum_toFinset _ (List.nodup_range' 1), jointCount]
  apply congrArg List.sum
  apply List.map_congr_left
  intro m _
  unfold offDiag
  rw [filter_offDiag_aux]
  exact (offDiag_length _ (List.Nodup.sublist List.filter_sublist (upper_nodup n))).symm

theorem tendsto_upper_pairs (a : ℕ → ℕ → ℕ) :
    Tendsto (fun n : ℕ => ((∑ m ∈ (List.range' 1 n).toFinset, pairs (k n (a n) m) : ℕ) : ℝ) / n)
      atTop (𝓝 (Real.log (100 / 87) ^ 2)) := by
  simpa only [upper_pairs_eq, show (1:ℝ) / 2 / (87 / 200) = 100 / 87 by norm_num] using
    tendsto_band_pairs upper_nodup upper_eq_band (by norm_num) (by norm_num) le_rfl a

/-- La elección de una familia de posibles contraejemplos hace el umbral
    independiente de los residuos. -/
theorem eventually_upper_pairs_rat {A B : ℕ} (hB : 0 < B)
    (hc : Real.log (100 / 87) ^ 2 < (A:ℝ) / B) :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ,
      B * (∑ m ∈ (List.range' 1 n).toFinset, pairs (k n a m)) ≤ A * n := by
  classical
  let good := fun n (a : ℕ → ℕ) =>
    B * (∑ m ∈ (List.range' 1 n).toFinset, pairs (k n a m)) ≤ A * n
  have hex : ∀ n : ℕ, ∃ a : ℕ → ℕ, good n a → ∀ b : ℕ → ℕ, good n b := by
    intro n
    by_cases h : ∀ b : ℕ → ℕ, good n b
    · exact ⟨fun _ => 0, fun _ => h⟩
    obtain ⟨a, ha⟩ := not_forall.mp h
    exact ⟨a, fun h => (ha h).elim⟩
  choose a ha using hex
  filter_upwards [eventually_gt_atTop (0:ℕ),
    (tendsto_upper_pairs a).eventually_lt_const hc] with n hn h
  apply ha n
  have hh := (div_lt_div_iff₀ (Nat.cast_pos.mpr hn) (Nat.cast_pos.mpr hB)).mp h
  rw [mul_comm _ (B:ℝ)] at hh
  unfold good
  exact_mod_cast hh.le

theorem log_upper_pairs : Real.log (100 / 87) ^ 2 < 19394 / 1000000 := by
  have hlog : Real.log (100 / 87) < 1392621 / 10000000 := by
    apply (Real.log_lt_iff_lt_exp (by norm_num : (0:ℝ) < 100 / 87)).mpr
    refine lt_of_lt_of_le ?_ (Real.sum_le_exp_of_nonneg (by norm_num) 7)
    norm_num [Finset.sum_range_succ, Nat.factorial]
  have hpos := Real.log_pos (by norm_num : (1:ℝ) < 100 / 87)
  exact lt_of_le_of_lt (pow_le_pow_left₀ hpos.le hlog.le 2) (by norm_num)

theorem eventually_upper_pairs_precise :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ,
      1000000 * (∑ m ∈ (List.range' 1 n).toFinset, pairs (k n a m)) ≤ 19394 * n :=
  eventually_upper_pairs_rat (by decide) (by exact_mod_cast log_upper_pairs)

theorem eventually_upper_pairs :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ,
      10000 * (∑ m ∈ (List.range' 1 n).toFinset, pairs (k n a m)) ≤ 194 * n := by
  filter_upwards [eventually_upper_pairs_precise] with n h a
  have := h a
  omega

#print axioms upper_pairs_eq
#print axioms tendsto_upper_pairs
#print axioms eventually_upper_pairs_rat
#print axioms eventually_upper_pairs_precise
#print axioms eventually_upper_pairs
end Erdos688.Window
