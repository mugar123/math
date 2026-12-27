import SampleMean

/-!
# Paso de una prueba sobre subfamilias pequeñas a una estimación ponderada

La hipótesis pide información solo para uniones de menos de k segmentos.
En las muestras mayores se usa la cota trivial de cardinal y el momento
exponencial exacto de la ley de muestreo.
-/
namespace Erdos688.Sample
open Finset

def LocalBound (J : Pool) (A : Profile) (W V : Pool) (k : ℕ) (s e : ℝ) : Prop :=
  ∀ Z ⊆ J, Z.card < k → count Z A V ≤ (1-s) * count Z A W + e

noncomputable def cost (J V : Pool) (k : ℕ) (b e : ℝ) :=
  (e + V.card * tail b J k) / b

variable {b c s e : ℝ} {J W V : Pool} {A : Profile} {k : ℕ}

theorem cost_nonneg (hb : 0 ≤ b) (he : 0 ≤ e) (J V : Pool) (k : ℕ) :
    0 ≤ cost J V k b e := by
  unfold cost tail
  positivity

theorem LocalBound.extend (h : LocalBound J A W V k s e) (hs : s ≤ 1) (he : 0 ≤ e)
    {Z : Pool} (hz : Z ⊆ J) :
    count Z A V ≤ (1-s)*count Z A W + e + V.card*(if k ≤ Z.card then 1 else 0) := by
  split_ifs with hsize
  · rw [mul_one]
    exact (count_bounds Z A V).2.trans (le_add_of_nonneg_left
      (add_nonneg (mul_nonneg (sub_nonneg.mpr hs) (count_bounds Z A W).1) he))
  · simpa using h Z hz (lt_of_not_ge hsize)

theorem LocalBound.transfer (h : LocalBound J A W V k s e) (hs : s ≤ 1) (he : 0 ≤ e)
    (hb : 0 < b) (hu : b ≤ 1) :
    potential b J A V ≤ (1-s)*potential b J A W + cost J V k b e := by
  have hw :
      b * potential b J A V ≤ (1-s) * (b * potential b J A W) + e +
      V.card * tail b J k := by
    calc
      _ = ∑ Z ∈ J.powerset, prob b J Z * count Z A V := (mean b J A V).symm
      _ ≤ ∑ Z ∈ J.powerset, ((1-s)*(prob b J Z * count Z A W) + e * prob b J Z +
          V.card * (prob b J Z * (if k ≤ Z.card then 1 else 0))) := by
        refine sum_le_sum fun Z hz => ?_
        apply (mul_le_mul_of_nonneg_left (h.extend hs he (mem_powerset.mp hz))
          (prob_nonneg hb.le hu J Z)).trans
        exact le_of_eq (by ring)
      _ ≤ _ := by
        rw [sum_add_distrib,sum_add_distrib,← mul_sum,← mul_sum,← mul_sum,mean,norm,mul_one]
        exact add_le_add (le_refl _) (mul_le_mul_of_nonneg_left
          (tail_bound hb.le hu J k) (Nat.cast_nonneg _))
  rw [cost,add_comm ((1-s)*potential b J A W),← sub_le_iff_le_add,le_div_iff₀ hb]
  linarith only [hw]

theorem LocalBound.next (h : LocalBound J A W V k s e) (hs : s ≤ 1) (he : 0 ≤ e)
    (hb : 0 < b) (hbc : b ≤ c) (hu : c ≤ 1) :
    potential c J A V ≤ (1-s)*potential b J A W + cost J V k b e :=
  (decreasing hbc hu J A V).trans (h.transfer hs he hb (hbc.trans hu))

#print axioms LocalBound.transfer
#print axioms LocalBound.next
end Erdos688.Sample
