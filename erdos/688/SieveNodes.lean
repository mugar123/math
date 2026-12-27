import SievePerturb

/-!
# Inyección de las fracciones primas en la malla de longitud H

El índice es el cociente natural Hk/p. Toda la separación se prueba
con enteros antes de estimar el error de fase en los complejos.
-/
namespace Erdos688.Sieve
open Finset
open scoped Real

def node (H p k : ℕ) := H*k/p

theorem node_range {H p k : ℕ} (hH : 0 < H) (hk : k < p) :
    node H p k < H :=
  (Nat.div_lt_iff_lt_mul (lt_of_le_of_lt (Nat.zero_le k) hk)).mpr
    (Nat.mul_lt_mul_of_pos_left hk hH)

theorem node_order {H p q k l : ℕ} (hH : p*q ≤ H) (hp : 0 < p) (hq : 0 < q)
    (hlt : k*q < l*p) : node H p k < node H q l := by
  by_contra! h
  have hh : H*l < q * (node H p k + 1) :=
    lt_of_lt_of_le (Nat.lt_mul_div_succ (H*l) hq)
      (Nat.mul_le_mul_left q (Nat.succ_le_succ h))
  have hl : p * node H p k ≤ H*k := Nat.mul_div_le (H*k) p
  have h₁ := Nat.mul_lt_mul_of_pos_left hh hp
  have h₂ := Nat.mul_le_mul_right q hl
  have h₃ := Nat.mul_le_mul_left H (Nat.succ_le_of_lt hlt)
  rw [Nat.succ_eq_add_one] at h₃
  linarith only [hH, h₁, h₂, h₃]

theorem node_inj {H p q k l : ℕ} (hH : p*q ≤ H) (hp : p.Prime) (hq : q.Prime)
    (hk : 0 < k) (hkp : k < p) (he : node H p k = node H q l) :
    p = q ∧ k = l := by
  have hmul : k*q = l*p := by
    rcases lt_trichotomy (k*q) (l*p) with h|h|h
    · exact False.elim ((node_order hH hp.pos hq.pos h).ne he)
    · exact h
    · have h' : q*p ≤ H := by rw [Nat.mul_comm]; exact hH
      exact False.elim ((node_order h' hq.pos hp.pos h).ne he.symm)
  have hdiv : p ∣ k*q := by rw [hmul]; exact Nat.dvd_mul_left p l
  have hn : ¬ p ∣ k := fun hd => hkp.not_ge (Nat.le_of_dvd hk hd)
  have heq := ((Nat.dvd_prime hq).mp ((hp.dvd_mul.mp hdiv).resolve_left hn)).resolve_left hp.ne_one
  subst q
  exact ⟨rfl, Nat.eq_of_mul_eq_mul_right hp.pos hmul⟩

noncomputable def phase (x : ℝ) : ℂ :=
  Complex.exp (Complex.I * ((2 * π * x : ℝ):ℂ))

theorem phase_tone (k p : ℕ) : phase ((k:ℝ)/p) = tone p k := by
  rw [phase, tone, root, ← Complex.exp_nat_mul]
  congr 1
  push_cast
  ring

theorem phase_add (x y : ℝ) : phase (x+y) = phase x * phase y := by
  unfold phase
  rw [← Complex.exp_add]
  congr 1
  push_cast
  ring

noncomputable def shiftAngle (H p k : ℕ) : ℝ :=
  (k:ℝ)/p - (node H p k:ℝ)/H

theorem angle_bounds {H p : ℕ} (hH : 0 < H) (hp : 0 < p) (k : ℕ) :
    0 ≤ shiftAngle H p k ∧ shiftAngle H p k ≤ 1/(H:ℝ) := by
  have hn : (0:ℝ) < H := by exact_mod_cast hH
  have hq : (0:ℝ) < p := by exact_mod_cast hp
  have hl : (p:ℝ)*node H p k ≤ (H:ℝ)*k := by
    exact_mod_cast (show p*node H p k ≤ H*k from Nat.mul_div_le _ _)
  have hu : (H:ℝ) * k ≤ (p:ℝ)*((node H p k:ℝ)+1) := by
    exact_mod_cast (show H*k ≤ p*(node H p k+1) from (Nat.lt_mul_div_succ _ hp).le)
  unfold shiftAngle
  constructor
  · rw [sub_nonneg, div_le_div_iff₀ hn hq]
    linarith only [hl]
  · rw [sub_le_iff_le_add, ← add_div, div_le_div_iff₀ hq hn]
    linarith only [hu]

theorem phase_factor (H p k : ℕ) :
    tone p k = tone H (node H p k) * phase (shiftAngle H p k) := by
  rw [← phase_tone, ← phase_tone, ← phase_add, shiftAngle]
  congr 1
  ring

theorem phase_close {H p : ℕ} (hH : 0 < H) (hp : 0 < p) (k : ℕ) :
    ‖phase (shiftAngle H p k)‖ = 1 ∧
      ‖phase (shiftAngle H p k) - 1‖ ≤ (2*π)/(H:ℝ) := by
  obtain ⟨hl,hu⟩ := angle_bounds hH hp k
  refine ⟨Complex.norm_exp_I_mul_ofReal _, ?_⟩
  apply Real.norm_exp_I_mul_ofReal_sub_one_le.trans
  rw [Real.norm_eq_abs, abs_of_nonneg (mul_nonneg (by positivity) hl)]
  calc
    _ ≤ 2*π*(1/(H:ℝ)) := mul_le_mul_of_nonneg_left hu (by positivity)
    _ = _ := by ring

#print axioms node_range
#print axioms node_order
#print axioms node_inj
#print axioms phase_tone
#print axioms phase_add
#print axioms angle_bounds
#print axioms phase_factor
#print axioms phase_close

end Erdos688.Sieve
