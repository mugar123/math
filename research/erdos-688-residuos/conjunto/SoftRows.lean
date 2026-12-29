import WeightedRows

/-!
# Rigidez de las clases pequeñas en un ajuste casi booleano

Se reutiliza la noción de mezcla de WeightedRows. La cota promediada
admite una ley finita arbitraria y escribe explícitamente las hipótesis
de primer momento y de pares que proporciona el resto chino.
-/

namespace Erdos688.SoftRows
open Finset Weighted

/-- El error se puede truncar en uno, incluso en los sitios de carga grande. -/
theorem point_defect {R F Z : ℝ} (hr : 0 ≤ R) (hrf : R ≤ F) (hz : Z = 0 ∨ Z = 1) :
    R * (1 - F) ≤ min 1 |F - Z| := by
  by_cases h : F ≤ 1
  · have h₁ : R * (1 - F) ≤ R := by
      nlinarith only [mul_nonneg hr (hr.trans hrf)]
    have h₂ : R * (1 - F) ≤ 1 - F := by
      nlinarith only [mul_le_mul_of_nonneg_right (hrf.trans h) (sub_nonneg.mpr h)]
    refine le_min (h₁.trans (hrf.trans h)) ?_
    rcases hz with rfl | rfl
    · rw [sub_zero]
      exact h₁.trans (hrf.trans (le_abs_self _))
    · exact h₂.trans (by linarith only [neg_le_abs (F - 1)])
  · have hp := mul_nonpos_of_nonneg_of_nonpos hr (sub_nonpos.mpr (le_of_not_ge h))
    exact hp.trans (le_min zero_le_one (abs_nonneg _))

/-- Las clases enteras del complemento sirven de máscara en cada sorteo. -/
theorem outside_charge {F H : ℝ} (hf : 0 ≤ F) (hh : H = 0 ∨ 1 ≤ H) :
    |F - (if H = 0 then 1 else 0)| ≤ |F + H - 1| := by
  rcases hh with rfl | h
  · simp
  · rw [ite_eq_right (by linarith : H ≠ 0), sub_zero, abs_of_nonneg hf]
    exact (show F ≤ F + H - 1 by linarith).trans (le_abs_self _)

/-- D2. Los sumandos retirados están contenidos en los de carga a lo sumo t. -/
theorem small_point {ι : Type*} [DecidableEq ι] (P : Finset ι) (f r : ι → ℝ)
    {t Z : ℝ} (hz : Z = 0 ∨ Z = 1)
    (h : ∀ p ∈ P, 0 ≤ r p ∧ r p ≤ f p ∧ (r p = 0 ∨ f p ≤ t)) :
    (1-t) * (∑ p ∈ P, r p) ≤ min 1 |(∑ p ∈ P, f p) - Z| +
      ∑ p ∈ P, ∑ q ∈ P.erase p, r p * f q := by
  have hr := sum_nonneg (s := P) (f := r) fun i hi => (h i hi).1
  have hrf := sum_le_sum (s := P) (f := r) (g := f) fun i hi => (h i hi).2.1
  calc
    _ ≤ (∑ p ∈ P, r p) * (1 - ∑ q ∈ P, f q) +
        ∑ p ∈ P, ∑ q ∈ P.erase p, r p * f q := by
      rw [mul_sum, sum_mul, ← sum_add_distrib]
      refine sum_le_sum fun p hp => ?_
      rw [← mul_sum, sum_erase_eq_sub hp]
      obtain ⟨hrp, _, e | e⟩ := h p hp
      · simp [e]
      · nlinarith only [mul_le_mul_of_nonneg_left e hrp]
    _ ≤ _ := add_le_add_left (point_defect hr hrf hz) _

/-- Transferencia de un control por clase y por pareja a la masa total.
    s es la media en un período de la parte pequeña y g la carga completa.
    Las entradas lo y hi incluyen los errores relativos de redondeo. -/
