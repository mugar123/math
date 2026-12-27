import SieveGrid
import AnchorPair

/-!
# Expansión de una fila de ofertas y coste de sus coeficientes

La frecuencia cero es exactamente la densidad de la lista. Suprimirla
produce el centrado usado en Anchor.QuadraticBound.
-/
namespace Erdos688.Sieve
open Finset Anchor
open scoped ComplexConjugate

noncomputable def menuSum (M : ℕ → Finset ℕ) (p k : ℕ) : ℂ :=
  ∑ z ∈ M p, tone p z ^ k

noncomputable def coeff (a : ℕ → ℕ) (M : ℕ → Finset ℕ) (p k : ℕ) : ℂ :=
  (p:ℂ)⁻¹ * tone p k ^ (a p) * conj (menuSum M p k)

theorem one_term {p z : ℕ} (hp : 0 < p) (hz : z < p) (x : ℕ) :
    (∑ k ∈ range p, tone p k ^ x * conj (tone p z ^ k)) =
      if x % p = z then (p:ℂ) else 0 := by
  calc
    _ = ∑ k ∈ range p, tone p x ^ k * conj (tone p z ^ k) :=
      sum_congr rfl fun k _ => by rw [tone_symm p k x]
    _ = _ := by rw [orthogonal hp, Nat.mod_eq_of_lt hz]

theorem complete_wave {p : ℕ} (hp : 0 < p) (a : ℕ → ℕ) (M : ℕ → Finset ℕ)
    (hm : ∀ z ∈ M p, z < p) (h : ℕ) :
    wave (range p) (coeff a M p) (tone p) h = (flag a M h p : ℂ) := by
  have he (k : ℕ) : coeff a M p k * tone p k ^ h =
      (p:ℂ)⁻¹ * ∑ z ∈ M p, tone p k ^ (a p+h) * conj (tone p z ^ k) := by
    rw [coeff, menuSum, map_sum, mul_sum, sum_mul, mul_sum]
    refine sum_congr rfl fun z _ => ?_
    rw [pow_add]
    ring
  unfold wave
  simp_rw [he]
  rw [← mul_sum, sum_comm]
  have hu : (∑ z ∈ M p, ∑ k ∈ range p, tone p k ^ (a p+h) * conj (tone p z ^ k)) =
      ∑ z ∈ M p, if (a p+h) % p = z then (p:ℂ) else 0 :=
    sum_congr rfl fun z hz => one_term hp (hm z hz) _
  rw [hu, sum_ite_eq]
  have hpn : (p:ℂ) ≠ 0 := by exact_mod_cast hp.ne'
  by_cases hv : (a p + h) % p ∈ M p <;> simp [hv, flag, success, hpn]

theorem zero_coeff (a : ℕ → ℕ) (M : ℕ → Finset ℕ) (p : ℕ) :
    coeff a M p 0 = (density M p : ℂ) := by
  simp [coeff, menuSum, tone, density, mul_comm]

def modes (p : ℕ) := (range p).erase 0

theorem centered_wave {p : ℕ} (hp : 0 < p) (a : ℕ → ℕ) (M : ℕ → Finset ℕ)
    (hm : ∀ z ∈ M p, z < p) (h : ℕ) :
    wave (modes p) (coeff a M p) (tone p) h = (centered a M (density M) h p : ℂ) := by
  unfold wave modes
  rw [sum_erase_eq_sub (mem_range.mpr hp)]
  change wave (range p) (coeff a M p) (tone p) h - _ = _
  rw [complete_wave hp a M hm, zero_coeff, centered, Complex.ofReal_sub]
  simp [tone]

theorem menu_energy {p : ℕ} (hp : 0 < p) (M : ℕ → Finset ℕ)
    (hm : ∀ z ∈ M p, z < p) :
    (∑ k ∈ range p, ‖menuSum M p k‖ ^2) = (p:ℝ) * (M p).card := by
  have hi : Set.InjOn (fun z : ℕ => z) ↑(M p) := fun _ _ _ _ he => he
  simpa [wave, menuSum] using grid_energy hp hm hi (fun _ => 1)

theorem coeff_energy {p : ℕ} (hp : 0 < p) (a : ℕ → ℕ) (M : ℕ → Finset ℕ)
    (hm : ∀ z ∈ M p, z < p) :
    (∑ k ∈ modes p, ‖coeff a M p k‖^2) ≤ density M p := by
  calc
    _ ≤ ∑ k ∈ range p, ‖coeff a M p k‖^2 :=
      sum_le_sum_of_subset_of_nonneg (erase_subset _ _) fun _ _ _ => sq_nonneg _
    _ = (p:ℝ)⁻¹ ^ 2 * ∑ k ∈ range p, ‖menuSum M p k‖ ^ 2 := by
      rw [mul_sum]
      refine sum_congr rfl fun k _ => ?_
      simp only [coeff, norm_mul, norm_inv, norm_pow, tone_norm hp, one_pow, mul_one,
        Complex.norm_conj, Complex.norm_natCast, mul_pow]
    _ = density M p := by
      have hpr : (p:ℝ) ≠ 0 := by exact_mod_cast hp.ne'
      rw [menu_energy hp M hm, density]
      field_simp

#print axioms one_term
#print axioms complete_wave
#print axioms zero_coeff
#print axioms centered_wave
#print axioms menu_energy
#print axioms coeff_energy

end Erdos688.Sieve
