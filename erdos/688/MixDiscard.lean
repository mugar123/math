import MixLarge

/-!
# Cruce perdido por el recorte

El tope dual sirve también para acotar la media del grado de apoyo.
-/

namespace Erdos688.Mix
open Finset Energy Sync Fractional Gap

theorem support_square {n : ℕ} {T P : Finset ℕ}
    (a : ℕ → ℕ) (ht : ∀ p ∈ T, p.Prime) (sub : T ⊆ P)
    (pos : ∀ p ∈ P, 0 < p) {w M : ℕ → ℝ} {b : ℝ}
    (hc : Certificate P (Icc 1 n) 1 w M)
    (hu : ∀ i ∈ Icc 1 n, w i ≤ b) (hb : 0 ≤ b) :
    (∑ i ∈ Icc 1 n, w i * (degree T a i:ℝ)^2) ≤
      b * ((n:ℝ) * weight T ^ 2 + (T.card:ℝ)^2) + 1 := by
  calc
    _ ≤ (∑ i ∈ Icc 1 n, w i * (pairs (degree T a i):ℝ)) +
        ∑ i ∈ Icc 1 n, w i * (degree P a i:ℝ) := by
      rw [← sum_add_distrib]
      refine sum_le_sum fun i hi => ?_
      rw [← mul_add]
      apply mul_le_mul_of_nonneg_left _ (hc.nonneg i hi)
      have hd : (degree T a i:ℝ) ≤ degree P a i := Nat.cast_le.mpr (degree_mono sub a i)
      have he := kept_square 1 (degree T a i)
      simp [kept] at he
      exact he.trans (add_le_add le_rfl hd)
    _ ≤ _ := add_le_add (support_pairs a ht hu hb) (charge_bounded pos hc a).le

theorem removed_cross {n : ℕ} {S T P : Finset ℕ}
    (a : ℕ → ℕ) (hs : ∀ p ∈ S, PrimeBridge.Admissible n p)
    (ht : ∀ p ∈ T, p.Prime) (sub : T ⊆ P)
    (pos : ∀ p ∈ P, 0 < p) {w M : ℕ → ℝ} {b : ℝ}
    (hc : Certificate P (Icc 1 n) 1 w M)
    (hu : ∀ i ∈ Icc 1 n, w i ≤ b) (hb : 0 ≤ b) :
    (∑ i ∈ Icc 1 n, w i * ((high S a i:ℝ) * degree T a i))^2 ≤
      (b * (2*(S.card:ℝ)^2)) * (b * ((n:ℝ) * weight T^2 + (T.card:ℝ)^2) + 1) := by
  have hx : ∀ i ∈ Icc 1 n, 0 ≤ w i * (high S a i:ℝ)^2 :=
    fun i hi => mul_nonneg (hc.nonneg i hi) (sq_nonneg _)
  have hy : ∀ i ∈ Icc 1 n, 0 ≤ w i * (degree T a i:ℝ)^2 :=
    fun i hi => mul_nonneg (hc.nonneg i hi) (sq_nonneg _)
  refine le_trans ?_ (mul_le_mul (removed_mass a hs hu hb)
    (support_square a ht sub pos hc hu hb) (sum_nonneg hy) (by positivity))
  refine sum_sq_le_sum_mul_sum_of_sq_le_mul _ hx hy ?_
  intro i _
  exact le_of_eq (by ring)

theorem kept_cross {n : ℕ} {S T P : Finset ℕ}
    (a : ℕ → ℕ) (hs : ∀ p ∈ S, PrimeBridge.Admissible n p)
    (ht : ∀ p ∈ T, p.Prime) (sub : T ⊆ P) (pos : ∀ p ∈ P, 0 < p)
    {w M : ℕ → ℝ} {b κ δ : ℝ} (hc : Certificate P (Icc 1 n) 1 w M)
    (hu : ∀ i ∈ Icc 1 n, w i ≤ b) (hb : 0 ≤ b) (hd : 0 ≤ δ)
    (he : (b * (2*(S.card:ℝ)^2)) * (b * ((n:ℝ) * weight T^2 + (T.card:ℝ)^2) + 1) ≤ δ^2)
    (h : κ + δ ≤ ∑ i ∈ Icc 1 n, w i * ((degree S a i:ℝ) * degree T a i)) :
    κ ≤ ∑ i ∈ Icc 1 n, w i * ((cut S a i:ℝ) * degree T a i) := by
  have hhi : (∑ i ∈ Icc 1 n, w i * ((high S a i:ℝ) * degree T a i)) ≤ δ := by
    have hr := (removed_cross a hs ht sub pos hc hu hb).trans he
    exact le_of_sq_le_sq hr hd
  refine le_of_add_le_add_right ((h.trans ?_).trans (add_le_add le_rfl hhi))
  rw [← sum_add_distrib]
  refine sum_le_sum fun i _ => ?_
  rw [← mul_add, ← add_mul, ← Nat.cast_add, parts]

#print axioms support_square
#print axioms removed_cross
#print axioms kept_cross

end Erdos688.Mix
