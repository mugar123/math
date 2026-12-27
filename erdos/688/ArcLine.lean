import ArcModel

/-!
## Segundo momento condicionado a una recta del modelo

Aquí se verifica la contribución de una etiqueta ya activada. La prueba
de que una consulta produce la distribución requerida se da por separado.
-/

open Finset
open scoped Classical
noncomputable section
namespace Erdos688.Arc
variable {F E : Type} [Field F] [Field E] [Algebra F E] [Fintype F] [Fintype E]

/-- En la recta de una etiqueta, se centra el número de compañeros. -/
def signal (K : Finset F) (B : Block E) (t : F) (s : ℚ) (x : F) : ℚ :=
  (↑(degree K (B,x,t*x) - 1) : ℚ) - s

omit [Fintype F] in
theorem signal_shape {K : Finset F} {T : Finset E} {B : Block E} {t : F}
    (hT : Suitable F T) (hb : Valid T B) (ht : t ∈ K) (s : ℚ) (x : F) :
    signal K B t s x = (if x = 0 then (#K : ℚ) - 1 else 0) - s := by
  by_cases hx : x = 0
  · subst x
    have hk : 1 ≤ #K := card_pos.mpr ⟨_,ht⟩
    rw [signal, ite_eq_left rfl, mul_zero]
    change (↑(degree K (center F B) - 1) : ℚ) - s = _
    rw [degree_center K hT hb,Nat.cast_sub hk,Nat.cast_one]
  · have hn : (x,t*x) ≠ (0,0) := fun he => hx (congrArg Prod.fst he)
    have h := degree_other K (z := (B,x,t*x)) hn
    rw [signal, ite_eq_right hx,Nat.sub_eq_zero_of_le h,Nat.cast_zero]

theorem signal_sum {K : Finset F} {T : Finset E} {B : Block E} {t : F}
    (hT : Suitable F T) (hb : Valid T B) (ht : t ∈ K) (s : ℚ) :
    ∑ x : F, signal K B t s x = (#K : ℚ) - 1 - Fintype.card F * s := by
  simp_rw [signal_shape hT hb ht]
  rw [sum_sub_distrib]
  simp

/- Promediar la correlación sobre todos los desplazamientos, incluido cero. -/
omit [Field E] [Algebra F E] [Fintype E] in
theorem shift_sum (f : F → ℚ) :
    ∑ x : F, ∑ d : F, f x * f (x+d) = (∑ x : F, f x)^2 := by
  rw [sq, sum_mul]
  apply sum_congr rfl
  intro x _
  rw [← mul_sum]
  exact congrArg (f x * ·) (Equiv.sum_comp (Equiv.addLeft x) f)

theorem line_correlation {K : Finset F} {T : Finset E} {B : Block E} {t : F}
    (hT : Suitable F T) (hb : Valid T B) (ht : t ∈ K) {s r : ℚ}
    (hr : Fintype.card F * r = (#K : ℚ) - 1 - Fintype.card F * s) :
    (∑ x : F, ∑ d : F, signal K B t s x * signal K B t s (x+d)) /
      (Fintype.card F : ℚ)^2 = r^2 := by
  have hn : (Fintype.card F : ℚ) ≠ 0 := by positivity
  rw [shift_sum,signal_sum hT hb ht,← hr,mul_pow]
  exact mul_div_cancel_left₀ _ (pow_ne_zero _ hn)

/-- Aplicación con el peso común 1/P de las etiquetas y media v/P. -/
theorem equal_weight_correlation {K : Finset F} {T : Finset E} {B : Block E} {t : F}
    (hT : Suitable F T) (hb : Valid T B) (ht : t ∈ K) {P : ℚ} (hp : P ≠ 0)
    (hs : P * ((#K : ℚ)-1) = Fintype.card F * ((Fintype.card E : ℚ)-1)) :
    let s : ℚ := Fintype.card E / P
    (∑ x : F, ∑ d : F, signal K B t s x * signal K B t s (x+d)) /
      (Fintype.card F : ℚ)^2 = 1/P^2 := by
  have he : (Fintype.card F : ℚ) * (-1/P) =
      (#K : ℚ)-1 - Fintype.card F * (Fintype.card E / P : ℚ) := by
    apply mul_right_cancel₀ hp
    rw [sub_mul,mul_assoc,div_mul_cancel₀ _ hp,mul_assoc,div_mul_cancel₀ _ hp]
    linear_combination -hs
  dsimp only
  rw [line_correlation hT hb ht he,div_pow]
  norm_num

end Erdos688.Arc
end
