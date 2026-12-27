import JointLimit

/-!
# Ejemplos con dos franjas disjuntas y masa demostrada
-/
open Filter Topology
namespace Erdos688.Sync
open Finset Window Redundancy Energy Bands

theorem absorb_scale {γ ρ z : ℝ} (h : γ < ρ) (hz : 0 < z) :
    ∀ᶠ n : ℕ in atTop, 500*(n:ℝ)^γ < z*(n:ℝ)^ρ := by
  have hf := (tendsto_rpow_atTop (sub_pos.mpr h)).comp
    (tendsto_natCast_atTop_atTop (R:=ℝ))
  filter_upwards [hf.eventually (eventually_gt_atTop (500/z)),eventually_gt_atTop (0:ℕ)]
    with n hi hn
  have hn' := Nat.cast_pos (α:=ℝ) |>.mpr hn
  change 500/z < (n:ℝ)^(ρ-γ) at hi
  rw [Real.rpow_sub hn'] at hi
  rw [mul_comm z]
  exact (div_lt_div_iff₀ hz (Real.rpow_pos_of_pos hn' _)).mp hi

theorem shared_bands {ι : Type*} {l : Filter ι} {N : ι → ℕ} {c : ι → ℝ}
    {a : ι → ℕ → ℕ} {u x v b γ : ℝ} (K : ℕ)
    (hN : Tendsto N l atTop) (hc : Tendsto c l (𝓝 (Real.exp (-1))))
    (hu : Tendsto (fun i => ((missing (N i) (band (N i) (c i) 1) (a i)).card:ℝ) / N i)
      l (𝓝 0)) (hux : Real.exp (-1) < u) (hx : u < x) (hvb : Real.exp (-1) < v)
    (hv : v < b) (hb : 1 ≤ 2*b) (hxb : x+b < 1) (hγ : γ < 6*(1-x-b)) :
    ∀ᶠ i in l, (N i:ℝ)^γ <
      ((shared (N i) K (band (N i) u x) (band (N i) v b) (a i)).card:ℝ) := by
  have hu' := (Real.exp_pos _).trans hux
  have hv' := (Real.exp_pos _).trans hvb
  have hlo := Real.log_pos ((one_lt_div hu').mpr hx)
  have hlo' := Real.log_pos ((one_lt_div hv').mpr hv)
  obtain ⟨δ,hd,hd'⟩ := exists_between (lt_min hlo hlo')
  have h1 := (tendsto_band_mass hu' hx).eventually_const_lt (hd'.trans_le (min_le_left _ _))
  have h2 := (tendsto_band_mass hv' hv).eventually_const_lt (hd'.trans_le (min_le_right _ _))
  have hx' : 1 ≤ 3*x := by linarith [Moment.cut_lt_exp_neg_one]
  filter_upwards [eventual_shared K hN hc hu hd hx' hb hxb, hN.eventually h1, hN.eventually h2,
    hc.eventually_lt_const hux, hc.eventually_lt_const hvb, hN.eventually (eventually_ge_atTop (1:ℕ)),
    hN.eventually (absorb_scale hγ (show 0<(δ^2/2)^6 by positivity))]
    with i hi hS hT hs ht hn hz
  have hf := hi (band (N i) u x) (band (N i) v b) (band_inside hn hs.le le_rfl)
    (band_inside hn ht.le le_rfl) hS.le hT.le
  exact (mul_lt_mul_iff_right₀ (by norm_num : (0:ℝ)<500)).mp (hz.trans_le hf)

theorem exp_36788 : Real.exp (-1) < 0.36788 := by
  rw [Real.exp_neg, inv_lt_iff_one_lt_mul₀ (Real.exp_pos _)]
  linarith [Real.exp_one_gt_d9]

theorem shared_0702 {ι : Type*} {l : Filter ι} {N : ι → ℕ} {c : ι → ℝ}
    {a : ι → ℕ → ℕ} (K : ℕ)
    (hN : Tendsto N l atTop) (hc : Tendsto c l (𝓝 (Real.exp (-1))))
    (hu : Tendsto (fun i => ((missing (N i) (band (N i) (c i) 1) (a i)).card:ℝ) / N i)
      l (𝓝 0)) :
    ∀ᶠ i in l, (N i:ℝ)^(0.702:ℝ) <
      ((shared (N i) K (band (N i) 0.36788 0.36795) (band (N i) (1/2) 0.515) (a i)).card:ℝ) :=
  shared_bands K hN hc hu exp_36788 (by norm_num) (by linarith [exp_36788])
    (by norm_num) (by norm_num) (by norm_num) (by norm_num)

theorem shared_07927 {ι : Type*} {l : Filter ι} {N : ι → ℕ} {c : ι → ℝ}
    {a : ι → ℕ → ℕ} (K : ℕ)
    (hN : Tendsto N l atTop) (hc : Tendsto c l (𝓝 (Real.exp (-1))))
    (hu : Tendsto (fun i => ((missing (N i) (band (N i) (c i) 1) (a i)).card:ℝ) / N i)
      l (𝓝 0)) :
    ∀ᶠ i in l, (N i:ℝ)^(0.7927:ℝ) <
      ((shared (N i) K (band (N i) 0.36788 0.367881)
        (band (N i) (1/2) 0.500001) (a i)).card:ℝ) :=
  shared_bands K hN hc hu exp_36788 (by norm_num) (by linarith [exp_36788])
    (by norm_num) (by norm_num) (by norm_num) (by norm_num)

#print axioms shared_bands
#print axioms shared_0702
#print axioms shared_07927
end Erdos688.Sync
