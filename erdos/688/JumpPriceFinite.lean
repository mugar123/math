import GapUniform

/-!
# Precio puntual y capacidad después de reponer un módulo

En P tenemos un certificado estricto. Al reponer r basta la factibilidad
fraccionaria. Los conjuntos T ⊆ Q ⊆ P seleccionan clases de longitud a lo
sumo dos y tres respectivamente. Se conserva el techo exacto para r.
-/

namespace Erdos688.JumpPrice
open Finset Fractional Weighted

/-- La clase media cuesta 1/p, independientemente de los pesos. -/
theorem mean_le_price {P X : Finset ℕ} {w M : ℕ → ℝ} {p : ℕ}
    (hc : Certificate P X 1 w M) (hp : p ∈ P) (hpos : 0 < p) :
    (1:ℝ) / p ≤ M p := by
  apply (div_le_iff₀ (Nat.cast_pos.mpr hpos)).mpr
  calc
    (1:ℝ) = ∑ a ∈ range p, row X w p a := by
      simpa only [one_mul, mul_one, hc.mass] using exchange X w (fun _ => 1) p hpos
    _ ≤ ∑ _a ∈ range p, M p := sum_le_sum (hc.cap p hp)
    _ = M p * p := by rw [sum_const, nsmul_eq_mul, card_range, mul_comm]

theorem length_le (n : ℕ) {p : ℕ} (hp : 0 < p) :
    (((n+p-1)/p:ℕ):ℝ) ≤ (n:ℝ)/p + 1 := by
  have hp' : (0:ℝ) < p := Nat.cast_pos.mpr hp
  have h : (↑(n+p-1):ℝ) ≤ (n:ℝ) + p := by exact_mod_cast Nat.sub_le (n+p) 1
  refine Nat.cast_div_le.trans ((div_le_div_of_nonneg_right h hp'.le).trans ?_)
  rw [add_div, div_self hp'.ne']

private theorem sum_lengths {n r : ℕ} {P : Finset ℕ} (hr : r ∉ P)
    (hf : Feasible (insert r P) (Icc 1 n) 1) :
    (n:ℝ) ≤ (((n+r-1)/r:ℕ):ℝ) + ∑ p ∈ P, (((n+p-1)/p:ℕ):ℝ) := by
  obtain ⟨μ, hm, hcov⟩ := hf
  have hcap : ∀ p ∈ insert r P, ∀ a ∈ range p,
      row (Icc 1 n) (fun _ => 1) p a ≤ (((n+p-1)/p:ℕ):ℝ) :=
    fun _ _ _ ha => Gap.constant_price ha
  have h := price_cover hm hcap (fun _ _ => zero_le_one) hcov
  rw [sum_const, nsmul_eq_mul, mul_one, Nat.card_Icc, Nat.add_sub_cancel, sum_insert hr] at h
  exact h

/-- Descuento total respecto de n M_p + 1. Para T = Q basta usar la mitad alta. -/
theorem finite_discount {n r : ℕ} {P Q T : Finset ℕ} {w M : ℕ → ℝ}
    (hr : r ∉ P) (hf : Feasible (insert r P) (Icc 1 n) 1)
    (hQ : Q ⊆ P) (hT : T ⊆ Q) (h3 : ∀ p ∈ Q, n/3 < p) (h2 : ∀ p ∈ T, n/2 < p)
    (hc : Certificate P (Icc 1 n) 1 w M) {i : ℕ} (hi : i ∈ Icc 1 n) :
    (Q.card:ℝ) * (n * w i - 2) + T.card < (P.card:ℝ) + (((n+r-1)/r:ℕ):ℝ) := by
  have hlen := sum_lengths hr hf
  obtain ⟨μ, hm, _⟩ := hf
  have hs : (∑ p ∈ P, ((((n+p-1)/p:ℕ):ℝ) +
      (if p ∈ Q then n * w i - 2 else 0) + (if p ∈ T then 1 else 0))) ≤
      ∑ p ∈ P, (n * M p + 1) := by
    refine sum_le_sum fun p hp => ?_
    have hpos := hm.pos p (mem_insert_of_mem hp)
    have hprice := (Gap.single_site hc.nonneg hi p).trans
      (hc.cap p hp _ (mem_range.mpr (Nat.mod_lt i hpos)))
    have hw := mul_le_mul_of_nonneg_left hprice (Nat.cast_nonneg n)
    by_cases ht : p ∈ T
    · rw [ite_eq_left (hT ht), ite_eq_left ht]
      have h := h2 p ht
      have ha : (n+p-1)/p ≤ 2 := Nat.le_of_lt_succ ((Nat.div_lt_iff_lt_mul hpos).mpr (by omega))
      have hb : (((n+p-1)/p:ℕ):ℝ) ≤ 2 := by exact_mod_cast ha
      linarith only [hb, hw]
    rw [ite_eq_right ht, add_zero]
    by_cases hq : p ∈ Q
    · rw [ite_eq_left hq]
      have h := h3 p hq
      have ha : (n+p-1)/p ≤ 3 := Nat.le_of_lt_succ ((Nat.div_lt_iff_lt_mul hpos).mpr (by omega))
      have hb : (((n+p-1)/p:ℕ):ℝ) ≤ 3 := by exact_mod_cast ha
      linarith only [hb, hw]
    rw [ite_eq_right hq, add_zero]
    have hmean := mul_le_mul_of_nonneg_left (mean_le_price hc hp hpos) (Nat.cast_nonneg n)
    rw [← mul_div_assoc, mul_one] at hmean
    exact (length_le n hpos).trans (add_le_add_left hmean _)
  rw [sum_add_distrib, sum_add_distrib, sum_ite_mem, inter_eq_right.mpr hQ,
    sum_ite_mem, inter_eq_right.mpr (hT.trans hQ), sum_add_distrib, ← mul_sum] at hs
  simp only [sum_const, nsmul_eq_mul, mul_one] at hs
  have hn : (0:ℝ) < n := Nat.cast_pos.mpr ((mem_Icc.mp hi).1.trans (mem_Icc.mp hi).2)
  linarith only [hlen, hs, mul_lt_mul_of_pos_left hc.strict hn]

#print axioms mean_le_price
#print axioms length_le
#print axioms finite_discount

end Erdos688.JumpPrice
