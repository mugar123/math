import Mathlib.FieldTheory.Finite.GaloisField
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

/-!
## Selección de parámetros para los bloques de B-303

Trabajamos con un cuerpo base de q elementos y una extensión de q^7 elementos.
No se presupone que los parámetros existan. La selección voraz descarta primero
las raíces de ecuaciones cuadráticas y después las relaciones bilineales.
-/

open Finset
noncomputable section

namespace Erdos688.Arc

variable (F : Type) {E : Type} [Field F] [Field E] [Algebra F E]

/-- Ausencia de una relación de grado a lo sumo dos. -/
def Regular (x : E) : Prop :=
  ∀ a b c : F, algebraMap F E a * x * x + algebraMap F E b * x + algebraMap F E c = 0 →
    a = 0 ∧ b = 0 ∧ c = 0

/-- Independencia lineal de los cuatro monomios 1, x, y, xy. -/
def Apart (x y : E) : Prop :=
  ∀ a b c d : F, algebraMap F E a * x * y + algebraMap F E b * x +
    algebraMap F E c * y + algebraMap F E d = 0 → a = 0 ∧ b = 0 ∧ c = 0 ∧ d = 0

def Suitable (T : Finset E) : Prop :=
  (∀ x ∈ T, Regular F x) ∧ (∀ x ∈ T, ∀ y ∈ T, x ≠ y → Apart F x y)

variable {F}

theorem Regular.linear {x : E} (hx : Regular F x) {a b : F}
    (h : algebraMap F E a * x + algebraMap F E b = 0) : a = 0 ∧ b = 0 :=
  (hx 0 a b (by simpa using h)).2

theorem Regular.add_ne {x : E} (hx : Regular F x) (t : F) :
    x + algebraMap F E t ≠ 0 := by
  intro h
  exact one_ne_zero (hx.linear (a := 1) (b := t) (by simpa using h)).1

theorem Apart.flip {x y : E} (h : Apart F x y) : Apart F y x := by
  intro a b c d he
  obtain ⟨ha, hc, hb, hd⟩ := h a c b d (by convert he using 1; ring)
  exact ⟨ha, hb, hc, hd⟩

theorem Apart.different {x y : E} (h : Apart F x y) : x ≠ y := by
  rintro rfl
  exact one_ne_zero (h 0 1 (-1) 0 (by simp)).2.1

private theorem three_roots {a b c x y z : E}
    (hx : a*x*x+b*x+c = 0) (hy : a*y*y+b*y+c = 0) (hz : a*z*z+b*z+c = 0)
    (hxy : x ≠ y) (hxz : x ≠ z) (hyz : y ≠ z) :
    a = 0 ∧ b = 0 ∧ c = 0 := by
  have h₁ : a*(x+y)+b = 0 := by
    apply (mul_eq_zero.mp (show (x-y)*(a*(x+y)+b) = 0 by linear_combination hx - hy)).resolve_left
    exact sub_ne_zero.mpr hxy
  have h₂ : a*(x+z)+b = 0 := by
    apply (mul_eq_zero.mp (show (x-z)*(a*(x+z)+b) = 0 by linear_combination hx - hz)).resolve_left
    exact sub_ne_zero.mpr hxz
  have ha := (mul_eq_zero.mp (show a*(y-z) = 0 by linear_combination h₁ - h₂)).resolve_right
    (sub_ne_zero.mpr hyz)
  have hb : b = 0 := by simpa [ha] using h₁
  exact ⟨ha, hb, by simpa [ha, hb] using hx⟩

variable [Fintype E]
open scoped Classical

private def badQuad (e : F × F × F) : Finset E :=
  univ.filter fun x => e ≠ (0,0,0) ∧
    algebraMap F E e.1*x*x + algebraMap F E e.2.1*x + algebraMap F E e.2.2 = 0

private theorem badQuad_card (e : F × F × F) : #(badQuad (E := E) e) ≤ 2 := by
  by_contra! h
  obtain ⟨x,y,z,hx,hy,hz,hxy,hxz,hyz⟩ := two_lt_card_iff.mp h
  obtain ⟨hne, hx'⟩ := (mem_filter.mp hx).2
  obtain ⟨ha,hb,hc⟩ := three_roots hx' (mem_filter.mp hy).2.2 (mem_filter.mp hz).2.2 hxy hxz hyz
  apply hne
  exact Prod.ext ((map_eq_zero_iff _ (algebraMap F E).injective).mp ha)
    (Prod.ext ((map_eq_zero_iff _ (algebraMap F E).injective).mp hb)
      ((map_eq_zero_iff _ (algebraMap F E).injective).mp hc))

private def badLin (x : E) (e : F × F × F × F) : Finset E :=
  univ.filter fun y => e ≠ (0,0,0,0) ∧
    algebraMap F E e.1*x*y + algebraMap F E e.2.1*x +
    algebraMap F E e.2.2.1*y + algebraMap F E e.2.2.2 = 0

