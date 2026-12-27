import LossUniform

/-!
# Exponente cerrado en la franja diádica inicial

Mantenemos las constantes explícitas de la desigualdad de caminos.
Así se puede tomar el exponente límite sin desplazar el corte.
-/
open Filter Topology
namespace Erdos688.Pack
open Finset Energy Window PrimeBridge Bands Sync Redundancy

noncomputable def coefficientPower (c : ℝ) : ℝ := max 0 ((7-19*c)/5)

theorem endpoint_scale {c : ℝ} (hc : 9/25 ≤ c) :
    let τ := 1-lossPower c
    let η := coefficientPower c
    0 < τ ∧ 0 ≤ η ∧ η ≤ 0.032 ∧
      4*c ≤ 4*((1-2*c)+τ)+4*τ ∧
      4*c+2*(1-2*c) ≤ 4*((1-2*c)+τ)+8*τ+2*η ∧
      3*c+η+(1-2*c) ≤ 4*((1-2*c)+τ) := by
  dsimp only [lossPower,coefficientPower]
  by_cases h : c ≤ 7/19
  · rw [min_eq_left (by linarith : (14-13*c)/10 ≤ (7-9*c)/4),
      max_eq_right (by linarith : 0 ≤ (7-19*c)/5)]
    exact ⟨by linarith,by linarith,by linarith,by linarith,by linarith,by linarith⟩
  · rw [min_eq_right (by linarith : (7-9*c)/4 ≤ (14-13*c)/10),
      max_eq_left (by linarith : (7-19*c)/5 ≤ 0)]
    exact ⟨by linarith,by linarith,by linarith,by linarith,by linarith,by linarith⟩

theorem endpoint_budget {x c : ℝ} (hx : 1 ≤ x) (hc : 9/25 ≤ c) :
    let B := x^(1-2*c)
    let t := x^(1-lossPower c)
    let A := x^(coefficientPower c)
    let P := x^c
    let R := 32*B*t
    4096*P^4 ≤ R^4/3*(2*t)^4 ∧
    2359296*P^4*(2*B)^2 ≤ R^4/3*(2*t)^8*A^2 ∧
    576*P^3*(2*A)*(2*B) ≤ R^4/3 := by
  have hx' : 0 < x := by linarith
  obtain ⟨_,_,_,ha,hb,hd⟩ := endpoint_scale hc
  have h1 := Real.rpow_le_rpow_of_exponent_le hx ha
  have h2 := Real.rpow_le_rpow_of_exponent_le hx hb
  have h3 := Real.rpow_le_rpow_of_exponent_le hx hd
  have pow (r : ℝ) (k : ℕ) : (x^r)^k = x^((k:ℝ)*r) := by
    rw [mul_comm (k:ℝ),Real.rpow_mul_natCast hx'.le]
  rw [Real.rpow_add hx'] at h1
  dsimp only
  rw [mul_assoc (32:ℝ),← Real.rpow_add hx']
  simp only [mul_pow,pow,Nat.cast_ofNat]
  rw [Real.rpow_add hx',Real.rpow_add hx',Real.rpow_add hx'] at h2
  rw [Real.rpow_add hx',Real.rpow_add hx'] at h3
  have hp := Real.rpow_nonneg hx'.le (4*((1-2*c)+(1-lossPower c)))
  have ht := Real.rpow_nonneg hx'.le (4*(1-lossPower c))
  have hs := Real.rpow_nonneg hx'.le (8*(1-lossPower c))
  have he := Real.rpow_nonneg hx'.le (2*coefficientPower c)
  exact ⟨by linarith only [h1,mul_nonneg hp ht],
    by linarith only [h2,mul_nonneg (mul_nonneg hp hs) he], by linarith only [h3,hp]⟩

theorem tail_coefficient {L M s B t v : ℝ} (hs : 0 ≤ s)
    (ht : 1 ≤ t) (hb : 256 ≤ B) (hv : 16384*t ≤ v)
    (hm : L ≤ 2*M) (hw : v*M ≤ s^2*(v+4*(32*B*t))) :
    32*L ≤ s^2*B := by
  have hv' : 0 < v := by linarith
  have hh : 64*(v+4*(32*B*t)) ≤ B*v := by
    linarith only [hv',mul_le_mul_of_nonneg_right hb hv'.le,
      mul_le_mul_of_nonneg_left hv (show 0 ≤ B by linarith)]
  apply (mul_le_mul_iff_right₀ hv').mp
  linarith only [mul_le_mul_of_nonneg_left hm hv'.le,hw,
    mul_le_mul_of_nonneg_left hh (mul_nonneg hs hs)]

#print axioms endpoint_scale
#print axioms endpoint_budget
#print axioms tail_coefficient
end Erdos688.Pack
