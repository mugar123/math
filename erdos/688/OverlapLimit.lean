import OverlapSync

/-!
# Pérdida sublineal en cualquier sucesión que se acerque a la capacidad

Permitimos que varíen el corte y las clases. Basta una cobertura con o(n)
huecos. También se permiten subsucesiones arbitrarias de longitudes.
-/

open Filter Topology
namespace Erdos688.Sync
open Finset Window Energy Redundancy Bands

theorem nominal_subset (n : ℕ) {S T : Finset ℕ} (h : S ⊆ T) :
    nominal n S ≤ nominal n T := by
  unfold nominal
  rw [← List.sum_toFinset _ S.nodup_toList,← List.sum_toFinset _ T.nodup_toList,
    toList_toFinset,toList_toFinset]
  exact sum_le_sum_of_subset h

theorem band_inside {n : ℕ} (hn : 1 ≤ n) {u v x y : ℝ} (hux : u ≤ x) (hyv : y ≤ v) :
    band n x y ⊆ band n u v := by
  intro p hp
  have hn' : 1 ≤ (n:ℝ) := by exact_mod_cast hn
  obtain ⟨⟨hl,hu⟩,hp⟩ := (mem_band ..).mp hp
  exact (mem_band ..).mpr ⟨⟨lt_of_le_of_lt (Real.rpow_le_rpow_of_exponent_le hn' hux) hl,
    hu.trans (Real.rpow_le_rpow_of_exponent_le hn' hyv)⟩,hp⟩

theorem near_capacity {ι : Type*} {l : Filter ι} {N : ι → ℕ} {c : ι → ℝ}
    (hN : Tendsto N l atTop) (hc : Tendsto c l (𝓝 (Real.exp (-1)))) {ε : ℝ} (he : 0 < ε) :
    ∀ᶠ i in l, (nominal (N i) (band (N i) (c i) 1):ℝ) / N i < 1+ε := by
  let u := Real.exp (-1-ε/2)
  have hu : 0 < u := Real.exp_pos _
  have hu' : u < Real.exp (-1) := Real.exp_lt_exp.mpr (by linarith)
  have hus : u < 1 := hu'.trans (Real.exp_lt_one_iff.mpr (by norm_num))
  have hl : Real.log (1/u) < 1+ε := by
    rw [Real.log_div one_ne_zero hu.ne',Real.log_one]
    unfold u
    rw [Real.log_exp]
    linarith
  have ht := (tendsto_band_ceil (P := fun n => (band n u 1).toList)
    (fun _ => nodup_toList _) (fun _ _ => toList_toFinset _) hu hus le_rfl).comp hN
  filter_upwards [hN.eventually (eventually_ge_atTop (1:ℕ)),hc.eventually_const_lt hu',
    ht.eventually_lt_const hl] with i hn hci hi
  exact lt_of_le_of_lt (div_le_div_of_nonneg_right
    (Nat.cast_le.mpr (nominal_subset _ (band_inside hn hci.le le_rfl))) (Nat.cast_nonneg _)) hi

theorem loss_tends_zero {ι : Type*} {l : Filter ι} {N : ι → ℕ} {c : ι → ℝ}
    {a : ι → ℕ → ℕ}
    (hN : Tendsto N l atTop) (hc : Tendsto c l (𝓝 (Real.exp (-1))))
    (hu : Tendsto (fun i => ((missing (N i) (band (N i) (c i) 1) (a i)).card:ℝ) / N i)
      l (𝓝 0)) :
    Tendsto (fun i => (lost (N i) (band (N i) (c i) 1) (a i):ℝ) / N i) l (𝓝 0) := by
  refine tendsto_order.mpr ⟨fun _ h => Eventually.of_forall fun _ => h.trans_le (by positivity), ?_⟩
  intro ε he
  filter_upwards [hN.eventually (eventually_gt_atTop (0:ℕ)),
    near_capacity hN hc (half_pos he),hu.eventually_lt_const (half_pos he)] with i hi hn hh
  have hp : (0:ℝ) < N i := Nat.cast_pos.mpr hi
  have h := lost_le (n:=N i) (P:=band (N i) (c i) 1) (a i)
    (fun _ hx => ((mem_band ..).mp hx).2.pos)
  have hr := Nat.cast_le (α:=ℝ) |>.mpr h
  push_cast at hr
  have hd := div_le_div_of_nonneg_right hr hp.le
  rw [add_div, add_div,div_self hp.ne'] at hd
  linarith

theorem small_card_sq :
    Tendsto (fun n : ℕ => ((band n 0 (1/2)).card:ℝ)^2 / n) atTop (𝓝 0) := by
  have h := (tendsto_band_length_pow (P := fun n => (band n 0 (1/2)).toList)
    (u:=0) (v:=1/2) (fun _ => nodup_toList _) (fun _ _ => toList_toFinset _) (by norm_num)).pow 2
  rw [show (0:ℝ)^2=0 by norm_num] at h
  refine h.congr (fun n => ?_)
  rw [length_toList,div_pow,← Real.rpow_mul_natCast (Nat.cast_nonneg n),
    show (1:ℝ)/2*(↑(2:ℕ):ℝ) = 1 by norm_num,Real.rpow_one]

#print axioms near_capacity
#print axioms loss_tends_zero
#print axioms small_card_sq
end Erdos688.Sync
