import Conjectures.JointEntropy.PathBalanceLaw

/-! The three operations preserve normalization and the sum of differential
entropies. The logarithmic corrections for the reciprocal dilations cancel.
There is no strict positivity assumption on either density. -/

open Real MeasureTheory InnerProductSpace
open scoped SchwartzMap InnerProductSpace ComplexConjugate
noncomputable section
namespace JointEntropy.Path.Balance
open Quantum Quantum.Mixed

variable {a : ℝ} {n : ℕ}

theorem entropy_scale (ha : 0 < a) {h : ℝ → ℝ} (hi : Integrable h)
    (hm : (∫ x, h x) = 1) (he : EntropyIntegrable h) :
    entropy (fun x => a * h (a*x)) = entropy h - log a := by
  let k := fun x => -(h x * log (h x)) - log a * h x
  have hh : (fun x => -(a * h (a*x) * log (a * h (a*x)))) =
      fun x => a * k (a*x) := by
    funext x
    dsimp only [k]
    by_cases hz : h (a*x) = 0
    · simp [hz]
    rw [Real.log_mul ha.ne' hz]
    ring
  rw [entropy, hh, integral_const_mul, Measure.integral_comp_mul_left k,
    abs_of_pos (inv_pos.mpr ha), smul_eq_mul, mul_inv_cancel_left₀ ha.ne']
  unfold k
  rw [integral_sub he (hi.const_mul _), integral_const_mul, hm, mul_one]
  rfl

def sumEntropy (f : Fin n → S) := entropy (waves f).bornX + entropy (waves f).bornP

theorem sumEntropy_law (f : Fin n → S) :
    sumEntropy f = entropy (law f) + entropy (law (physical ∘ f)) := by
  rw [sumEntropy, bornX_eq, bornP_eq]

theorem sumEntropy_displace (q p : ℝ) (f : Fin n → S) :
    sumEntropy (displace q p ∘ f) = sumEntropy f := by
  rw [sumEntropy_law, displace_X, displace_P, entropy_shift, entropy_shift, sumEntropy_law]

theorem sumEntropy_physical (f : Fin n → S) :
    sumEntropy (physical ∘ f) = sumEntropy f := by
  have h : entropy (fun x => law f (-x)) = entropy (law f) :=
    integral_neg_eq_self (fun x => -(law f x * log (law f x))) volume
  rw [sumEntropy_law, physical_P, h, add_comm, sumEntropy_law]

theorem sumEntropy_tri (ha : 0 < a) {f : Fin n → S} (hd : IsDensity (waves f).op) :
    sumEntropy (tri ha 0 ∘ f) = sumEntropy f := by
  have he := (waves f).hasEnergy hd (domain f)
  obtain ⟨hx, hp⟩ := (waves f).energy_bounds (domain f) hd he
  have mx : (∫ x, (waves f).bornX x) = 1 :=
    (integral_congr_ae ((waves f).born_position hd).symm).trans (hd.born_mass _)
  have mp : (∫ x, (waves f).bornP x) = 1 :=
    (integral_congr_ae ((waves f).born_momentum hd (domain f)).symm).trans (hd.born_mass _)
  rw [sumEntropy_law, tri_X ha, tri_P ha, ← bornX_eq f, ← bornP_eq f,
    entropy_scale ha hx.integrable mx hx.entropy,
    entropy_scale (inv_pos.mpr ha) hp.integrable mp hp.entropy,
    Real.log_inv, sumEntropy]
  ring

theorem form_displace (q p : ℝ) (f g : Fin n → S) :
    form (displace q p ∘ f) (displace q p ∘ g) = form f g := by
  apply Finset.sum_congr rfl
  intro i _
  simp only [Function.comp_apply, ← Fock.asWave_ket, displace_wave, Wave.shift_inner]

theorem form_tri (ha : 0 < a) (b : ℝ) (f g : Fin n → S) :
    form (tri ha b ∘ f) (tri ha b ∘ g) = form f g := by
  simp only [form, Function.comp_apply, tri_toLp, LinearIsometryEquiv.inner_map_map]

theorem form_physical (f g : Fin n → S) :
    form (physical ∘ f) (physical ∘ g) = form f g := by
  simp only [form, Function.comp_apply, physical_toLp, LinearIsometryEquiv.inner_map_map]

theorem density_displace (q p : ℝ) {f : Fin n → S} (hd : IsDensity (waves f).op) :
    IsDensity (waves (displace q p ∘ f)).op := by
  rwa [density_iff, form_displace, ← density_iff]

theorem density_tri (ha : 0 < a) (b : ℝ) {f : Fin n → S} (hd : IsDensity (waves f).op) :
    IsDensity (waves (tri ha b ∘ f)).op := by
  rwa [density_iff, form_tri, ← density_iff]

theorem density_physical {f : Fin n → S} (hd : IsDensity (waves f).op) :
    IsDensity (waves (physical ∘ f)).op := by
  rwa [density_iff, form_physical, ← density_iff]









end JointEntropy.Path.Balance
