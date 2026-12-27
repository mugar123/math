import SieveGrid

/-!
# De nodos exactos a frecuencias cercanas

Se escribe d^h como uno más la suma de las diferencias entre potencias
consecutivas. Para cada diferencia se vuelve a usar Parseval en la malla
original. Así se evita una suma de núcleos con singularidad armónica.
-/
namespace Erdos688.Sieve
open Finset
open scoped Real

variable {ι : Type*}

noncomputable def step (a d : ι → ℂ) (t : ℕ) (i : ι) :=
  a i * d i ^ t * (d i - 1)

theorem wave_split (S : Finset ι) (a w d : ι → ℂ) (h : ℕ) :
    wave S a (fun i => w i * d i) h =
      wave S a w h + ∑ t ∈ range h, wave S (step a d t) w h := by
  unfold wave
  rw [sum_comm (s:=range h) (t:=S), ← sum_add_distrib]
  refine sum_congr rfl fun i _ => ?_
  have he : (∑ t ∈ range h, step a d t i) = a i * (d i ^ h - 1) := by
    rw [← geom_sum_mul (d i) h, ← mul_assoc, mul_sum, sum_mul]
    rfl
  rw [← sum_mul, he, mul_pow]
  ring

theorem norm_sq_split {N h : ℕ} (hh : h ≤ N) (z : ℂ) (f : ℕ → ℂ) :
    ‖z + ∑ t ∈ range h, f t‖^2 ≤
      2 * ‖z‖^2 + 2 * N * ∑ t ∈ range N, ‖f t‖^2 := by
  have hc : ‖∑ t ∈ range h, f t‖ ^ 2 ≤
      (N:ℝ) * ∑ t ∈ range N, ‖f t‖^2 := by
    calc
      _ ≤ (∑ t ∈ range h, ‖f t‖)^2 :=
        pow_le_pow_left₀ (norm_nonneg _) (norm_sum_le _ _) 2
      _ ≤ ((range h).card:ℝ) * ∑ t ∈ range h, ‖f t‖^2 :=
        sq_sum_le_card_mul_sum_sq
      _ ≤ _ := by
        rw [card_range]
        exact mul_le_mul (by exact_mod_cast hh)
          (sum_le_sum_of_subset_of_nonneg (range_mono hh) (fun _ _ _ => sq_nonneg _))
          (sum_nonneg fun _ _ => sq_nonneg _) (by positivity)
  have he := pow_le_pow_left₀ (norm_nonneg _)
      (norm_add_le z (∑ t ∈ range h, f t)) 2
  linarith only [he, hc, sq_nonneg (‖z‖ - ‖∑ t ∈ range h, f t‖)]

theorem step_energy {N : ℕ} {S : Finset ι} {d : ι → ℂ} {L : ℝ}
    (hd : ∀ i ∈ S, ‖d i‖ = 1 ∧ ‖d i - 1‖ ≤ L/N) (a : ι → ℂ) (t : ℕ) :
    (∑ i ∈ S, ‖step a d t i‖^2) ≤ (L/N)^2 * ∑ i ∈ S, ‖a i‖^2 := by
  rw [mul_sum]
  refine sum_le_sum fun i hi => ?_
  rw [step, norm_mul, norm_mul, norm_pow, (hd i hi).1, one_pow, mul_one, mul_pow, mul_comm]
  exact mul_le_mul_of_nonneg_right
    (pow_le_pow_left₀ (norm_nonneg _) (hd i hi).2 2) (sq_nonneg _)

theorem perturb {N : ℕ} {S : Finset ι} {j : ι → ℕ} {d : ι → ℂ} {L : ℝ}
    (hN : 0 < N) (hj : ∀ i ∈ S, j i < N) (hinj : Set.InjOn j ↑S)
    (hd : ∀ i ∈ S, ‖d i‖ = 1 ∧ ‖d i - 1‖ ≤ L/N) (a : ι → ℂ) :
    (∑ h ∈ range N, ‖wave S a (fun i => tone N (j i) * d i) h‖^2) ≤
      (2+2*L^2) * N * ∑ i ∈ S, ‖a i‖^2 := by
  let w := fun i => tone N (j i)
  let A := ∑ i ∈ S, ‖a i‖^2
  have hn : (0:ℝ) < N := by exact_mod_cast hN
  have h₁ : (∑ h ∈ range N, ‖wave S a w h‖^2) = (N:ℝ)*A :=
    grid_energy hN hj hinj a
  have h₂ : (∑ h ∈ range N, ∑ t ∈ range N, ‖wave S (step a d t) w h‖^2) ≤
      L^2 * A := by
    rw [sum_comm]
    calc
      _ ≤ ∑ _t ∈ range N, (N:ℝ) * ((L/N)^2 * A) := by
        refine sum_le_sum fun t _ => ?_
        change (∑ h ∈ range N, ‖wave S (step a d t) (fun i => tone N (j i)) h‖^2) ≤ _
        rw [grid_energy hN hj hinj]
        exact mul_le_mul_of_nonneg_left (step_energy hd a t) hn.le
      _ = _ := by
        rw [sum_const, card_range, nsmul_eq_mul]
        field_simp
  calc
    _ ≤ ∑ h ∈ range N, (2 * ‖wave S a w h‖^2 +
           2 * N * ∑ t ∈ range N, ‖wave S (step a d t) w h‖^2) := by
      refine sum_le_sum fun h hh => ?_
      rw [wave_split S a w d]
      exact norm_sq_split (mem_range.mp hh).le (wave S a w h)
        (fun t => wave S (step a d t) w h)
    _ = 2 * ((N:ℝ) * A) + 2 * N *
        ∑ h ∈ range N, ∑ t ∈ range N, ‖wave S (step a d t) w h‖^2 := by
      rw [sum_add_distrib, ← mul_sum, ← mul_sum, h₁]
    _ ≤ 2 * ((N:ℝ) * A) + 2 * N * (L^2*A) :=
      add_le_add le_rfl (mul_le_mul_of_nonneg_left h₂ (by positivity))
    _ = _ := by change _ = (2+2*L^2) * (N:ℝ) * A; ring

#print axioms wave_split
#print axioms norm_sq_split
#print axioms step_energy
#print axioms perturb

end Erdos688.Sieve
