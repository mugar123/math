import CoreBound

/-!
# Un presupuesto uniforme de errores

El tope para la familia de referencia será n^(3x−1), sin pérdida en el
exponente. El cociente entre el número de primos de la franja y n^x tiende
a cero. Eso permite descartar los grados superiores incluso en el extremo.
-/
open Filter Topology
namespace Erdos688.Sync
open Finset Window Energy Redundancy PrimeBridge Bands

noncomputable def budget (r w b j M τ : ℝ) : ℝ :=
  r + w + M*w + b^3 + w + j*(16*r+8*w)/τ^2

theorem cubic_scale {n x : ℝ} (hn : 1 ≤ n) (hx : 1 ≤ 3*x) :
    1 ≤ n^(3*x-1) ∧ n^(3*x-1)*n = (n^x)^3 := by
  have hn' := zero_lt_one.trans_le hn
  constructor
  · exact Real.one_le_rpow hn (sub_nonneg.mpr hx)
  rw [Real.rpow_sub hn', Real.rpow_one,div_mul_cancel₀ _ hn'.ne',mul_comm (3:ℝ) x,
    show (3:ℝ)=↑(3:ℕ) by norm_num,Real.rpow_mul_natCast hn'.le]

theorem budget_bound {n e w b d r j M τ s z D : ℝ}
    (hn : 0 < n) (hD : 1 ≤ D) (hz : D*n = z^3) (hw : 0 ≤ w)
    (h : n*(s^2-d)-r-w ≤ e+(M*w+(b^3+w)/D+j*(16*r+8*w)/τ^2)) :
    s^2 ≤ e/n+d+budget (r/n) (w/n) (b/z) j M τ := by
  have hD' := zero_lt_one.trans_le hD
  have hc : (b^3+w)/D/n ≤ (b/z)^3+w/n := by
    rw [add_div,add_div,div_div,div_pow,hz]
    exact add_le_add le_rfl (div_le_div_of_nonneg_right (div_le_self hw hD) hn.le)
  have he := div_le_div_of_nonneg_right h hn.le
  rw [sub_div,sub_div,mul_div_cancel_left₀ _ hn.ne',add_div,add_div,add_div] at he
  have hm : M*w/n=M*(w/n) := by ring
  have hj : j*(16*r+8*w)/τ^2/n=j*(16*(r/n)+8*(w/n))/τ^2 := by ring
  rw [hm,hj] at he
  unfold budget
  linarith only [hc,he]

theorem core_rate_zero {ι : Type*} {l : Filter ι} {N : ι → ℕ} {c : ι → ℝ}
    {a : ι → ℕ → ℕ} {x : ℝ} (J : ℕ) (M τ : ℝ)
    (hN : Tendsto N l atTop) (hc : Tendsto c l (𝓝 (Real.exp (-1))))
    (hu : Tendsto (fun i => ((missing (N i) (band (N i) (c i) 1) (a i)).card:ℝ) / N i)
      l (𝓝 0)) (hx : 0 < x) :
    Tendsto (fun i => budget (((band (N i) 0 (1/2)).card:ℝ)^2/N i)
      ((lost (N i) (band (N i) (c i) 1) (a i):ℝ)/N i)
      ((band (N i) 0 x).card/(N i:ℝ)^x) J M τ) l (𝓝 0) := by
  have hr := small_card_sq.comp hN
  have hw := loss_tends_zero hN hc hu
  have hb := (tendsto_band_length_pow (P:=fun n => (band n 0 x).toList)
    (u:=0) (v:=x) (fun _ => nodup_toList _) (fun _ _ => toList_toFinset _) hx).comp hN
  have he := (((((hr.add hw).add (hw.const_mul M)).add (hb.pow 3)).add hw).add
    ((((hr.const_mul 16).add (hw.const_mul 8)).const_mul (J:ℝ)).div_const (τ^2)))
  simpa only [budget,Function.comp_def, length_toList,mul_zero,zero_add,zero_pow (by decide : 3 ≠ 0),
    zero_div] using he

theorem count_from_core {n x e z N : ℝ} (hn : 0 < n) (hl : z ≤ e/n)
    (hu : e ≤ N*(n^(3*x-1))^2) :
    z*n^(3-6*x) ≤ N := by
  have h := (le_div_iff₀ hn).mp hl
  have hp := Real.rpow_pos_of_pos hn (3*x-1)
  apply (mul_le_mul_iff_left₀ (pow_pos hp 2)).mp
  calc
    _ = z*n := by
      rw [mul_assoc, ← Real.rpow_mul_natCast hn.le,← Real.rpow_add hn,
        show 3-6*x+(3*x-1)*(↑(2:ℕ):ℝ) = 1 by push_cast;ring,Real.rpow_one]
    _ ≤ _ := h.trans hu

#print axioms budget_bound
#print axioms core_rate_zero
#print axioms count_from_core
end Erdos688.Sync
