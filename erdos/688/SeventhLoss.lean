import SeventhCubes
import SeventhTail
import OverlapLimit
import FirstRound

/-!
# Erdős 688 · Sumar los dos tramos de filas

Cada punto se cuenta una vez por cada una de sus clases que tengan
una compañera con primo mayor. El primer tramo aporta una fracción fija.
En el segundo aparece la suma telescópica de SeventhTail.
-/

namespace Erdos688.Seventh
open Finset Filter Bands Local PrimeBridge Redundancy

private theorem early {n p : ℕ} (hn : 1 < n) (hp : p ∈ band n (9/25) (2/5)) :
    ratio (Real.log n - Real.log p) p = 1 := by
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  obtain ⟨⟨_,hu⟩,hp'⟩ := (mem_band ..).mp hp
  have hh := Real.log_le_log (Nat.cast_pos.mpr hp'.pos) hu
  rw [Real.log_rpow (zero_lt_one.trans hn')] at hh
  have hpos := Real.log_pos hn'
  rw [ratio, max_eq_left]
  apply (div_le_iff₀ (by linarith only [hh,hpos] : 0 < 2*(Real.log n-Real.log p))).mpr
  linarith only [hh]

private theorem late {n p : ℕ} (hn : 1 < n) (hp : p ∈ band n (2/5) (7/16)) :
    (1-cap*ratio (Real.log n-Real.log p) p) * ((n:ℝ)/p) =
      (n:ℝ) * ((p:ℝ)⁻¹ - 3/2*cap*kernel (Real.log n) p) := by
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  have hn0 := zero_lt_one.trans hn'
  obtain ⟨⟨hl,hu⟩,hp'⟩ := (mem_band ..).mp hp
  have hp0 : 0 < (p:ℝ) := Nat.cast_pos.mpr hp'.pos
  have h₁ := Real.log_lt_log (Real.rpow_pos_of_pos hn0 _) hl
  have h₂ := Real.log_le_log hp0 hu
  rw [Real.log_rpow hn0] at h₁ h₂
  have hpos := Real.log_pos hn'
  have hd : 0 < Real.log n - Real.log p := by linarith only [hpos,h₂]
  have hr : 1 ≤ 3*Real.log p/(2*(Real.log n-Real.log p)) := by
    apply (le_div_iff₀ (by positivity : 0 < 2*(Real.log n-Real.log p))).mpr
    linarith only [h₁]
  rw [ratio,max_eq_right hr,kernel,wt]
  field_simp

noncomputable def gain (n : ℕ) : ℝ :=
  (1-cap) * (∑ p ∈ band n (9/25) (2/5), (p:ℝ)⁻¹) +
    ((∑ p ∈ band n (2/5) (7/16), (p:ℝ)⁻¹) -
      3/2*cap*(∑ p ∈ band n (2/5) (7/16), kernel (Real.log n) p))

theorem gain_le (h : Cubes) :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, (n:ℝ)*gain n ≤ (Rows.redundancy n a : ℝ) := by
  filter_upwards [row h, eventually_gt_atTop (1:ℕ)] with n hr hn a
  let A := band n (9/25) (2/5)
  let B := band n (2/5) (7/16)
  let X := (smallPrimes n).toFinset
  have ha : A ⊆ X := by
    unfold X
    rw [smallPrimes_eq_band n hn]
    exact Sync.band_inside hn.le le_rfl (by norm_num)
  have hb : B ⊆ X := by
    unfold X
    rw [smallPrimes_eq_band n hn]
    exact Sync.band_inside hn.le (by norm_num) (by norm_num)
  have hd : Disjoint A B := by
    refine disjoint_left.mpr fun p h₁ h₂ => ?_
    exact ((mem_band n p (2/5) (7/16)).mp h₂).1.1.not_ge
      ((mem_band n p (9/25) (2/5)).mp h₁).1.2
  have hl : (∑ p ∈ A, rowActive n a p) + ∑ p ∈ B, rowActive n a p ≤ Rows.redundancy n a := by
    rw [← sum_union hd]
    exact (sum_le_sum_of_subset (union_subset ha hb)).trans (sum_active n a)
  have hl' : (∑ p ∈ A, (rowActive n a p:ℝ)) + (∑ p ∈ B, (rowActive n a p:ℝ)) ≤
      (Rows.redundancy n a:ℝ) := by exact_mod_cast hl
  have h₁ : ∀ p ∈ A, (n:ℝ) * ((1-cap) * (p:ℝ)⁻¹) ≤ (rowActive n a p:ℝ) := by
    intro p hp
    have hh := hr p (ha hp) a
    rw [early hn hp, mul_one] at hh
    convert hh using 1
    ring
  have h₂ : ∀ p ∈ B, (n:ℝ) * ((p:ℝ)⁻¹ - 3/2*cap*kernel (Real.log n) p) ≤
      (rowActive n a p:ℝ) := by
    intro p hp
    rw [← late hn hp]
    exact hr p (hb hp) a
  refine le_trans ?_ hl'
  unfold gain
  rw [mul_add,mul_sum _ _ (1-cap),mul_sum _ _ (3/2*cap),← sum_sub_distrib,mul_sum,mul_sum]
  exact add_le_add (sum_le_sum h₁) (sum_le_sum h₂)

theorem loss_for_cut {c : ℝ} (hc : c ≤ 9/25) (h : Cubes) :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, (n:ℝ)*gain n ≤ (lost n (band n c 1) a:ℝ) := by
  filter_upwards [gain_le h, eventually_gt_atTop (1:ℕ)] with n hg hn a
  have he : Rows.redundancy n a = lost n (primes n).toFinset a := by
    unfold Rows.redundancy lost
    exact sum_congr rfl fun m _ => congrArg (fun t : ℕ => t-1)
      (Energy.degree_hits a m (primes_nodup n)).symm
  have hu := hg a
  rw [he,primes_eq_band n hn] at hu
  exact hu.trans (First.lost_le_partial n a (Sync.band_inside hn.le hc le_rfl))

#print axioms gain_le
#print axioms loss_for_cut
end Erdos688.Seventh
