import BandSparse

/-!
# Pérdida uniforme en una franja fija

Una cota para la energía sobre posiciones muy cargadas se convierte en
una cota inferior para la pérdida en el recuento de clases. Se conserva
la uniformidad en todas las clases, sin imponer que cubran el intervalo.
-/
open Filter Topology
namespace Erdos688.Pack
open Finset Energy Window PrimeBridge Bands Sync Redundancy

theorem uniform_pairs_gt {u v z : ℝ} (hu : 0 < u) (huv : u < v) (hv : v ≤ 1/2)
    (hz : z < Real.log (v/u)^2) :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, z*n < (Redundancy.T n (band n u v) a:ℝ) := by
  classical
  let good := fun (n : ℕ) a => z*(n:ℝ) < (Redundancy.T n (band n u v) a:ℝ)
  have hx : ∀ n : ℕ, ∃ a, good n a → ∀ b, good n b := by
    intro n
    by_cases hw : ∀ b, good n b
    · exact ⟨fun _ => 0,fun _ => hw⟩
    obtain ⟨a,ha⟩ := not_forall.mp hw
    exact ⟨a,fun e => (ha e).elim⟩
  choose a ha using hx
  have hm := tendsto_band_pairs (P:=fun n => (band n u v).toList)
    (u:=u) (v:=v) (fun _ => nodup_toList _) (fun _ _ => toList_toFinset _) hu huv hv a
  filter_upwards [eventually_gt_atTop (0:ℕ),hm.eventually_const_lt hz] with n hn he
  apply ha n
  unfold good
  rw [Redundancy.T_eq_jointCount]
  exact (lt_div_iff₀ (Nat.cast_pos.mpr hn)).mp he

theorem slice_loss {S P : Finset ℕ} (n : ℕ) (a : ℕ → ℕ) (hsp : S ⊆ P)
    {Z : ℝ} (hz : 0 ≤ Z) :
    (Redundancy.T n S a:ℝ) ≤ Z * lost n P a +
      ∑ m ∈ (interval n).filter (fun m => Z ≤ degree S a m), (degree S a m:ℝ)^2 := by
  unfold Redundancy.T lost interval
  rw [sum_filter,Nat.cast_sum,Nat.cast_sum,mul_sum,← sum_add_distrib]
  refine sum_le_sum fun m _ => ?_
  unfold pairs
  rw [Nat.cast_mul]
  by_cases h : Z ≤ degree S a m
  · simp only [h,ite_true,pow_two]
    have hm : ((degree S a m - 1:ℕ):ℝ) ≤ degree S a m := Nat.cast_le.mpr (Nat.sub_le ..)
    exact (mul_le_mul_of_nonneg_left hm (Nat.cast_nonneg _)).trans
      (le_add_of_nonneg_left (by positivity))
  · simp only [h,ite_false,add_zero]
    exact mul_le_mul (not_le.mp h).le (Nat.cast_le.mpr (Nat.sub_le_sub_right
      (degree_mono hsp a m) 1)) (Nat.cast_nonneg _) hz

theorem loss_from_high {u v τ z : ℝ} (hu : 0 < u) (huv : u < v) (hv : v ≤ 1/2)
    (hz' : 2*z < Real.log (v/u)^2)
    (hh : ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ,
      ∑ m ∈ (interval n).filter (fun m => (n:ℝ)^τ ≤ degree (band n u v) a m),
        (degree (band n u v) a m:ℝ)^2 ≤ z*n) :
    ∀ᶠ n : ℕ in atTop, ∀ (P : Finset ℕ) (a : ℕ → ℕ), band n u v ⊆ P →
      z*(n:ℝ)^(1-τ) < lost n P a := by
  filter_upwards [eventually_gt_atTop (0:ℕ),uniform_pairs_gt hu huv hv hz',hh] with
    n hn ht hsum P a hp
  have h := (ht a).trans_le ((slice_loss n a hp (Z := (n:ℝ)^τ)
    (by positivity)).trans (add_le_add (le_refl _) (hsum a)))
  have hn' := Nat.cast_pos (α:=ℝ) |>.mpr hn
  apply (mul_lt_mul_iff_right₀ (Real.rpow_pos_of_pos hn' τ)).mp
  rw [mul_left_comm,← Real.rpow_add hn',show τ+(1-τ) = 1 by ring,Real.rpow_one]
  linarith only [h]

theorem fixed_loss {u v η τ : ℝ} (ho : RangeOK u v η τ) (huv : u < v) :
    ∃ z : ℝ, 0 < z ∧ ∀ᶠ n : ℕ in atTop, ∀ (P : Finset ℕ) (a : ℕ → ℕ), band n u v ⊆ P →
      z*(n:ℝ)^(1-τ) < lost n P a := by
  have hu : 0 < u := by linarith [ho.lower]
  have hl := Real.log_pos ((one_lt_div hu).mpr huv)
  obtain ⟨z,hz,hz'⟩ := exists_between (show 0 < Real.log (v/u)^2/2 by positivity)
  refine ⟨z,hz,loss_from_high hu huv ho.upper.le (by linarith) ?_⟩
  filter_upwards [eventual_high ho hz] with n he a
  exact he _ _ a (by rfl) (filter_subset _ _) (fun _ hm => (mem_filter.mp hm).2)

#print axioms uniform_pairs_gt
#print axioms slice_loss
#print axioms loss_from_high
#print axioms fixed_loss
end Erdos688.Pack
