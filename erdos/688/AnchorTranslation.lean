import AnchorTriples

/-!
# Erdős 688 · Conservación de ternas bajo una traslación común

Versión entera de (9) en B-171, primero para una parte arbitraria
y luego para todas las ofertas de un mismo sistema de menús.
-/

namespace Erdos688.Anchor
open Finset Energy Ten

/-- Se usa el representante canónico de la clase trasladada. -/
def translate (a : ℕ → ℕ) (h p : ℕ) := (a p + h) % p

theorem incident_translate (P A : Finset ℕ) (a : ℕ → ℕ) (x h : ℕ) :
    incident (P ∩ A) (translate a h) (x+h) = incident P a x ∩ A := by
  ext p
  simp only [incident, mem_filter, mem_inter, translate, Nat.mod_mod]
  constructor
  · rintro ⟨⟨hp,ha⟩,he⟩
    exact ⟨⟨hp,Nat.ModEq.add_right_cancel' h he⟩,ha⟩
  · rintro ⟨⟨hp,he⟩,ha⟩
    exact ⟨⟨hp,ha⟩,Nat.ModEq.add_right h he⟩

/-- Recuento local exacto, incluso si al eliminar el mínimo quedan tres aciertos. -/
theorem retained_card {P : Finset ℕ} {a : ℕ → ℕ} {x p : ℕ}
    (hp : p ∈ incident P a x) (hl : ∀ q ∈ incident P a x, p ≤ q)
    (A : Finset ℕ) (h : ℕ) :
    ((triples (incident P a x)).filter fun T => T ⊆ A).card =
      if p ∈ A then B (degree (P ∩ A) (translate a h) (x+h)) else 0 := by
  rw [triples_filter hp hl]
  by_cases ha : p ∈ A
  · rw [ite_eq_left ha, ite_eq_left ha, card_triples]
    exact congrArg (fun S : Finset ℕ => B S.card) (incident_translate P A a x h).symm
  · rw [ite_eq_right ha, ite_eq_right ha, card_empty]

/-- Todas las ternas retenidas aparecen en el nuevo intervalo.
Se recorta una sola vez para todos los desplazamientos hasta H. -/
theorem surviving_edges {n H h : ℕ} (hh : h ≤ H) (P A : Finset ℕ) (a : ℕ → ℕ) :
    ((edges (n-H) P a).filter fun T => T ⊆ A) ⊆
      edges n (P ∩ A) (translate a h) := by
  intro T ht
  obtain ⟨ht',hA⟩ := mem_filter.mp ht
  obtain ⟨x,hx,hu⟩ := mem_biUnion.mp ht'
  obtain ⟨hx₁,hx₂⟩ := mem_Icc.mp hx
  refine mem_biUnion.mpr ⟨x+h,mem_Icc.mpr (by omega),?_⟩
  rw [incident_translate]
  obtain ⟨hs,hc,p,hp,hl⟩ := mem_triples.mp hu
  exact mem_triples.mpr ⟨subset_inter hs hA,hc,p,hp,fun q hq => hl q (mem_inter.mp hq).1⟩

/-- Cota global para cualquier A, incluso si contiene elementos ajenos a P.
La unicidad de la posición se necesita para extraer la cantidad inicial exacta. -/
theorem translation {n H h : ℕ} (hh : h ≤ H) (P A : Finset ℕ) (a : ℕ → ℕ) :
    ((edges (n-H) P a).filter fun T => T ⊆ A).card ≤
      ∑ x ∈ Icc 1 n, B (degree A (translate a h) x) := by
  refine (card_le_card (surviving_edges (n:=n) hh P A a)).trans
    ((edges_card_le ..).trans ?_)
  exact sum_le_sum fun x _ => B_mono (Sync.degree_mono inter_subset_right (translate a h) x)

/-- Primos con oferta compatible en el desplazamiento h. -/
def accepted (P : Finset ℕ) (a : ℕ → ℕ) (M : ℕ → Finset ℕ) (h : ℕ) :=
  P.filter fun p => (a p + h) % p ∈ M p

def success (a : ℕ → ℕ) (M : ℕ → Finset ℕ) (h p : ℕ) : ℕ :=
  if (a p + h) % p ∈ M p then 1 else 0

theorem mem_accepted {P : Finset ℕ} {a : ℕ → ℕ} {M : ℕ → Finset ℕ} {h p : ℕ} :
    p ∈ accepted P a M h ↔ p ∈ P ∧ translate a h p ∈ M p := mem_filter

/-- El producto de los tres indicadores exige exactamente los tres éxitos. -/
theorem count_success (L : ℕ) (P : Finset ℕ) (a : ℕ → ℕ) (M : ℕ → Finset ℕ) (h : ℕ) :
    (∑ T ∈ edges L P a, ∏ p ∈ T, success a M h p) =
      ((edges L P a).filter fun T => T ⊆ accepted P a M h).card := by
  rw [card_filter]
  refine sum_congr rfl fun T ht => ?_
  obtain ⟨x,_,hu⟩ := mem_biUnion.mp ht
  have hs := (mem_triples.mp hu).1
  have he : (∀ p ∈ T, (a p + h) % p ∈ M p) ↔ T ⊆ accepted P a M h := by
    constructor
    · exact fun f p hp => mem_accepted.mpr ⟨(mem_filter.mp (hs hp)).1,f p hp⟩
    · exact fun f p hp => (mem_accepted.mp (f hp)).2
  simp only [success, prod_boole, he]

/-- Fórmula (9) sin normalizar, para menús fijos arbitrarios. -/
theorem menu_translation {n H h : ℕ} (hh : h < H) (P : Finset ℕ) (a : ℕ → ℕ)
    (M : ℕ → Finset ℕ) :
    (∑ T ∈ edges (n-H) P a, ∏ p ∈ T, success a M h p) ≤
      ∑ x ∈ Icc 1 n, B (degree (accepted P a M h) (translate a h) x) := by
  rw [count_success]
  exact translation hh.le P (accepted P a M h) a

/-- La misma colección de ternas sirve al sumar sobre todos los h de [0,H). -/
theorem sum_translations (n H : ℕ) (P : Finset ℕ) (a : ℕ → ℕ) (M : ℕ → Finset ℕ) :
    (∑ T ∈ edges (n-H) P a, ∑ h ∈ range H, ∏ p ∈ T, success a M h p) ≤
      ∑ h ∈ range H, ∑ x ∈ Icc 1 n, B (degree (accepted P a M h) (translate a h) x) := by
  rw [sum_comm]
  exact sum_le_sum fun h hh => menu_translation (mem_range.mp hh) P a M

#print axioms incident_translate
#print axioms retained_card
#print axioms surviving_edges
#print axioms translation
#print axioms mem_accepted
#print axioms count_success
#print axioms menu_translation
#print axioms sum_translations

end Erdos688.Anchor
