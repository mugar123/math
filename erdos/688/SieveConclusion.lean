import SieveQuadratic

/-!
# Selección de una traslación sin suponer la criba

Solo se requiere la banda, los tamaños y densidades de las listas, una
cota de pérdida para el perfil libre y la desigualdad numérica estricta.
-/
namespace Erdos688.Sieve
open Finset Anchor PrimeBridge Redundancy Energy

/-- La cota cuadrática queda descargada con una constante absoluta
si el intervalo de traslaciones cubre todos los productos por parejas. -/
theorem menu_shift {n H : ℕ} {P : Finset ℕ} {a : ℕ → ℕ} {M : ℕ → Finset ℕ}
    {W c m K b₀ b₁ Z : ℝ} (hP : ∀ p ∈ P, Admissible n p)
    (hH : 0 < H) (hs : ∀ p ∈ P, ∀ q ∈ P, p*q ≤ H)
    (hm : ∀ p ∈ P, ∀ z ∈ M p, z < p)
    (hd : ∀ p ∈ P, b₀ ≤ density M p ∧ density M p ≤ b₁ ∧ ((M p).card : ℝ) ≤ Z)
    (hw : (lost n P a : ℝ) ≤ W) (hb : 0 ≤ b₀) (hb₁ : 0 ≤ b₁)
    (hc : 1 ≤ c) (hK : 0 ≤ K) (hL : Z^2 ≤ H * b₀^2)
    (hgap : c * (b₁ * Sync.weight P) ≤ (c-1)*m)
    (hmargin : Margin n H P W (constant H * b₁) c K b₀ b₁ Z) :
    ∃ h < H, ∃ A : Finset ℕ, A ⊆ P ∧ Sync.weight A ≤ m ∧
      (∀ p ∈ A, (a p + h) % p ∈ M p) ∧
      K < ∑ x ∈ Icc 1 n, (B (degree A (translate a h) x) : ℝ) := by
  have hp : ∀ p ∈ P, p.Prime := fun p h => (prime_iff_isPrime p).mpr (hP _ h).1
  have hn : 0 ≤ constant H * b₁ := by unfold constant; positivity
  exact finite_shift hP hm hd hw hb hn hc hK hL hgap
    (quadratic hH hp hs hm (fun p h => (hd p h).2.1) a) hmargin

/-- Si toda elección de las listas de masa acotada tiene pocas ternas,
se exige más pérdida que W para cada perfil libre. -/
theorem loss_forced {n H : ℕ} {P : Finset ℕ} {M : ℕ → Finset ℕ}
    {W c m K b₀ b₁ Z : ℝ} (hP : ∀ p ∈ P, Admissible n p)
    (hH : 0 < H) (hs : ∀ p ∈ P, ∀ q ∈ P, p*q ≤ H)
    (hm : ∀ p ∈ P, ∀ z ∈ M p, z < p)
    (hd : ∀ p ∈ P, b₀ ≤ density M p ∧ density M p ≤ b₁ ∧ ((M p).card : ℝ) ≤ Z)
    (hb : 0 ≤ b₀) (hb₁ : 0 ≤ b₁)
    (hc : 1 ≤ c) (hK : 0 ≤ K) (hL : Z^2 ≤ H * b₀^2)
    (hgap : c * (b₁ * Sync.weight P) ≤ (c-1)*m)
    (hmargin : Margin n H P W (constant H * b₁) c K b₀ b₁ Z)
    (hcap : ∀ A : Finset ℕ, A ⊆ P → Sync.weight A ≤ m →
      ∀ b : ℕ → ℕ, (∀ p ∈ A, b p ∈ M p) →
        (∑ x ∈ Icc 1 n, (B (degree A b x) : ℝ)) ≤ K) :
    ∀ a : ℕ → ℕ, W < (lost n P a : ℝ) := by
  intro a
  by_contra! h
  obtain ⟨t,_,A,ha,hs',hm',ht⟩ :=
    menu_shift hP hH hs hm hd h hb hb₁ hc hK hL hgap hmargin
  exact ht.not_ge (hcap A ha hs' (translate a t) hm')

#print axioms menu_shift
#print axioms loss_forced

end Erdos688.Sieve
