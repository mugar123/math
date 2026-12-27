import FirstChoice

/-!
# Cotas uniformes y sus dos direcciones

La primera condición solo mira elecciones que minimizan separadamente los
costes de arriba. En la segunda se cuantifica sobre todas las elecciones.
Los dos umbrales de este archivo se expresan en sumas.
-/

namespace Erdos688.First
open Finset Window Sync Redundancy Recover
open Energy (degree)

def Barrier (n : ℕ) (A T : Finset ℕ) (d : ℝ) : Prop :=
  ∀ a : ℕ → ℕ, Cheapest n A T a → d ≤ fee n A T a

def Waste (n : ℕ) (P : Finset ℕ) (d : ℝ) : Prop :=
  ∀ a : ℕ → ℕ, d ≤ (lost n P a : ℝ)

theorem barrier_waste {n : ℕ} {A T : Finset ℕ} {d : ℝ} (hd : Disjoint A T)
    (ht : ∀ p ∈ T, 0 < p) (h : Barrier n A T d) :
    Waste n (A ∪ T) d := by
  intro a
  have he := (all_iff_cheapest (n := n) (d := d) ht hd).mpr h a
  have hn := Nat.cast_nonneg (α := ℝ) (lost n A a)
  linarith only [he, hn, fee_le n a hd]

theorem waste_mono {n : ℕ} {A T : Finset ℕ} {d : ℝ} (hs : A ⊆ T)
    (h : Waste n A d) : Waste n T d :=
  fun a => (h a).trans (lost_le_partial n a hs)

theorem waste_barrier {n : ℕ} {A T : Finset ℕ} {c r d : ℝ} (hd : Disjoint A T)
    (ha : ∀ p ∈ A, p.Prime) (ht : ∀ q ∈ T, q.Prime) (hr : 0 ≤ r)
    (hc : 0 ≤ c) (hc₁ : c ≤ 1) (hcr : c ≤ r^2) (h : Waste n (A ∪ T) d) :
    Barrier n A T ((c*d-toll n A T r)/(2*(r+1))) := by
  intro a _
  rw [div_le_iff₀ (by positivity : 0 < 2*(r+1))]
  linarith only [mul_le_mul_of_nonneg_left (h a) hc, weighted_loss n a hd ha ht hr hc₁ hcr]

theorem sharp_barrier {n : ℕ} {A T : Finset ℕ} {r d : ℝ} (hd : Disjoint A T)
    (ha : ∀ p ∈ A, p.Prime) (ht : ∀ q ∈ T, q.Prime) (hr : 2 ≤ r)
    (h : Waste n (A ∪ T) d) :
    Barrier n A T ((d-toll n A T r/2)/(r+1)) := by
  intro a _
  rw [div_le_iff₀ (by linarith only [hr] : 0 < r+1)]
  linarith only [h a, sharp_loss n a hd ha ht hr]

theorem choices_from_small {n : ℕ} {A T : Finset ℕ} {r d : ℝ} (hd : Disjoint A T)
    (ha : ∀ p ∈ A, p.Prime) (ht : ∀ q ∈ T, q.Prime) (hr : 2 ≤ r)
    {a : ℕ → ℕ} (h : fee n A T a ≤ d) :
    ∃ b : ℕ → ℕ, (∀ p ∈ A, b p = a p) ∧ Cheapest n A T b ∧
      (lost n (A ∪ T) b:ℝ) ≤ (r+1)*d + toll n A T r/2 := by
  obtain ⟨b,hb,hb',hle⟩ := choose_min n a (fun q hq => (ht q hq).pos) hd
  refine ⟨b,hb,hb',(sharp_loss n b hd ha ht hr).trans ?_⟩
  exact add_le_add (mul_le_mul_of_nonneg_left (hle.trans h) (by linarith only [hr])) le_rfl

#print axioms barrier_waste
#print axioms waste_mono
#print axioms waste_barrier
#print axioms sharp_barrier
#print axioms choices_from_small
end Erdos688.First
