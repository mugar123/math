import ArcParameters

/-!
## La terna determina el bloque

Eliminamos las escalas por productos cruzados. La separación de parámetros
descarta primero los bloques con distinto parámetro. La independencia de
los tres monomios en el parámetro común recupera después los tres índices.
-/

open Finset
noncomputable section
namespace Erdos688.Arc
variable {F E : Type} [Field F] [Field E] [Algebra F E]

/-- Parámetro, escala no nula y traslación. -/
abbrev Block (E : Type) := E × E × E

def Valid (T : Finset E) (B : Block E) : Prop := B.1 ∈ T ∧ B.2.1 ≠ 0

def curve (x : E) (t : F) : E := algebraMap F E t * (x + algebraMap F E t)

def label (B : Block E) (t : F) : E := B.2.2 + B.2.1 * curve B.1 t

theorem curve_sub (x : E) (t a : F) : curve x t - curve x a =
    algebraMap F E (t-a) * (x + algebraMap F E (t+a)) := by
  simp only [curve, map_add, map_sub]
  ring

theorem curve_inj {x : E} (hx : Regular F x) : Function.Injective (curve x (F := F)) := by
  intro t a he
  have h := sub_eq_zero.mpr he
  rw [curve_sub] at h
  have h' := (mul_eq_zero.mp h).resolve_right (hx.add_ne _)
  exact sub_eq_zero.mp ((map_eq_zero_iff _ (algebraMap F E).injective).mp h')

theorem label_inj {T : Finset E} {B : Block E} (hT : Suitable F T) (hB : Valid T B) :
    Function.Injective (label B (F := F)) := by
  intro t a he
  exact curve_inj (hT.1 _ hB.1) (mul_left_cancel₀ hB.2 (add_left_cancel he))

theorem label_sub (B : Block E) (t a : F) :
    label B t - label B a = B.2.1 * (curve B.1 t - curve B.1 a) := by
  simp only [label]
  ring

/-- Fijados el parámetro y dos índices, las dos etiquetas fijan lo demás. -/
theorem pair_rigid {B C : Block E} {t a : F} (hx : Regular F B.1)
    (hbc : B.1 = C.1) (h : t ≠ a) (ht : label B t = label C t)
    (ha : label B a = label C a) : B = C := by
  have h₀ : label B t - label B a = label C t - label C a := by rw [ht, ha]
  rw [label_sub, label_sub, ← hbc] at h₀
  have hb := mul_right_cancel₀ (sub_ne_zero.mpr ((curve_inj hx).ne h)) h₀
  simp only [label, ← hbc, ← hb] at ha
  exact Prod.ext hbc (Prod.ext hb (add_right_cancel ha))

private theorem compare_forms {x y : E} {T : Finset E}
    (hT : Suitable F T) (hx : x ∈ T) (hy : y ∈ T)
    (r s A B C D : F) (hr : r ≠ 0) (hcd : C ≠ D)
    (he : algebraMap F E r * (x + algebraMap F E A) * (y + algebraMap F E D) =
      algebraMap F E s * (y + algebraMap F E C) * (x + algebraMap F E B)) :
    x = y ∧ r = s ∧ A = C ∧ B = D := by
  have hz : algebraMap F E (r-s)*x*y + algebraMap F E (r*D-s*C)*x +
      algebraMap F E (r*A-s*B)*y + algebraMap F E (r*A*D-s*C*B) = 0 := by
    simp only [map_mul, map_sub]
    linear_combination he
  have hxy : x = y := by
    by_contra hn
    obtain ⟨h₁,h₂,_⟩ := hT.2 x hx y hy hn _ _ _ _ hz
    have hrs := sub_eq_zero.mp h₁
    rw [← hrs] at h₂
    exact hcd (mul_left_cancel₀ hr (sub_eq_zero.mp h₂).symm)
  subst y
  have hz' : algebraMap F E (r-s)*x*x + algebraMap F E ((r*D-s*C)+(r*A-s*B))*x +
      algebraMap F E (r*A*D-s*C*B) = 0 := by
    rw [map_add, add_mul, ← add_assoc]
    exact hz
  obtain ⟨h₁,h₂,h₃⟩ := hT.1 x hx _ _ _ hz'
  have hrs := sub_eq_zero.mp h₁
  subst s
  have hd : D-C+A-B = 0 := by
    apply (mul_eq_zero.mp (show r*(D-C+A-B) = 0 by linear_combination h₂)).resolve_left hr
  have hp : A*D-C*B = 0 := by
    exact (mul_eq_zero.mp (show r*(A*D-C*B) = 0 by linear_combination h₃)).resolve_left hr
  have hb : B = D := by
    apply sub_eq_zero.mp
    apply (mul_eq_zero.mp (show (C-D)*(B-D) = 0 by linear_combination D * hd - hp)).resolve_left
    exact sub_ne_zero.mpr hcd
  exact ⟨rfl, rfl, by rw [hb] at hd; exact sub_eq_zero.mp (by linear_combination hd), hb⟩

private theorem recover_indices {a b c d e f : F} (hodd : (2 : F) ≠ 0) (hcb : c ≠ b)
    (hrs : (c-a)*(e-d) = (f-d)*(b-a)) (h₁ : c+a = f+d) (h₂ : b+a = e+d) :
    a = d ∧ b = e ∧ c = f := by
  have h₃ : c-b = f-e := by linear_combination h₁ - h₂
  have h₄ : (c-b)*(e-d) = (f-e)*(b-a) := by linear_combination hrs
  rw [← h₃] at h₄
  have h₅ := mul_left_cancel₀ (sub_ne_zero.mpr hcb) h₄
  have had : a = d := by
    apply mul_left_cancel₀ hodd
    linear_combination h₂ + h₅
  exact ⟨had, by linear_combination h₂ - had, by linear_combination h₁ - had⟩

private theorem scale_free {B C : Block E} {a b c d e f : F}
    (hs : B.2.1 ≠ 0) (h₁ : label B a = label C d)
    (h₂ : label B b = label C e) (h₃ : label B c = label C f) :
    algebraMap F E ((c-a)*(e-d)) * (B.1 + algebraMap F E (c+a)) *
      (C.1 + algebraMap F E (e+d)) =
    algebraMap F E ((f-d)*(b-a)) * (C.1 + algebraMap F E (f+d)) *
      (B.1 + algebraMap F E (b+a)) := by
  have h₄ : label B c - label B a = label C f - label C d := by rw [h₁, h₃]
  have h₅ : label B b - label B a = label C e - label C d := by rw [h₁, h₂]
  rw [label_sub, label_sub] at h₄ h₅
  have h₆ : (curve B.1 c - curve B.1 a)*(curve C.1 e - curve C.1 d) =
      (curve C.1 f - curve C.1 d)*(curve B.1 b - curve B.1 a) := by
    apply mul_left_cancel₀ hs
    linear_combination (curve C.1 e - curve C.1 d) * h₄ - (curve C.1 f - curve C.1 d) * h₅
  simp only [curve_sub] at h₆
  simp only [map_mul]
  linear_combination h₆

/-- Rigidez para una terna ordenada de etiquetas diferentes. -/
theorem triple_rigid {B C : Block E} {T : Finset E} {a b c d e f : F}
    (hodd : (2 : F) ≠ 0) (hT : Suitable F T) (hB : Valid T B) (hC : Valid T C)
    (h₁ : label B a = label C d) (h₂ : label B b = label C e)
    (h₃ : label B c = label C f)
    (hab : label B a ≠ label B b) (hac : label B a ≠ label B c)
    (hbc : label B b ≠ label B c) :
    B = C ∧ a = d ∧ b = e ∧ c = f := by
  have hca : c ≠ a := fun h => hac (congrArg (label B) h.symm)
  have hcb : c ≠ b := fun h => hbc (congrArg (label B) h.symm)
  have hed : e ≠ d := by
    intro h
    apply hab
    rw [h₁,h₂,h]
  have hfe : f+d ≠ e+d := by
    intro h
    apply hbc
    rw [h₂,h₃,add_right_cancel h]
  obtain ⟨hbc',hrs,h₄,h₅⟩ := compare_forms hT hB.1 hC.1 _ _ _ _ _ _
    (mul_ne_zero (sub_ne_zero.mpr hca) (sub_ne_zero.mpr hed)) hfe (scale_free hB.2 h₁ h₂ h₃)
  obtain ⟨had,hbe,hcf⟩ := recover_indices hodd hcb hrs h₄ h₅
  subst d e f
  exact ⟨pair_rigid (hT.1 _ hB.1) hbc' hca h₃ h₁, rfl,rfl,rfl⟩

end Erdos688.Arc
end
