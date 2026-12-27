import LossTail

/-!
# Pérdida explícita en la franja diádica inicial

Sobre el compacto [0,36, 0,4], el umbral en n es independiente del
corte y de las clases, incluso para el exponente límite.
-/
open Filter Topology
namespace Erdos688.Pack
open Finset Energy Window PrimeBridge Bands Sync Redundancy

theorem dyad_pairs {Y n s z : ℕ} (hy : 0 < Y) (hu : 100*Y^2 ≤ n) (hs : 2*n ≤ s*Y^2)
    (ht : s*(s-1)*(n / (4*Y^2)) ≤ z) : s^2*n ≤ 16*Y^2*z := by
  have hy' := pow_pos hy 2
  have hs' : 2 ≤ s := Nat.le_of_mul_le_mul_right (by omega : 2*Y^2 ≤ s*Y^2) hy'
  have hf : n ≤ 8*(Y^2*(n / (4*Y^2))) := by
    have := Nat.mod_lt n (show 0 < 4*Y^2 by omega)
    have he := Nat.mod_add_div n (4*Y^2)
    rw [Nat.mul_assoc 4] at he
    omega
  have hz : s^2 ≤ 2*(s*(s-1)) := by
    rw [sq,mul_left_comm]
    exact Nat.mul_le_mul_left _ (by omega)
  calc
    _ ≤ 2*(s*(s-1))*(8*(Y^2*(n/(4*Y^2)))) := Nat.mul_le_mul hz hf
    _ = 16*Y^2*(s*(s-1)*(n/(4*Y^2))) := by ring
    _ ≤ _ := Nat.mul_le_mul_left _ ht

theorem dyad_data :
    ∀ᶠ n : ℕ in atTop, ∀ c ∈ Set.Icc (9/25:ℝ) (2/5),
      let S := dyad ⌊(n:ℝ)^c⌋₊
      S ⊆ band n c 1 ∧ (S.card:ℝ) ≤ (n:ℝ)^c ∧ (n:ℝ)^c ≤ S.card*Real.log n ∧
        ∀ a : ℕ → ℕ, (S.card:ℝ)^2*(n:ℝ)^(1-2*c) ≤ 16*Redundancy.T n S a := by
  filter_upwards [eventually_gt_atTop (1:ℕ),dyad_uniform] with n hn hf c hc
  let Y := ⌊(n:ℝ)^c⌋₊
  let S := dyad Y
  have hn' : 1 ≤ (n:ℝ) := by exact_mod_cast hn.le
  have h0 := zero_lt_one.trans_le hn'
  have hY : (Y:ℝ) ≤ (n:ℝ)^c := Nat.floor_le (Real.rpow_nonneg h0.le _)
  have hlo : y n ≤ Y := Nat.floor_le_floor (Real.rpow_le_rpow_of_exponent_le hn' hc.1)
  have hhi := hY.trans (Real.rpow_le_rpow_of_exponent_le hn' hc.2)
  obtain ⟨hy,hu,hs,hcard⟩ := hf Y hlo hhi
  have hd : 2*Y ≤ n := by
    have := Nat.le_self_pow (by decide : (2:ℕ) ≠ 0) Y
    omega
  have hp : S ⊆ band n c 1 := by
    intro p h
    obtain ⟨h,hpr⟩ := mem_filter.mp h
    obtain ⟨hl,hh⟩ := mem_Ioc.mp h
    rw [mem_band,Real.rpow_one]
    exact ⟨⟨(Nat.floor_lt (Real.rpow_nonneg (Nat.cast_nonneg n) _)).mp hl,
      Nat.cast_le.mpr (hh.trans hd)⟩,hpr⟩
  have hcs : S.card ≤ Y := by
    refine (card_filter_le _ _).trans ?_
    rw [Nat.card_Ioc]
    omega
  have hy' : 1 ≤ (Y:ℝ) := by exact_mod_cast hy
  have hy2 : (n:ℝ)^c ≤ 2*Y := by
    have hw : (n:ℝ)^c < (Y:ℝ)+1 := Nat.lt_floor_add_one _
    linarith
  refine ⟨hp,(Nat.cast_le.mpr hcs).trans hY,hy2.trans hcard,?_⟩
  intro a
  have ha := band_admissible hn hc.1 le_rfl hp
  have ht := T_lower (y := Y) a ha (fun _ h => (mem_Ioc.mp (mem_filter.mp h).1).2)
  have hpair : (S.card:ℝ)^2*n ≤ 16*(Y:ℝ)^2*Redundancy.T n S a := by
    exact_mod_cast dyad_pairs hy hu hs ht
  have hi : ((n:ℝ)^c)^2*(n:ℝ)^(1-2*c) = n := by
    rw [pow_two,← Real.rpow_add h0,← Real.rpow_add h0,show c+c+(1-2*c)=1 by ring,
      Real.rpow_one]
  apply (mul_le_mul_iff_right₀ (sq_pos_of_pos (Real.rpow_pos_of_pos h0 c))).mp
  change ((n:ℝ)^c)^2*((S.card:ℝ)^2*(n:ℝ)^(1-2*c)) ≤
    ((n:ℝ)^c)^2*(16*Redundancy.T n S a)
  rw [mul_left_comm,hi]
  refine hpair.trans ?_
  rw [← mul_assoc, mul_comm _ (16:ℝ)]
  gcongr

theorem dyad_scales :
    ∀ᶠ n : ℕ in atTop, ∀ c ∈ Set.Icc (9/25:ℝ) (2/5),
      256 ≤ (n:ℝ)^(1-2*c) ∧ 2*(n:ℝ)^(coefficientPower c) ≤ (n:ℝ)^c := by
  have ht := (tendsto_rpow_atTop (by norm_num : (0:ℝ)<1/5)).comp
    (tendsto_natCast_atTop_atTop (R:=ℝ))
  filter_upwards [eventually_gt_atTop (1:ℕ),ht.eventually (eventually_ge_atTop (256:ℝ))]
    with n hn hz c hc
  change 256 ≤ (n:ℝ)^((1:ℝ)/5) at hz
  have h : 1 ≤ (n:ℝ) := by exact_mod_cast hn.le
  have ha := (endpoint_scale hc.1).2.2.1
  refine ⟨hz.trans (Real.rpow_le_rpow_of_exponent_le h (by linarith [hc.2])),?_⟩
  have hw : (2:ℝ) ≤ (n:ℝ)^((1:ℝ)/5) := by linarith
  refine (mul_le_mul_of_nonneg_right hw (by positivity)).trans ?_
  rw [← Real.rpow_add (zero_lt_one.trans_le h)]
  exact Real.rpow_le_rpow_of_exponent_le h (by linarith [hc.1])

#print axioms dyad_pairs
#print axioms dyad_data
#print axioms dyad_scales
end Erdos688.Pack
