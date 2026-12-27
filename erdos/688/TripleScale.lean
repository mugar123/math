import ProgressionBlocks

/-!
# Escala para la cota de unión mediante ternas

K cuenta el número de pasos garantizados a cada lado de un centro.
P cuenta los primos y N las posiciones distintas. El exponente 3/4
sale de equilibrar los dos términos del recuento de colisiones.
-/

open Filter
namespace Erdos688.Local
open Finset

noncomputable def tripleLength (L : ℕ) := L / (10*scale L)

noncomputable def dyadic (L : ℕ) := mods (2*scale L) (scale L)

private theorem analytic_triple {v w K P N : ℝ} (hv : 0 < v) (hw : 1 ≤ w)
    (hk : 0 ≤ K) (hn : 0 ≤ N)
    (hk' : v ≤ 8000*K^3) (hp' : v ≤ w^3*P) (h : K^3 * P^2 ≤ N^2 * (P+N)) :
    v ≤ 128*w^2*N := by
  have hw' := zero_lt_one.trans_le hw
  have hp0 : 0 < P := pos_of_mul_pos_right (hv.trans_le hp') (by positivity)
  rcases le_total N P with hnp|hnp
  · have hh : K^3*P ≤ 2*N^2 := by
      apply le_of_mul_le_mul_right _ hp0
      calc
        _ = K^3 * P^2 := by ring
        _ ≤ _ := h
        _ ≤ N^2*(P+P) := by gcongr
        _ = _ := by ring
    apply le_of_pow_le_pow_left₀ (by decide : 2 ≠ 0) (by positivity)
    calc
      v^2 = v*v := sq _
      _ ≤ (8000*K^3)*(w^3*P) := mul_le_mul hk' hp' hv.le (by positivity)
      _ = 8000*w^3*(K^3*P) := by ring
      _ ≤ 8000*w^3*(2*N^2) := by gcongr
      _ ≤ 8192*w^4*(2*N^2) := by gcongr <;> norm_num
      _ = _ := by ring
  · apply le_of_pow_le_pow_left₀ (by decide : 3 ≠ 0) (by positivity)
    calc
      v^3 = v*v^2 := by ring
      _ ≤ (8000*K^3)*(w^3*P)^2 := by gcongr
      _ = 8000*w^6*(K^3*P^2) := by ring
      _ ≤ 8000*w^6*(N^2*(P+N)) := by gcongr
      _ ≤ 1048576*w^6*(N^2*(N+N)) := by gcongr; norm_num
      _ = _ := by ring

theorem eventual_incidence_size :
    ∀ᶠ L : ℕ in atTop, ∀ N : ℕ,
      (tripleLength L)^3 * (dyadic L).card^2 ≤ N^2 * ((dyadic L).card+N) →
      (L:ℝ)^((3:ℝ)/4) / (128*(2*Real.log L)^((2:ℝ)/3)) ≤ (N:ℝ) := by
  have hnat : Tendsto (fun n : ℕ => (n : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have hlog := (Real.tendsto_log_atTop.comp hnat).eventually (eventually_ge_atTop 1)
  filter_upwards [eventually_gt_atTop (1:ℕ), eventually_slices (by decide : 0 < 5),
    eventually_scale_real, hlog] with L hL hk hp hl N h
  have hL' : 1 < (L:ℝ) := by exact_mod_cast hL
  have h0 := zero_lt_one.trans hL'
  change 1 ≤ Real.log L at hl
  have hw : 1 ≤ 2*Real.log L := by linarith
  let w := (2*Real.log L)^((1:ℝ)/3)
  have hw' : 1 ≤ w := Real.one_le_rpow hw (by norm_num)
  rw [div_le_iff₀ (by have := zero_lt_one.trans_le hw; positivity), mul_comm]
  have hw2 : (2*Real.log L)^((2:ℝ)/3) = w^2 := by
    unfold w
    rw [← Real.rpow_mul_natCast (zero_le_one.trans hw)]
    norm_num
  rw [hw2]
  apply analytic_triple (K:=(tripleLength L:ℝ)) (P:=((dyadic L).card:ℝ))
    (by positivity) hw' (by positivity) (by positivity)
  · have hkk : (L:ℝ)^((1:ℝ)/4) ≤ 20 * (tripleLength L:ℝ) := by
      change (L:ℝ)^((1:ℝ)/4) / (4*(5:ℝ)) ≤ (tripleLength L:ℝ) at hk
      linarith
    have := pow_le_pow_left₀ (by positivity) hkk 3
    rw [← Real.rpow_mul_natCast h0.le, show (1:ℝ)/4*(↑(3:ℕ):ℝ) = 3/4 by norm_num] at this
    exact this.trans (le_of_eq (by ring))
  · unfold w dyadic
    rw [← Real.rpow_mul_natCast (zero_le_one.trans hw),
      show (1:ℝ)/3*(↑(3:ℕ):ℝ) = 1 by norm_num,Real.rpow_one,mul_comm]
    exact (div_le_iff₀ (zero_lt_one.trans_le hw)).mp hp
  · exact_mod_cast h

theorem eventual_incidence_power {a : ℝ} (ha : a < 3/4) :
    ∀ᶠ L : ℕ in atTop,
      (L:ℝ)^a ≤ (L:ℝ)^((3:ℝ)/4) / (128*(2*Real.log L)^((2:ℝ)/3)) := by
  have hnat : Tendsto (fun n : ℕ => (n : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have hlog := (isLittleO_log_rpow_atTop (sub_pos.mpr ha)).bound (by norm_num : (0:ℝ) < 1/256)
  filter_upwards [eventually_gt_atTop (1:ℕ), hnat.eventually hlog,
    (Real.tendsto_log_atTop.comp hnat).eventually (eventually_ge_atTop 1)] with L hL hl hh
  have hL' : 1 < (L:ℝ) := by exact_mod_cast hL
  have hp := zero_lt_one.trans hL'
  have hl' := Real.log_pos hL'
  change 1 ≤ Real.log L at hh
  change ‖Real.log L‖ ≤ 1/256 * ‖(L:ℝ)^((3:ℝ)/4 - a)‖ at hl
  rw [Real.norm_eq_abs, Real.norm_eq_abs, abs_of_pos hl',
    abs_of_pos (Real.rpow_pos_of_pos hp _)] at hl
  rw [le_div_iff₀ (by positivity)]
  calc
    _ ≤ (L:ℝ)^a * (128*(2*Real.log L)^((1:ℝ))) :=
      mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left
        (Real.rpow_le_rpow_of_exponent_le (by linarith) (by norm_num)) (by norm_num)) (by positivity)
    _ ≤ (L:ℝ)^a * (L:ℝ)^((3:ℝ)/4-a) := by
      rw [Real.rpow_one]
      exact mul_le_mul_of_nonneg_left (by linarith) (by positivity)
    _ = _ := by rw [← Real.rpow_add hp,add_sub_cancel]

#print axioms eventual_incidence_size
#print axioms eventual_incidence_power
end Erdos688.Local
