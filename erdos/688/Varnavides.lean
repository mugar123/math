import Steps
import Mathlib.Combinatorics.Additive.Corner.Roth
import Mathlib.Data.Nat.ModEq

/-!
# Erdős 688 · Diferencias distintas en una clase de residuos

En una clase módulo t se elige un paso r·t cuyos primeros M múltiplos
no son pasos de progresiones de tres puntos en A. Cada ventana de longitud
M con ese paso está libre de progresiones. Al sumar sobre ventanas trasladadas,
cada elemento de la clase se cuenta exactamente M veces.
-/

namespace Erdos688.AP

open Finset

/-- Cada paso conocido excluye a lo sumo M enteros r. -/
private theorem good_step (A : Finset ℕ) (M t : ℕ) (ht : 0 < t) :
    ∃ r : ℕ, 0 < r ∧ r ≤ M * ((steps A).filter fun s => t ∣ s).card + 1 ∧
      ∀ i : ℕ, 0 < i → i ≤ M → i * (r*t) ∉ steps A := by
  let P := (steps A).filter fun s => t ∣ s
  let B := (Icc 1 M ×ˢ P).image fun u => u.2 / (u.1*t)
  have hc : B.card ≤ M * P.card := by
    refine card_image_le.trans ?_
    rw [card_product, Nat.card_Icc, Nat.add_sub_cancel]
  have hex : ∃ r ∈ Icc 1 (M * P.card + 1), r ∉ B := by
    by_contra! h
    have := card_le_card (show Icc 1 (M * P.card + 1) ⊆ B from fun r hr => h r hr)
    rw [Nat.card_Icc] at this
    omega
  obtain ⟨r, hr, hnot⟩ := hex
  obtain ⟨hl,hu⟩ := mem_Icc.mp hr
  refine ⟨r,hl,hu,?_⟩
  intro i hi hM hs
  have hp : i * (r*t) ∈ P :=
    mem_filter.mpr ⟨hs, dvd_mul_of_dvd_right (dvd_mul_left _ _) i⟩
  apply hnot
  refine mem_image.mpr ⟨(i, i * (r*t)), mem_product.mpr ⟨mem_Icc.mpr ⟨hi,hM⟩,hp⟩, ?_⟩
  change i*(r*t)/(i*t) = r
  rw [Nat.mul_left_comm, Nat.mul_div_cancel _ (Nat.mul_pos hi ht)]

/-- Rangos de una clase de residuos, medidos desde el comienzo del intervalo. -/
theorem class_card (b L t a : ℕ) :
    ((Ico b (b+L)).filter fun m => a % t = m % t).card ≤ L/t + 1 := by
  rw [← card_range (L/t+1)]
  apply card_le_card_of_injOn (fun x => (x-b)/t)
  · intro x hx
    obtain ⟨hl,hu⟩ := mem_Ico.mp (mem_filter.mp hx).1
    exact mem_range.mpr (Nat.lt_succ_of_le (Nat.div_le_div_right (by omega)))
  · intro x hx y hy he
    obtain ⟨hxi,hxa⟩ := mem_filter.mp hx
    obtain ⟨hyi,hya⟩ := mem_filter.mp hy
    have hm : (x-b)%t = (y-b)%t := Nat.ModEq.sub_right
      (mem_Ico.mp hxi).1 (mem_Ico.mp hyi).1 (hxa.symm.trans hya)
    have h₁ := Nat.mod_add_div (x-b) t
    have h₂ := Nat.mod_add_div (y-b) t
    change (x-b)/t = (y-b)/t at he
    rw [he] at h₁
    have := (mem_Ico.mp hxi).1
    have := (mem_Ico.mp hyi).1
    omega

def window (B : Finset ℕ) (M u y : ℕ) :=
  (range M).filter fun i => y ∈ B.image (fun x => x+i*u)

/-- Orientando los índices de menor a mayor, los tres elementos de A
    aparecen de mayor a menor, pues se resta el desplazamiento del índice. -/
theorem no_index_triple {A B : Finset ℕ} (hB : B ⊆ A) {M u y : ℕ}
    (hu : 0 < u) (hgood : ∀ i : ℕ, 0 < i → i ≤ M → i*u ∉ steps A)
    {i j k : ℕ} (hi : i ∈ window B M u y) (hj : j ∈ window B M u y)
    (hk : k ∈ window B M u y) (he : i+k = j+j) (hlt : i < j) : False := by
  have hjM := mem_range.mp (mem_filter.mp hj).1
  obtain ⟨x,hx,hxi⟩ := mem_image.mp (mem_filter.mp hi).2
  obtain ⟨z,hz,hzj⟩ := mem_image.mp (mem_filter.mp hj).2
  obtain ⟨w,hw,hwk⟩ := mem_image.mp (mem_filter.mp hk).2
  have h₁ : i*u + (j-i)*u = j*u := by
    rw [← Nat.add_mul, Nat.add_sub_of_le hlt.le]
  have h₂ : j*u + (j-i)*u = k*u := by
    rw [← Nat.add_mul, show j + (j-i) = k by omega]
  apply hgood (j-i) (by omega) (by omega)
  rw [mem_steps]
  refine ⟨Nat.mul_pos (by omega) hu,w,hB hw,?_,?_⟩
  · rw [show w + (j-i)*u = z by omega]
    exact hB hz
  · rw [show w + 2*((j-i)*u) = x by omega]
    exact hB hx