private theorem badLin_card {x : E} (hx : Regular F x) (e : F × F × F × F) :
    #(badLin x e) ≤ 1 := by
  apply card_le_one.mpr
  intro y hy z hz
  obtain ⟨hne, hy'⟩ := (mem_filter.mp hy).2
  have hz' := (mem_filter.mp hz).2.2
  have h₀ : (algebraMap F E e.1 * x + algebraMap F E e.2.2.1) * (y-z) = 0 := by
    linear_combination hy' - hz'
  rcases mul_eq_zero.mp h₀ with he | he
  · obtain ⟨ha,hc⟩ := hx.linear he
    obtain ⟨hb,hd⟩ := hx.linear (a := e.2.1) (b := e.2.2.2) (by simpa [ha,hc] using hy')
    exact (hne (Prod.ext ha (Prod.ext hb (Prod.ext hc hd)))).elim
  · exact sub_eq_zero.mp he

variable [Fintype F]

private theorem budget {q m : ℕ} (hq : 3 ≤ q) (hm : m < q^3) :
    q^3*2 + m*q^4 < q^7 := by
  have h₁ : q^3*2 < q^4 := by
    rw [show (4 : ℕ) = 3+1 by rfl, pow_succ]
    exact Nat.mul_lt_mul_of_pos_left hq (by positivity)
  have h₂ : (m+1)*q^4 ≤ q^3*q^4 := Nat.mul_le_mul_right _ hm
  rw [← pow_add, show (3 : ℕ) + 4 = 7 by rfl] at h₂
  rw [add_mul, one_mul] at h₂
  omega

private theorem avoid {T : Finset E} {q : ℕ} (hT : Suitable F T)
    (hf : Fintype.card F = q) (he : Fintype.card E = q^7)
    (hq : 3 ≤ q) (ht : #T < q^3) :
    ∃ y : E, Regular F y ∧ ∀ x ∈ T, Apart F x y := by
  let A : Finset E := univ.biUnion (badQuad (F := F))
  let B : E → Finset E := fun x => univ.biUnion (badLin (F := F) x)
  have ha : #A ≤ q^3*2 := by
    refine card_biUnion_le.trans ((sum_le_card_nsmul _ _ 2 fun e _ => badQuad_card e).trans ?_)
    simp only [card_univ, Fintype.card_prod, hf, smul_eq_mul]
    exact le_of_eq (by ring)
  have hb : ∀ x ∈ T, #(B x) ≤ q^4 := by
    intro x hx
    refine card_biUnion_le.trans
      ((sum_le_card_nsmul _ _ 1 fun e _ => badLin_card (hT.1 x hx) e).trans ?_)
    simp only [card_univ, Fintype.card_prod, hf, smul_eq_mul]
    exact le_of_eq (by ring)
  have hc : #(T.biUnion B) ≤ #T*q^4 :=
    card_biUnion_le.trans (by simpa using sum_le_card_nsmul T (fun x => #(B x)) (q^4) hb)
  have hd : #(A ∪ T.biUnion B) < #(univ : Finset E) := by
    rw [card_univ, he]
    exact lt_of_le_of_lt ((card_union_le _ _).trans (Nat.add_le_add ha hc)) (budget hq ht)
  obtain ⟨y, _, hy⟩ := exists_mem_notMem_of_card_lt_card hd
  refine ⟨y, ?_, ?_⟩
  · intro a b c h
    by_contra hn
    apply hy
    refine mem_union.mpr (.inl (mem_biUnion.mpr ⟨(a,b,c), mem_univ _, ?_⟩))
    exact mem_filter.mpr ⟨mem_univ _, by simpa using hn, h⟩
  · intro x hx a b c d h
    by_contra hn
    apply hy
    refine mem_union.mpr (.inr (mem_biUnion.mpr ⟨x, hx, ?_⟩))
    refine mem_biUnion.mpr ⟨(a,b,c,d), mem_univ _, ?_⟩
    exact mem_filter.mpr ⟨mem_univ _, by simpa using hn, h⟩

/-- Selección íntegra, con todos los parámetros a la vez. -/
theorem exists_parameters (F E : Type) [Field F] [Field E] [Algebra F E]
    [Fintype F] [Fintype E] {q : ℕ} (hf : Fintype.card F = q)
    (he : Fintype.card E = q^7) (hq : 3 ≤ q) :
    ∃ T : Finset E, #T = q^3 ∧ Suitable F T := by
  suffices ∀ m : ℕ, m ≤ q^3 → ∃ T : Finset E, #T = m ∧ Suitable F T from this _ le_rfl
  intro m hm
  induction m with
  | zero => exact ⟨∅, card_empty, by simp [Suitable]⟩
  | succ m ih =>
    obtain ⟨T, ht, hT⟩ := ih (by omega)
    obtain ⟨y, hy, hall⟩ := avoid hT hf he hq (by omega)
    have hne : y ∉ T := fun h => (hall y h).different rfl
    refine ⟨insert y T, by rw [card_insert_of_notMem hne, ht], ?_, ?_⟩
    · intro x hx
      rcases mem_insert.mp hx with rfl | hx
      · exact hy
      · exact hT.1 x hx
    · intro x hx z hz hxz
      rcases mem_insert.mp hx with h₀ | h₁ <;> rcases mem_insert.mp hz with h₂ | h₃
      · exact (hxz (h₀.trans h₂.symm)).elim
      · exact h₀.symm ▸ (hall z h₃).flip
      · exact h₂.symm ▸ hall x h₁
      · exact hT.2 x h₁ z h₃ hxz

end Erdos688.Arc
end
