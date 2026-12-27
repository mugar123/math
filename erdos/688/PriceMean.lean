import PriceQuery

/-!
# Promediar la comparación sobre el intervalo y los perfiles

En esta parte los perfiles de un vértice pueden ser arbitrarios. Primero
se aplica la comparación puntual, después se promedia con la misma mezcla
que se usará en el criterio de parada.
-/

namespace Erdos688.Price
open Finset Window Sync Redundancy Recover
open Energy (degree)

noncomputable def target (n : ℕ) (P : Finset ℕ) (a : ℕ → ℕ) : ℝ :=
  ∑ x ∈ interval n, base (degree P a x)

noncomputable def shiftCost (n : ℕ) (P : Finset ℕ) (a b : ℕ → ℕ) : ℝ :=
  ∑ x ∈ interval n, motion P a b x

noncomputable def correction (n : ℕ) (P : Finset ℕ) (a : ℕ → ℕ) (B : Blend) : ℝ :=
  mean B (fun i => shiftCost n P a (B.pick i))

theorem lost_sum (n : ℕ) (P : Finset ℕ) (a : ℕ → ℕ) :
    (∑ x ∈ interval n, (↑(degree P a x-1) : ℝ)) = (lost n P a : ℝ) :=
  charge_sum n P a

theorem vertex_bound {P : Finset ℕ} (n : ℕ) (a b : ℕ → ℕ) (hp : ∀ p ∈ P, p.Prime) :
    (lost n P b : ℝ) - 39/25*lost n P a ≤ target n P a - bill n P a b + shiftCost n P a b +
      (P.card : ℝ)*(P.card-1) := by
  have he := sum_le_sum (s := interval n) fun x _ =>
    point (degree P a x) (degree P b x) (shared P a b x)
      (shared_left P a b x) (shared_right P a b x)
  simp only [lead_eq, ← motion_eq, sum_add_distrib, sum_sub_distrib,
    ← mul_sum, ← sum_div, lost_sum] at he
  unfold target bill shiftCost
  linarith only [he, pair_diff_bound n a b hp]

theorem average_bound {P : Finset ℕ} (n : ℕ) (a : ℕ → ℕ) (B : Blend)
    (hp : ∀ p ∈ P, p.Prime) :
    cost n P B - 39/25*lost n P a ≤
      target n P a - mean B (fun i => bill n P a (B.pick i)) +
      correction n P a B + (P.card : ℝ)*(P.card-1) := by
  have h : mean B (fun i => (lost n P (B.pick i) : ℝ) - 39/25*lost n P a) ≤
      mean B (fun i => target n P a - bill n P a (B.pick i) +
        shiftCost n P a (B.pick i) + (P.card : ℝ)*(P.card-1)) :=
    mean_mono B fun _ _ => vertex_bound n a _ hp
  simpa only [mean_sub, mean_const, mean_add, correction, cost] using h

theorem query_mean {n : ℕ} {P : Finset ℕ} {a : ℕ → ℕ} {T : Batch} {e : ℝ}
    (hp : ∀ p ∈ P, p.Prime) (hs : weight P ≤ 1) (he : 0 ≤ e)
    (hq : Queries n P a T e) (B : Blend) :
    Recover.total n T (fun j x => slope (degree P a x)*mixed P T B j x) ≤
      mean B (fun i => bill n P a (B.pick i)) + 2*e := by
  rw [← probe_mean, ← mean_const B (2*e), ← mean_add]
  exact mean_mono B fun _ _ => probe_bound hp hs he hq _

#print axioms vertex_bound
#print axioms average_bound
#print axioms query_mean
end Erdos688.Price