/-- Longitud común de las ventanas. No depende del módulo ni del intervalo. -/
theorem window_length (D : ℕ) :
    ∃ M : ℕ, 0 < M ∧ ∀ F : Finset ℕ, F ⊆ range M → ThreeAPFree (F : Set ℕ) →
      D * F.card ≤ M := by
  let δ : ℝ := ((D:ℝ) + 1)⁻¹
  let M := cornersTheoremBound (δ / 3) + 1
  have hδ : 0 < δ := by unfold δ; positivity
  refine ⟨M, Nat.succ_pos _, ?_⟩
  intro F hF hf
  have hsmall : (F.card : ℝ) < δ * M := by
    exact lt_of_not_ge (fun h => roth_3ap_theorem_nat δ hδ (Nat.le_succ _) F hF h hf)
  rw [show δ = ((D:ℝ) + 1)⁻¹ by rfl, lt_inv_mul_iff₀ (by positivity)] at hsmall
  have h : (D+1)*F.card < M := by exact_mod_cast hsmall
  rw [Nat.add_mul, Nat.one_mul] at h
  omega

theorem double_windows (B Y : Finset ℕ) (M u : ℕ)
    (hy : ∀ i ∈ range M, ∀ x ∈ B, x+i*u ∈ Y) :
    (∑ y ∈ Y, (window B M u y).card) = M * B.card := by
  simp only [window, card_filter]
  rw [sum_comm]
  have h (i : ℕ) (hi : i ∈ range M) :
      (∑ y ∈ Y, if y ∈ B.image (fun x => x+i*u) then 1 else 0) = B.card := by
    have hsub : B.image (fun x => x+i*u) ⊆ Y := by
      intro y hmem
      obtain ⟨x,hx,rfl⟩ := mem_image.mp hmem
      exact hy i hi x hx
    rw [sum_ite_mem, inter_eq_right.mpr hsub, sum_const, smul_eq_mul, Nat.mul_one,
      card_image_of_injective _ (fun x z h => Nat.add_right_cancel h)]
  rw [sum_congr rfl h, sum_const, card_range, smul_eq_mul]

theorem ap_count (D : ℕ) :
    ∃ C : ℕ, ∀ (A : Finset ℕ) (b L t a : ℕ), 0 < t → A ⊆ Finset.Ico b (b+L) →
      D * (A.filter fun m => a % t = m % t).card ≤
        L/t + C * (1 + ((steps A).filter fun s => t ∣ s).card) := by
  obtain ⟨M,hM,hfree⟩ := window_length D
  refine ⟨M*M+M+1, ?_⟩
  intro A b L t a ht ha
  obtain ⟨r, hr, hsize, hgood⟩ := good_step A M t ht
  let B := A.filter fun m => a % t = m % t
  let Y := (Ico b (b + (L + M*r*t))).filter fun m => a % t = m % t
  have hy : ∀ i ∈ range M, ∀ x ∈ B, x+i*(r*t) ∈ Y := by
    intro i hi x hx
    obtain ⟨hx',he⟩ := mem_filter.mp hx
    obtain ⟨hl,hu⟩ := mem_Ico.mp (ha hx')
    have hle := Nat.mul_le_mul_right (r*t) (mem_range.mp hi).le
    rw [← Nat.mul_assoc M r t] at hle
    refine mem_filter.mpr ⟨mem_Ico.mpr ⟨by omega,by omega⟩, ?_⟩
    rwa [← Nat.mul_assoc, Nat.add_mul_mod_self_right]
  have hB : B ⊆ A := filter_subset _ _
  have hw (y : ℕ) (_ : y ∈ Y) : D * (window B M (r*t) y).card ≤ M := by
    apply hfree _ (filter_subset _ _)
    intro i hi j hj k hk he
    rcases lt_trichotomy i j with hlt | h | hgt
    · exact (no_index_triple hB (Nat.mul_pos hr ht) hgood hi hj hk he hlt).elim
    · exact h
    · exact (no_index_triple hB (Nat.mul_pos hr ht) hgood hk hj hi
        (by omega) (by omega)).elim
  have h := Finset.sum_le_sum hw
  rw [← mul_sum, double_windows B Y M (r*t) hy, sum_const, smul_eq_mul,
    Nat.mul_left_comm D M, Nat.mul_comm Y.card M] at h
  have hb : D * B.card ≤ Y.card := Nat.le_of_mul_le_mul_left h hM
  have hc : Y.card ≤ L/t + M*r + 1 := by
    rw [← Nat.add_mul_div_right L (M*r) ht]
    exact class_card b _ t a
  refine (hb.trans hc).trans ?_
  have hmr := Nat.mul_le_mul_left M hsize
  rw [Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc] at hmr
  rw [Nat.mul_add, Nat.mul_one, Nat.add_mul, Nat.add_mul, Nat.one_mul]
  omega

#print axioms ap_count
end Erdos688.AP
