import DualStrict
import FractionalStep

/-!
# Certificado en el corte exacto y tamaño del salto

Se elige un mismo peso para los dos lados de la discontinuidad.
No es necesario que ese peso minimice el precio.
-/

namespace Erdos688.Fractional
open Finset Weighted Bands

theorem critical_certificate {n : ℕ} (hn : 1 < n) :
    ∃ w M : ℕ → ℝ,
      Certificate (band n (exponent n) 1) (Icc 1 n) 1 w M :=
  certificate_of_failure (modules_pos n _) (strict_endpoint hn)

theorem jump {P X : Finset ℕ} {p : ℕ} (hp : 0 < p) (hnot : p ∉ P)
    {w M : ℕ → ℝ} (h : Certificate P X 1 w M)
    (hc : Feasible (insert p P) X 1) :
    ∃ a ∈ range p, 0 < 1 - ∑ q ∈ P, M q ∧
        1 - ∑ q ∈ P, M q ≤ row X w p a := by
  obtain ⟨a,ha,hmax⟩ := exists_max_image (range p) (row X w p)
    ⟨0,mem_range.mpr hp⟩
  let M' := fun q => if q = p then row X w p a else M q
  have cap : ∀ q ∈ insert p P, ∀ b ∈ range q, row X w q b ≤ M' q := by
    intro q hq b hb
    by_cases hqp : q = p
    · subst q
      simpa only [M', ite_eq_left rfl] using hmax b hb
    · simp only [M', ite_eq_right hqp]
      exact h.cap q ((mem_insert.mp hq).resolve_left hqp) b hb
  have ht := upper_price hc h.nonneg h.mass cap
  have hs : ∑ q ∈ P, M' q = ∑ q ∈ P, M q :=
    sum_congr rfl fun q hq => ite_eq_right (show q ≠ p from fun hqp => hnot (hqp ▸ hq))
  rw [sum_insert hnot, hs, show M' p = row X w p a by simp [M']] at ht
  exact ⟨a,ha,sub_pos.mpr h.strict,sub_le_iff_le_add.mpr ht⟩

theorem exact_jump {n : ℕ} (hn : 1 < n) (hpos : 0 < exponent n) :
    ∃ (p : ℕ) (w M : ℕ → ℝ), p.Prime ∧ p ≤ n ∧ (n : ℝ)^exponent n = p ∧
      Certificate (band n (exponent n) 1) (Icc 1 n) 1 w M ∧
      Feasible (insert p (band n (exponent n) 1)) (Icc 1 n) 1 ∧
      ∃ a ∈ range p,
        0 < 1 - ∑ q ∈ band n (exponent n) 1, M q ∧
        1 - ∑ q ∈ band n (exponent n) 1, M q ≤ row (Icc 1 n) w p a := by
  obtain ⟨p,hp,hpn,he,hc⟩ := endpoint_prime hn hpos
  obtain ⟨w,M,hw⟩ := critical_certificate hn
  have hnot : p ∉ band n (exponent n) 1 := by
    intro h
    exact ((mem_primes n p _).mp h).1.1.ne he
  exact ⟨p,w,M,hp,hpn,he,hw,hc,jump hp.pos hnot hw hc⟩

#print axioms critical_certificate
#print axioms jump
#print axioms exact_jump

end Erdos688.Fractional
