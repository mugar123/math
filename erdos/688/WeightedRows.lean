import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Cargas fraccionarias y suma de pesos por clase

Se permiten todos los módulos positivos y cualquier subconjunto finito de posiciones.
Las cotas de cada fila se reciben por separado para poder cambiar el perfil.
-/
namespace Erdos688.Weighted
open Finset
noncomputable section

def row (X : Finset ℕ) (w : ℕ → ℝ) (p a : ℕ) : ℝ :=
  ∑ x ∈ X, if x % p = a then w x else 0

def load (P : Finset ℕ) (μ : ℕ → ℕ → ℝ) (x : ℕ) : ℝ :=
  ∑ p ∈ P, μ p (x % p)

structure Mixture (P : Finset ℕ) (μ : ℕ → ℕ → ℝ) : Prop where
  pos : ∀ p ∈ P, 0 < p
  prob : ∀ p ∈ P, ∀ a ∈ range p, 0 ≤ μ p a
  total : ∀ p ∈ P, ∑ a ∈ range p, μ p a = 1

def single (c : ℕ → ℕ) (p a : ℕ) : ℝ :=
  if a = c p % p then 1 else 0

theorem single_valid {P : Finset ℕ} (c : ℕ → ℕ) (h : ∀ p ∈ P, 0 < p) :
    Mixture P (single c) := by
  refine ⟨h, ?_, ?_⟩
  · intro p _ a _
    unfold single
    split <;> simp
  · intro p hp
    simp [single, Nat.mod_lt (c p) (h p hp)]

theorem load_of_hit {P : Finset ℕ} {c : ℕ → ℕ} {x p : ℕ}
    (hp : p ∈ P) (hit : c p % p = x % p) :
    1 ≤ load P (single c) x := by
  calc
    (1:ℝ) = single c p (x % p) := by simp [single, hit]
    _ ≤ _ := single_le_sum (f := fun q => single c q (x % q))
      (fun q _ => by unfold single; split <;> simp) hp

theorem exchange (X : Finset ℕ) (w : ℕ → ℝ) (u : ℕ → ℝ) (p : ℕ) (hp : 0 < p) :
    ∑ x ∈ X, w x * u (x % p) = ∑ a ∈ range p, u a * row X w p a := by
  unfold row
  simp only [Finset.mul_sum]
  rw [Finset.sum_comm (s := range p)]
  refine sum_congr rfl fun x _ => ?_
  simp [mul_ite, Nat.mod_lt x hp, mul_comm]

theorem sum_price {P X : Finset ℕ} {μ : ℕ → ℕ → ℝ} {w M : ℕ → ℝ}
    (u : Mixture P μ) (cap : ∀ p ∈ P, ∀ a ∈ range p, row X w p a ≤ M p) :
    ∑ x ∈ X, w x * load P μ x ≤ ∑ p ∈ P, M p := by
  simp only [load, Finset.mul_sum]
  rw [sum_comm]
  refine sum_le_sum fun p hp => ?_
  rw [exchange X w (μ p) p (u.pos p hp)]
  calc
    _ ≤ ∑ a ∈ range p, μ p a * M p :=
      sum_le_sum fun a ha => mul_le_mul_of_nonneg_left (cap p hp a ha) (u.prob p hp a ha)
    _ = _ := by rw [← Finset.sum_mul, u.total p hp, one_mul]

end
end Erdos688.Weighted