theorem sparse_charge_bound {ι κ : Type*} [DecidableEq ι]
    (P : Finset ι) (X : Finset κ) (w Z : κ → ℝ) (f r : κ → ι → ℝ) (s g : ι → ℝ)
    {t lo hi : ℝ} (ht : t ≤ 1) (hhi : 0 ≤ hi)
    (hw : ∀ x ∈ X, 0 ≤ w x) (hz : ∀ x ∈ X, Z x = 0 ∨ Z x = 1)
    (hs : ∀ p ∈ P, 0 ≤ s p) (hg : ∀ p ∈ P, 0 ≤ g p)
    (h : ∀ x ∈ X, ∀ p ∈ P, 0 ≤ r x p ∧ r x p ≤ f x p ∧
        (r x p = 0 ∨ f x p ≤ t))
    (h₁ : ∀ p ∈ P, lo * s p ≤ ∑ x ∈ X, w x * r x p)
    (h₂ : ∀ p ∈ P, ∀ q ∈ P, p ≠ q →
        ∑ x ∈ X, w x * (r x p * f x q) ≤ hi * s p * g q) :
    ((1-t)*lo - hi * ∑ p ∈ P, g p) * (∑ p ∈ P, s p) ≤
      ∑ x ∈ X, w x * min 1 |(∑ p ∈ P, f x p) - Z x| := by
  have hlow : lo * (∑ p ∈ P, s p) ≤ ∑ x ∈ X, w x * ∑ p ∈ P, r x p := by
    simp only [mul_sum]
    rw [sum_comm (s := X)]
    exact sum_le_sum h₁
  have hpair : (∑ x ∈ X, w x * ∑ p ∈ P, ∑ q ∈ P.erase p, r x p * f x q) ≤
      hi * (∑ p ∈ P, s p) * (∑ p ∈ P, g p) := by
    simp only [mul_sum]
    rw [sum_comm (s := X), ← mul_sum P g, sum_mul]
    refine sum_le_sum fun p hp => ?_
    rw [sum_comm (s := X)]
    calc
      _ ≤ ∑ q ∈ P.erase p, hi * s p * g q := by
        exact sum_le_sum fun q hq => h₂ p hp q (mem_of_mem_erase hq) (ne_of_mem_erase hq).symm
      _ ≤ _ := by
        rw [← mul_sum]
        exact mul_le_mul_of_nonneg_left (sum_le_sum_of_subset_of_nonneg (erase_subset p P)
          fun q hq _ => hg q hq) (mul_nonneg hhi (hs p hp))
  have hall := sum_le_sum (s := X) fun x hx =>
    mul_le_mul_of_nonneg_left (small_point P (f x) (r x) (hz x hx) (h x hx)) (hw x hx)
  simp only [mul_add, sum_add_distrib, mul_left_comm (w _) (1-t)] at hall
  rw [← mul_sum] at hall
  linarith only [hall, hpair, mul_le_mul_of_nonneg_left hlow (sub_nonneg.mpr ht)]


/-- D3. Lo que se deja fuera de un residuo máximo se paga íntegramente
    con los coeficientes pequeños, también en caso de empate. -/
theorem mixture_rounding {P : Finset ℕ} {μ : ℕ → ℕ → ℝ} (hm : Mixture P μ)
    {p a : ℕ} (hp : p ∈ P) (ha : a ∈ range p)
    (hmax : ∀ b ∈ range p, μ p b ≤ μ p a) {t : ℝ} (ht : 1 ≤ 2*t) :
    1 - μ p a ≤ ∑ b ∈ range p, if μ p b ≤ t then μ p b else 0 := by
  classical
  have hn := hm.prob p hp
  have he : ∑ b ∈ (range p).erase a, μ p b = 1 - μ p a := by
    rw [sum_erase_eq_sub ha, hm.total p hp]
  rw [← he]
  calc
    _ = ∑ b ∈ (range p).erase a, if μ p b ≤ t then μ p b else 0 := by
      refine sum_congr rfl fun b hb => ?_
      have hl := single_le_sum (f := μ p) (s := (range p).erase a)
        (fun i hi => hn i (mem_of_mem_erase hi)) hb
      rw [he] at hl
      have hb' : μ p b ≤ t := by linarith only [ht, hl, hmax b (mem_of_mem_erase hb)]
      simp [hb']
    _ ≤ _ := by
      apply sum_le_sum_of_subset_of_nonneg (erase_subset a (range p))
      intro b hb _
      split
      · exact hn b hb
      · exact le_rfl

/-- La clase grande de una familia mixta basta para cobrar el grado restante
    en cada sitio que visitan dos de esas clases. -/
theorem forced_waste {x y T η : ℝ} (hx : 2 ≤ x) (hy : 0 ≤ y)
    (hη : 0 ≤ η) (he : η ≤ 1/2) (h : (1-η)*x + y ≤ T) :
    y ≤ max (T-1) 0 ∧ (1-2*η)*(x-1) ≤ max (T-1) 0 := by
  have hp : (0:ℝ) ≤ x-2 := by linarith only [hx]
  constructor
  · linarith only [h, hx, mul_nonneg (show 0 ≤ 1/2-η by linarith only [he])
      (show 0 ≤ x by linarith only [hx]), le_max_left (T-1) 0]
  · linarith only [h, hy, mul_nonneg hη hp, le_max_left (T-1) 0]

end Erdos688.SoftRows
