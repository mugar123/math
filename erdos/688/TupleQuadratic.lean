import TupleSieve

/-!
# Erdős 688 · Una minoración cuadrática estable al retirar un primo

Si se divide el cofactor por p repetidamente, los incrementos de logaritmo
siguen una ley geométrica. Solo necesitaremos la identidad de un paso.
El parámetro V contabiliza la varianza ya incluida en el polinomio.
-/

namespace Erdos688.Tuple
open Finset

noncomputable def mean (S : Finset ℕ) : ℝ :=
  ∑ p ∈ S, Real.log p / ((p:ℝ)-1)

noncomputable def variance (S : Finset ℕ) : ℝ :=
  ∑ p ∈ S, p * (Real.log p / ((p:ℝ)-1))^2

noncomputable def score (L X V : ℝ) : ℝ :=
  L^2 + L*X - 11*((X-L/25)^2+V)

noncomputable def barrier (M t : ℕ) (S : Finset ℕ) : ℝ :=
  score (Real.log M) (Real.log t + mean S) (variance S)

theorem score_identity (L X V y p : ℝ) (hp : 1 < p) :
    p * score L (X + y/(p-1)) (V + p*(y/(p-1))^2) =
      (p-1) * score L X V + score L (X+y+y/(p-1)) (V + p*(y/(p-1))^2) := by
  have hn := (sub_pos.mpr hp).ne'
  unfold score
  field_simp
  ring

theorem barrier_identity (M : ℕ) {t p : ℕ} {S : Finset ℕ}
    (ht : 0 < t) (hp : p.Prime) (h : p ∉ S) :
    (p:ℝ) * barrier M t (insert p S) =
      ((p:ℝ)-1) * barrier M t S + barrier M (t*p) (insert p S) := by
  have ht' : (t:ℝ) ≠ 0 := Nat.cast_ne_zero.mpr ht.ne'
  have hp' : (p:ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hp.ne_zero
  have hr : 1 < (p:ℝ) := by exact_mod_cast hp.one_lt
  unfold barrier mean variance
  rw [Nat.cast_mul, Real.log_mul ht' hp', sum_insert h, sum_insert h]
  convert score_identity (Real.log M) (Real.log t + mean S) (variance S)
    (Real.log p) p hr using 1 <;> unfold mean variance <;> ring_nf

theorem barrier_empty (M t : ℕ) :
    barrier M t ∅ ≤ (Real.log M)^2 + Real.log M * Real.log t := by
  simp only [barrier, mean, variance, sum_empty, add_zero, score]
  exact sub_le_self _ (by positivity)

theorem score_nonpos {L X V : ℝ} (hl : 0 ≤ L) (hx : (2/5:ℝ)*L ≤ X)
    (hv : 0 ≤ V) : score L X V ≤ 0 := by
  have ht := mul_nonneg (sub_nonneg.mpr hx) hl
  unfold score
  nlinarith only [ht, hv, sq_nonneg (X-2/5*L), sq_nonneg L]

theorem barrier_nonpos (M : ℕ) {S : Finset ℕ} {t : ℕ}
    (hs : ∀ p ∈ S, p.Prime)
    (ht : (2/5:ℝ) * Real.log M ≤ Real.log t) :
    barrier M t S ≤ 0 := by
  have ha : 0 ≤ mean S := by
    refine sum_nonneg fun p hp => div_nonneg (Real.log_natCast_nonneg _) (sub_nonneg.mpr ?_)
    exact_mod_cast (hs p hp).one_lt.le
  have hv : 0 ≤ variance S := sum_nonneg fun p _ =>
    mul_nonneg (Nat.cast_nonneg p) (sq_nonneg _)
  exact score_nonpos (Real.log_natCast_nonneg _) (ht.trans (le_add_of_nonneg_right ha)) hv

/-- Valores válidos con un umbral de logaritmo explícito. -/
theorem score_floor {L X V : ℝ} (hl : 100000 ≤ L)
    (hlo : L/25-3 ≤ X) (hhi : X ≤ L/25+5) (hv : V ≤ (L/25+1)*X) :
    1021/1000 * L^2 ≤ 999/1000 * score L X V := by
  have hp : 0 ≤ L := by linarith
  have h1 := mul_le_mul_of_nonneg_left hlo hp
  have h2 := hv.trans (mul_le_mul_of_nonneg_left hhi (by positivity))
  have hs : (X-L/25)^2 ≤ 5^2 := sq_le_sq' (by linarith) (by linarith)
  have he := mul_le_mul_of_nonneg_right hl hp
  unfold score
  nlinarith only [hl,h1,h2,hs,he]

#print axioms score_identity
#print axioms barrier_identity
#print axioms barrier_empty
#print axioms score_nonpos
#print axioms barrier_nonpos
#print axioms score_floor
end Erdos688.Tuple
