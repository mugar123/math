import concentracion.Centers
import MassLower

/-!
# Erdős 688 · Energía de incidencias

En dos puntos distintos hay como máximo dos primos incidentes en ambos.
Una doble aplicación de Cauchy acota la suma de cuadrados de los grados
en cualquier conjunto de puntos del intervalo, sin condiciones de alineación.
-/

namespace Erdos688.Energy

open PrimeBridge Finset

def degree (S : Finset ℕ) (a : ℕ → ℕ) (m : ℕ) :=
  (S.filter fun p => a p % p = m % p).card

private theorem transpose (S H : Finset ℕ) (a : ℕ → ℕ) (f : ℕ → ℕ → ℕ) :
    (∑ p ∈ S, ∑ m ∈ H with a p % p = m % p, f p m) =
    ∑ m ∈ H, ∑ p ∈ S with a p % p = m % p, f p m := by
  simp only [sum_filter]
  exact sum_comm

/-- Suma de los tamaños de las clases que pasan por m. La diagonal se
    cuenta exactamente y cada punto distinto contribuye a lo sumo dos. -/
theorem row_bound {n : ℕ} {S H : Finset ℕ} (a : ℕ → ℕ)
    (hs : ∀ p ∈ S, Admissible n p) (hh : ∀ m ∈ H, m ≤ n) {m : ℕ} (hm : m ∈ H) :
    (∑ p ∈ S with a p % p = m % p, (H.filter (fun x => a p % p = x % p)).card)
      ≤ degree S a m + 2 * H.card := by
  let R := S.filter fun p => a p % p = m % p
  have he : (∑ p ∈ R, (H.filter (fun x => a p % p = x % p)).card) =
      ∑ x ∈ H, degree R a x := by
    simpa [degree] using transpose R H a (fun _ _ => 1)
  rw [he]
  refine le_trans (b := ∑ x ∈ H, ((if m = x then degree S a m else 0) + 2)) ?_ ?_
  · apply sum_le_sum
    intro x hx
    by_cases h : m = x
    · rw [ite_eq_left h]
      exact Nat.le_trans (card_filter_le R _) (Nat.le_add_right _ _)
    · rw [ite_eq_right h, Nat.zero_add]
      apply Centers.one_center (hh m hm) (hh x hx) (Ne.symm h)
      intro p hp
      obtain ⟨hp', hpx⟩ := mem_filter.mp hp
      obtain ⟨hp'', hpm⟩ := mem_filter.mp hp'
      exact ⟨hs p hp'', hpm.symm.trans hpx⟩
  · simp [sum_add_distrib, hm, Nat.mul_comm]

/-- Los pesos se pueden elegir libremente. -/
theorem weighted_bound {n : ℕ} {S H : Finset ℕ} (a w : ℕ → ℕ)
    (hs : ∀ p ∈ S, Admissible n p) (hh : ∀ m ∈ H, m ≤ n) :
    (∑ m ∈ H, w m * degree S a m)^2 ≤
      S.card * (∑ m ∈ H, (w m)^2 * (degree S a m + 2 * H.card)) := by
  let C := fun p => H.filter fun m => a p % p = m % p
  have he : (∑ p ∈ S, ∑ m ∈ C p, w m) = ∑ m ∈ H, w m * degree S a m := by
    simpa [degree, C, Nat.mul_comm] using transpose S H a (fun _ m => w m)
  rw [← he]
  refine Nat.le_trans (sq_sum_le_card_mul_sum_sq (s := S) (f := fun p => ∑ m ∈ C p, w m)) ?_
  rw [Nat.cast_id]
  refine Nat.mul_le_mul_left _ ?_
  have h := Finset.sum_le_sum (s := S) (fun p _ => sq_sum_le_card_mul_sum_sq (s := C p) (f := w))
  simp only [Nat.cast_id, mul_sum] at h
  refine Nat.le_trans h ?_
  rw [transpose S H a (fun p m => (C p).card * w m ^ 2)]
  apply sum_le_sum
  intro m hm
  rw [← sum_mul, Nat.mul_comm]
  exact Nat.mul_le_mul_left _ (row_bound a hs hh hm)

theorem degree_le (S : Finset ℕ) (a : ℕ → ℕ) (m : ℕ) :
    degree S a m ≤ S.card := card_filter_le _ _

/-- El término diagonal admite una cota que conserva el producto de grados.
    No hace falta suponer que S y T son disjuntos. -/
theorem cross_bound {n : ℕ} (S : Finset ℕ) {T H : Finset ℕ} (a : ℕ → ℕ)
    (ht : ∀ p ∈ T, Admissible n p) (hh : ∀ m ∈ H, m ≤ n) :
    (∑ m ∈ H, degree S a m * degree T a m)^2 ≤
      T.card * (S.card * (∑ m ∈ H, degree S a m * degree T a m) +
        2 * H.card * (∑ m ∈ H, (degree S a m)^2)) := by
  refine Nat.le_trans (weighted_bound a (degree S a) ht hh) (Nat.mul_le_mul_left _ ?_)
  rw [mul_sum, mul_sum, ← sum_add_distrib]
  apply sum_le_sum
  intro m _
  rw [Nat.mul_add, Nat.mul_comm _ (2 * H.card), pow_two, ← Nat.mul_assoc S.card]
  exact Nat.add_le_add_right (Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _
    (degree_le S a m))) _

/-- La energía de las incidencias queda acotada para todos los residuos. -/
theorem energy_bound {n : ℕ} {S H : Finset ℕ} (a : ℕ → ℕ)
    (hs : ∀ p ∈ S, Admissible n p) (hh : ∀ m ∈ H, m ≤ n) :
    ∑ m ∈ H, (degree S a m)^2 ≤ S.card * (S.card + 2 * H.card) := by
  have hc := cross_bound S a hs hh
  simp only [← pow_two] at hc
  by_cases hz : (∑ m ∈ H, (degree S a m)^2) = 0
  · rw [hz]
    exact Nat.zero_le _
  · rw [pow_two, ← Nat.add_mul, ← Nat.mul_assoc] at hc
    exact Nat.le_of_mul_le_mul_right hc (Nat.pos_of_ne_zero hz)

#print axioms row_bound
#print axioms weighted_bound
#print axioms cross_bound
#print axioms energy_bound
end Erdos688.Energy
