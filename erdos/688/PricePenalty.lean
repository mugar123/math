import PriceCRT

/-!
# Variación del coste al cambiar una etiqueta

Para una elección fija se calcula el precio de pasar de sus clases a
las de un competidor cambiando una sola etiqueta cada vez sobre el
estado inicial. Promediar después da la variación de la ley producto.
-/

namespace Erdos688.Price
open Finset Window Sync Redundancy Recover
open Energy (degree)

noncomputable def fee (P : Finset ℕ) (b : ℕ → ℕ) (x p : ℕ) : ℝ :=
  rise (degree (P.erase p) b x + 1)

noncomputable def motion (P : Finset ℕ) (a b : ℕ → ℕ) (x : ℕ) : ℝ :=
  ∑ p ∈ P, (hit b x p - hit a x p) * fee P b x p

theorem fee_hit {P : Finset ℕ} (a b : ℕ → ℕ) (x p : ℕ) (hp : p ∈ P) :
    (hit b x p - hit a x p) * fee P b x p =
      (hit b x p - hit a x p * hit b x p) * rise (degree P b x) -
      (hit a x p - hit a x p * hit b x p) * rise (degree P b x + 1) := by
  let S := P.filter fun q => b q % q = x % q
  have he : degree (P.erase p) b x = (S.erase p).card := by
    unfold degree
    rw [filter_erase]
  change (hit b x p - hit a x p) * rise (degree (P.erase p) b x + 1) =
    (hit b x p - hit a x p * hit b x p) * rise S.card -
    (hit a x p - hit a x p * hit b x p) * rise (S.card+1)
  rw [he]
  by_cases h : b p % p = x % p
  · have hh : p ∈ S := mem_filter.mpr ⟨hp,h⟩
    rw [card_erase_add_one hh, show hit b x p = 1 by simp [hit,h]]
    ring
  · have hh : p ∉ S := fun k => h (mem_filter.mp k).2
    rw [erase_eq_of_notMem hh, show hit b x p = 0 by simp [hit,h]]
    ring

theorem motion_eq (P : Finset ℕ) (a b : ℕ → ℕ) (x : ℕ) :
    motion P a b x = change (degree P a x) (degree P b x) (shared P a b x) := by
  rw [motion, sum_congr rfl (fun p h => fee_hit a b x p h)]
  simp only [sum_sub_distrib, ← sum_mul, hit_sum, shared_hits, change]

noncomputable def base (d : ℕ) : ℝ :=
  (d : ℝ)*((d : ℝ)-1)*slope d*((d : ℝ)-2)

noncomputable def tariff (P : Finset ℕ) (a : ℕ → ℕ) (x p : ℕ) : ℝ :=
  ((degree P a x : ℝ)-hit a x p) * ((degree P a x : ℝ)-hit a x p-1) * slope (degree P a x)

theorem tariff_hit (P : Finset ℕ) (a b : ℕ → ℕ) (x p : ℕ) :
    hit b x p * tariff P a x p =
      hit b x p * ((degree P a x : ℝ)*((degree P a x : ℝ)-1)*slope (degree P a x)) -
      (hit a x p * hit b x p) * (2*((degree P a x : ℝ)-1)*slope (degree P a x)) := by
  unfold tariff
  by_cases h : a p % p = x % p
  · rw [show hit a x p = 1 by simp [hit,h]]; ring
  · rw [show hit a x p = 0 by simp [hit,h]]; ring

theorem lead_eq (P : Finset ℕ) (a b : ℕ → ℕ) (x : ℕ) :
    lead (degree P a x) (degree P b x) (shared P a b x) =
      base (degree P a x) - ∑ p ∈ P, hit b x p * tariff P a x p := by
  rw [sum_congr rfl (fun p _ => tariff_hit P a b x p)]
  simp only [sum_sub_distrib, ← sum_mul, hit_sum, shared_hits, base, lead]
  ring

#print axioms motion_eq
#print axioms lead_eq
end Erdos688.Price
