import Mathlib.RingTheory.RootsOfUnity.Complex
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-!
# Ortogonalidad y energía en una malla uniforme

Para la criba solo se necesita Parseval en un conjunto finito de índices
que ocupan nodos distintos de una malla. La misma identidad cuenta una
clase en un periodo, incluso si su origen no es un representante reducido.
-/
namespace Erdos688.Sieve
open Finset
open scoped ComplexConjugate Real

noncomputable def root (N : ℕ) : ℂ := Complex.exp (2 * π * Complex.I / N)
noncomputable def tone (N j : ℕ) : ℂ := root N ^ j

variable {ι : Type*}

theorem tone_primitive {N : ℕ} (hN : 0 < N) : IsPrimitiveRoot (root N) N :=
  Complex.isPrimitiveRoot_exp N hN.ne'

theorem tone_period {N : ℕ} (hN : 0 < N) (j : ℕ) : tone N j ^ N = 1 := by
  rw [tone, ← pow_mul, Nat.mul_comm, pow_mul, (tone_primitive hN).pow_eq_one, one_pow]

theorem tone_symm (N j t : ℕ) : tone N j ^ t = tone N t ^ j := by
  rw [tone, tone, ← pow_mul, ← pow_mul, Nat.mul_comm]

theorem tone_norm {N : ℕ} (hN : 0 < N) (j : ℕ) : ‖tone N j‖ = 1 :=
  Complex.norm_eq_one_of_pow_eq_one (tone_period hN j) hN.ne'

theorem tone_eq_iff {N : ℕ} (hN : 0 < N) (j k : ℕ) :
    tone N j = tone N k ↔ j % N = k % N := by
  have hp := tone_primitive hN
  rw [tone, tone, pow_eq_pow_mod j hp.pow_eq_one, pow_eq_pow_mod k hp.pow_eq_one]
  exact ⟨hp.pow_inj (Nat.mod_lt j hN) (Nat.mod_lt k hN), fun e => by rw [e]⟩

theorem tone_conj {N : ℕ} (hN : 0 < N) (j : ℕ) :
    tone N j * conj (tone N j) = 1 := by
  rw [Complex.mul_conj, Complex.normSq_eq_norm_sq, tone_norm hN]
  norm_num

theorem orthogonal {N : ℕ} (hN : 0 < N) (j k : ℕ) :
    (∑ h ∈ range N, tone N j ^ h * conj (tone N k ^ h)) =
      if j % N = k % N then (N:ℂ) else 0 := by
  simp only [map_pow, ← mul_pow]
  by_cases e : j % N = k % N
  · rw [ite_eq_left e, (tone_eq_iff hN j k).mpr e, tone_conj hN]
    simp
  rw [ite_eq_right e]
  have hn : tone N j * conj (tone N k) ≠ 1 := by
    intro he
    apply e
    apply (tone_eq_iff hN j k).mp
    calc
      _ = tone N j * (tone N k * conj (tone N k)) := by rw [tone_conj hN, mul_one]
      _ = tone N k * (tone N j * conj (tone N k)) := by ring
      _ = _ := by rw [he, mul_one]
  have hsum := geom_sum_mul (tone N j * conj (tone N k)) N
  rw [mul_pow, tone_period hN, ← map_pow, tone_period hN, map_one, mul_one, sub_self] at hsum
  exact (mul_eq_zero.mp hsum).resolve_right (sub_ne_zero.mpr hn)

noncomputable def wave (S : Finset ι) (a w : ι → ℂ) (h : ℕ) : ℂ :=
  ∑ i ∈ S, a i * w i ^ h

/-- Parseval para una familia inyectivamente indexada de nodos. -/
theorem grid_energy {N : ℕ} {S : Finset ι} {j : ι → ℕ} (hN : 0 < N)
    (hj : ∀ i ∈ S, j i < N) (hinj : Set.InjOn j ↑S) (a : ι → ℂ) :
    (∑ h ∈ range N, ‖wave S a (fun i => tone N (j i)) h‖^2) =
      (N:ℝ) * ∑ i ∈ S, ‖a i‖^2 := by
  classical
  have ort (i : ι) (hi : i ∈ S) (k : ι) (hk : k ∈ S) :
      (∑ h ∈ range N, tone N (j i) ^ h * conj (tone N (j k) ^ h)) =
      if k = i then (N:ℂ) else 0 := by
    rw [orthogonal hN, Nat.mod_eq_of_lt (hj i hi), Nat.mod_eq_of_lt (hj k hk)]
    by_cases e : k = i
    · simp [e]
    have hn : j i ≠ j k := fun he => e (hinj hi hk he).symm
    rw [ite_eq_right hn, ite_eq_right e]
  let w := fun i => tone N (j i)
  have he (z : ℂ) : ((‖z‖^2 : ℝ):ℂ) = z * conj z := by
    rw [Complex.mul_conj, Complex.normSq_eq_norm_sq]
  apply Complex.ofReal_injective
  rw [Complex.ofReal_sum, Complex.ofReal_mul, Complex.ofReal_sum, Complex.ofReal_natCast, mul_sum]
  change (∑ h ∈ range N, ((‖wave S a w h‖^2:ℝ):ℂ)) = _
  simp only [he, wave, map_sum, map_mul]
  simp_rw [sum_mul]
  simp_rw [mul_sum]
  rw [sum_comm]
  refine sum_congr rfl fun i hi => ?_
  rw [sum_comm]
  calc
    _ = ∑ k ∈ S, (a i * conj (a k)) * (if k = i then (N:ℂ) else 0) := by
      refine sum_congr rfl fun k hk => ?_
      rw [← ort i hi k hk, mul_sum]
      exact sum_congr rfl fun h _ => by dsimp [w]; ring
    _ = _ := by simp [hi, mul_comm]

#print axioms tone_primitive
#print axioms tone_period
#print axioms tone_symm
#print axioms tone_norm
#print axioms tone_eq_iff
#print axioms tone_conj
#print axioms orthogonal
#print axioms grid_energy

end Erdos688.Sieve
