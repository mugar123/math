import DualBox

/-!
# Coordenadas de un funcional separador

Por las direcciones libres del ortante cada coordenada es no negativa.
La masa total es positiva gracias a la separación estricta.
-/

namespace Erdos688.Fractional
open Finset Weighted

noncomputable def axis (X : Finset ℕ) (j : ℕ) : X → ℝ :=
  fun i => if (i : ℕ) = j then 1 else 0

noncomputable def coeff {X : Finset ℕ} (f : StrongDual ℝ (X → ℝ)) (j : ℕ) :=
  f (axis X j)

theorem expand_axes (X : Finset ℕ) (y : ℕ → ℝ) :
    (fun i : X => y i) = ∑ j ∈ X, y j • axis X j := by
  ext i
  simp [axis, mul_ite, i.property]

theorem evaluate {X : Finset ℕ} (f : StrongDual ℝ (X → ℝ)) (y : ℕ → ℝ) :
    f (fun i : X => y i) = ∑ j ∈ X, coeff f j * y j := by
  rw [expand_axes X y, map_sum]
  exact sum_congr rfl fun j _ => by rw [map_smul, smul_eq_mul, mul_comm, coeff]

theorem coeff_nonneg {X : Finset ℕ} {f : StrongDual ℝ (X → ℝ)} {m t : ℝ}
    (h : ∀ y : X → ℝ, (∀ i, t ≤ y i) → m < f y) (j : ℕ) :
    0 ≤ coeff f j := by
  by_contra! hneg
  let c : X → ℝ := fun _ => t
  have hc : m < f c := h c (fun _ => le_rfl)
  let a := (m - f c) / coeff f j
  have ha : 0 ≤ a := div_nonneg_of_nonpos (sub_nonpos.mpr hc.le) hneg.le
  have h' := h (c + a • axis X j) (fun i => by
    change t ≤ t + a * (if (i : ℕ) = j then 1 else 0)
    exact le_add_of_nonneg_right (mul_nonneg ha (by split <;> simp)))
  rw [map_add, map_smul, smul_eq_mul, ← coeff, show a * coeff f j = m - f c from
    div_mul_cancel₀ _ hneg.ne] at h'
  linarith only [h']

theorem coeff_mass {P X : Finset ℕ} (pos : ∀ p ∈ P, 0 < p)
    {f : StrongDual ℝ (X → ℝ)} {m t : ℝ}
    (lo : ∀ μ ∈ box P, f (points P X μ) < m)
    (hi : ∀ y : X → ℝ, (∀ i, t ≤ y i) → m < f y) :
    0 < ∑ j ∈ X, coeff f j := by
  have hpos := coeff_nonneg hi
  by_contra! h
  have hz : ∀ j ∈ X, coeff f j = 0 := by
    intro j hj
    exact le_antisymm ((single_le_sum (f := coeff f) (fun i _ => hpos i) hj).trans h) (hpos j)
  have he : ∀ y : ℕ → ℝ, f (fun i : X => y i) = 0 := by
    intro y
    rw [evaluate]
    exact sum_eq_zero fun j hj => by rw [hz j hj, zero_mul]
  let a := fun _ : ℕ => (0 : ℕ)
  have hu := lo _ (box_single pos a)
  have hv := hi (fun _ => t) (fun _ => le_rfl)
  have hu' : 0 < m := (he (load P (single a))).symm.trans_lt hu
  have hv' : m < 0 := hv.trans_eq (he (fun _ => t))
  exact hu'.not_ge hv'.le

#print axioms expand_axes
#print axioms evaluate
#print axioms coeff_nonneg
#print axioms coeff_mass

end Erdos688.Fractional
