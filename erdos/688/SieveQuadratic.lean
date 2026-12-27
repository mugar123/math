import SieveNodes
import SieveMenus
import AnchorCriterion

/-!
# Criba para los indicadores centrados de listas

Una combinación real se representa en las frecuencias k/p para
0 < k < p. La separación permite usar una única malla de H nodos
si p*q ≤ H para todos los primos de la banda, diagonal incluida.
-/
namespace Erdos688.Sieve
open Finset Anchor
open scoped Real

abbrev Label := Sigma (fun _ : ℕ => ℕ)

def labels (P : Finset ℕ) : Finset Label := P.sigma modes

theorem mem_labels {P : Finset ℕ} {i : Label} :
    i ∈ labels P ↔ i.1 ∈ P ∧ 0 < i.2 ∧ i.2 < i.1 := by
  simp [labels, modes, Nat.pos_iff_ne_zero]

noncomputable def primeWave (i : Label) := tone i.1 i.2

noncomputable def weightCoeff (a : ℕ → ℕ) (M : ℕ → Finset ℕ)
    (c : ℕ → ℝ) (i : Label) := (c i.1:ℂ) * coeff a M i.1 i.2

theorem label_expansion {P : Finset ℕ} {M : ℕ → Finset ℕ}
    (hp : ∀ p ∈ P, p.Prime) (hm : ∀ p ∈ P, ∀ z ∈ M p, z < p)
    (a : ℕ → ℕ) (c : ℕ → ℝ) (h : ℕ) :
    wave (labels P) (weightCoeff a M c) primeWave h =
      ((∑ p ∈ P, c p * centered a M (density M) h p : ℝ):ℂ) := by
  unfold wave labels
  rw [sum_sigma, Complex.ofReal_sum]
  refine sum_congr rfl fun p hP => ?_
  rw [Complex.ofReal_mul, ← centered_wave (hp p hP).pos a M (hm p hP), wave, mul_sum]
  exact sum_congr rfl fun k _ => mul_assoc _ _ _

theorem label_energy {P : Finset ℕ} {M : ℕ → Finset ℕ} {b : ℝ}
    (hp : ∀ p ∈ P, p.Prime) (hm : ∀ p ∈ P, ∀ z ∈ M p, z < p)
    (hb : ∀ p ∈ P, density M p ≤ b) (a : ℕ → ℕ) (c : ℕ → ℝ) :
    (∑ i ∈ labels P, ‖weightCoeff a M c i‖ ^2) ≤ b * ∑ p ∈ P, c p ^2 := by
  rw [labels, sum_sigma, mul_sum]
  refine sum_le_sum fun p hP => ?_
  calc
    _ = (c p)^2 * ∑ k ∈ modes p, ‖coeff a M p k‖ ^2 := by
      rw [mul_sum]
      refine sum_congr rfl fun k _ => ?_
      simp only [weightCoeff, norm_mul, Complex.norm_real, Real.norm_eq_abs, mul_pow, sq_abs]
    _ ≤ (c p)^2 * b :=
      mul_le_mul_of_nonneg_left ((coeff_energy (hp p hP).pos a M (hm p hP)).trans
        (hb p hP)) (sq_nonneg _)
    _ = _ := mul_comm _ _

noncomputable def constant (H : ℕ) := (2+2*(2*π)^2) * H

theorem separated {H : ℕ} {P : Finset ℕ} (hH : 0 < H) (hp : ∀ p ∈ P, p.Prime)
    (hs : ∀ p ∈ P, ∀ q ∈ P, p*q ≤ H) (A : Label → ℂ) :
    (∑ h ∈ range H, ‖wave (labels P) A primeWave h‖^2) ≤
      constant H * ∑ i ∈ labels P, ‖A i‖^2 := by
  let j : Label → ℕ := fun i => node H i.1 i.2
  let d : Label → ℂ := fun i => phase (shiftAngle H i.1 i.2)
  have hj : ∀ i ∈ labels P, j i < H := fun _ hi => node_range hH (mem_labels.mp hi).2.2
  have hi : Set.InjOn j ↑(labels P) := by
    rintro ⟨p,k⟩ h₁ ⟨q,l⟩ h₂ h
    obtain ⟨hp',hk,hk'⟩ := mem_labels.mp h₁
    have hq' := (mem_labels.mp h₂).1
    obtain ⟨rfl,rfl⟩ := node_inj (hs p hp' q hq') (hp p hp') (hp q hq') hk hk' h
    rfl
  have hd : ∀ i ∈ labels P, ‖d i‖ = 1 ∧ ‖d i - 1‖ ≤ 2*π/(H:ℝ) :=
    fun i hi' => phase_close hH (hp i.1 (mem_labels.mp hi').1).pos i.2
  have hw : primeWave = (fun i => tone H (j i) * d i) :=
    funext fun i => phase_factor H i.1 i.2
  rw [hw]
  exact perturb hH hj hi hd A

theorem quadratic {H : ℕ} {P : Finset ℕ} {M : ℕ → Finset ℕ} {b : ℝ}
    (hH : 0 < H) (hp : ∀ p ∈ P, p.Prime) (hs : ∀ p ∈ P, ∀ q ∈ P, p*q ≤ H)
    (hm : ∀ p ∈ P, ∀ z ∈ M p, z < p) (hb : ∀ p ∈ P, density M p ≤ b)
    (a : ℕ → ℕ) :
    QuadraticBound H P (centered a M (density M)) (constant H * b) := by
  intro c
  have hn : 0 ≤ constant H := by unfold constant; positivity
  calc
    _ = ∑ h ∈ range H, ‖wave (labels P) (weightCoeff a M c) primeWave h‖^2 := by
      refine sum_congr rfl fun h _ => ?_
      rw [label_expansion hp hm, Complex.norm_real, Real.norm_eq_abs, sq_abs]
    _ ≤ constant H * ∑ i ∈ labels P, ‖weightCoeff a M c i‖^2 :=
      separated hH hp hs _
    _ ≤ constant H * (b * ∑ p ∈ P, c p ^2) :=
      mul_le_mul_of_nonneg_left (label_energy hp hm hb a c) hn
    _ = _ := (mul_assoc _ _ _).symm

#print axioms mem_labels
#print axioms label_expansion
#print axioms label_energy
#print axioms separated
#print axioms quadratic

end Erdos688.Sieve
