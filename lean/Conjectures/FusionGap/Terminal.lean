import Conjectures.FusionGap.Split

/-! The sum of the geometric bands forces a positive relative deficit. -/

noncomputable section
open Finset
open scoped Classical
namespace FusionGap

/-- Squaring trades a factor four in the band threshold for a factor
one half in the mass bound. -/
private theorem band_le_geometric {D N δ x : ℝ} (hD : 1 ≤ D) (hN : 0 < N)
    (hδ : δ ≤ 1 / (32768 * D^3)) (k : ℕ)
    (hx : (4 : ℝ)^k / (12 * D) * x^2 ≤ 256 * N^2 * δ) :
    x ≤ N / (3 * D) * (1 / 2)^k := by
  have hpow : (4 : ℝ)^k * ((1 / 2 : ℝ)^k)^2 = 1 := by
    rw [← pow_mul, Nat.mul_comm k, pow_mul, ← mul_pow]
    norm_num
  apply le_of_sq_le_sq _ (by positivity)
  apply (mul_le_mul_iff_right₀ (show 0 < (4 : ℝ)^k / (12 * D) by positivity)).mp
  calc
    _ ≤ 256 * N^2 * δ := hx
    _ ≤ 256 * N^2 * (1 / (32768 * D^3)) :=
      mul_le_mul_of_nonneg_left hδ (by positivity)
    _ ≤ N^2 / (108 * D^3) := by field_simp; norm_num
    _ = N^2 / (108 * D^3) * ((4 : ℝ)^k * ((1 / 2 : ℝ)^k)^2) := by rw [hpow, mul_one]
    _ = _ := by ring

variable {ι κ : Type*} [Fintype ι] [Fintype κ]

/-- Sum the low and high contributions and the bands up to the first
cutoff at least one. Every band used has threshold strictly below one. -/
theorem terminal (s : κ → Slice ι) {D N δ : ℝ} (hD : 1 ≤ D) (hN : 0 < N)
    (hm : (∑ r, (s r).M) = N / D) (hh : (∑ r, (s r).H) = N)
    (hb : (∑ r, (s r).EB) = N * δ)
    (band : ∀ t : ℝ, 0 < t → t < 1 → t * (∑ r, (s r).mass t)^2 ≤ 256 * N^2 * δ) :
    1 / (32768 * D^3) < δ := by
  by_contra! hδ
  have hex : ∃ n : ℕ, 12 * D ≤ (4 : ℝ)^n := by
    obtain ⟨n, hn⟩ := pow_unbounded_of_one_lt (12 * D) (by norm_num : (1 : ℝ) < 4)
    exact ⟨n, hn.le⟩
  let n := Nat.find hex
  have hn : 12 * D ≤ (4 : ℝ)^n := Nat.find_spec hex
  have hgeom : (∑ k ∈ range n, ∑ r, (s r).mass ((4 : ℝ)^k / (12 * D))) ≤
      N / (3 * D) * 2 := by
    calc
      _ ≤ ∑ k ∈ range n, N / (3 * D) * (1 / 2 : ℝ)^k := by
        refine sum_le_sum fun k hk => ?_
        have hlt : (4 : ℝ)^k / (12 * D) < 1 :=
          (div_lt_one (by positivity)).mpr (lt_of_not_ge (Nat.find_min hex (mem_range.mp hk)))
        exact band_le_geometric hD hN hδ k (band _ (by positivity) hlt)
      _ ≤ N / (3 * D) * 2 := by
        rw [← mul_sum]
        exact mul_le_mul_of_nonneg_left (sum_geometric_two_le n) (by positivity)
  have hhalf : (∑ r, (s r).EB / 2) = N * δ / 2 := by
    simp only [div_eq_mul_inv, ← sum_mul, hb]
  have hsplit := sum_le_sum (s := univ) fun r _ => (s r).split_mass hD hn
  rw [hm, sum_add_distrib, sum_add_distrib, ← mul_sum, hh, hhalf, sum_comm] at hsplit
  have hsmall : δ < 1 / (6 * D) := by
    apply hδ.trans_lt
    apply one_div_lt_one_div_of_lt (by positivity)
    linarith [show D ≤ D^3 from le_self_pow₀ hD (by norm_num)]
  have hhigh := div_lt_div_of_pos_right (mul_lt_mul_of_pos_left hsmall hN)
    (by norm_num : (0 : ℝ) < 2)
  have heq : N / D = 3 * (1 / (12 * D)) * N + N * (1 / (6 * D)) / 2 +
      N / (3 * D) * 2 := by ring
  linarith

end FusionGap
