import ArcRigidity

/-!
## La tabla, sus parejas y sus ternas

Una posición tiene un bloque y dos coordenadas del cuerpo base.
Los recuentos se hacen en la tabla antes de añadir las posiciones vacías.
-/

open Finset
open scoped Classical
noncomputable section
namespace Erdos688.Arc
variable {F E : Type} [Field F] [Field E] [Algebra F E]

abbrev Site (F E : Type) := Block E × (F × F)

def Hit (K : Finset F) (z : Site F E) (i : E) : Prop :=
  ∃ t ∈ K, label z.1 t = i ∧ z.2.2 = t*z.2.1

def center (F : Type) [Field F] (B : Block E) : Site F E := (B,0,0)

/-- Dos etiquetas distintas obligan a estar en el origen del plano. -/
theorem hit_center {K : Finset F} {i j : E} (hij : i ≠ j)
    {z : Site F E} (hi : Hit K z i) (hj : Hit K z j) : z.2 = (0,0) := by
  obtain ⟨a,_,ha,h₁⟩ := hi
  obtain ⟨b,_,hb,h₂⟩ := hj
  have hab : a ≠ b := by rintro rfl; exact hij (ha.symm.trans hb)
  have he : (a-b)*z.2.1 = 0 := by rw [sub_mul, ← h₁, ← h₂, sub_self]
  have hx := (mul_eq_zero.mp he).resolve_left (sub_ne_zero.mpr hab)
  exact Prod.ext hx (by simp [h₁,hx])

theorem triple_same {K : Finset F} {T : Finset E} {i j l : E} {z z' : Site F E}
    (hodd : (2 : F) ≠ 0) (hT : Suitable F T) (hz : Valid T z.1) (hz' : Valid T z'.1)
    (hij : i ≠ j) (hil : i ≠ l) (hjl : j ≠ l)
    (hi : Hit K z i) (hj : Hit K z j) (hl : Hit K z l)
    (hi' : Hit K z' i) (hj' : Hit K z' j) (hl' : Hit K z' l) : z = z' := by
  refine Prod.ext ?_ ((hit_center hij hi hj).trans (hit_center hij hi' hj').symm)
  obtain ⟨a,_,ha,_⟩ := hi
  obtain ⟨b,_,hb,_⟩ := hj
  obtain ⟨c,_,hc,_⟩ := hl
  obtain ⟨d,_,hd,_⟩ := hi'
  obtain ⟨e,_,he,_⟩ := hj'
  obtain ⟨f,_,hf,_⟩ := hl'
  exact (triple_rigid hodd hT hz hz' (ha.trans hd.symm) (hb.trans he.symm)
    (hc.trans hf.symm) (by rwa [ha,hb]) (by rwa [ha,hc]) (by rwa [hb,hc])).1

/-- El único bloque de dos índices dados con las etiquetas prescritas. -/
def through (i j x : E) (a b : F) : Block E :=
  let v := (j-i) / (curve x b - curve x a)
  (x,v,i-v*curve x a)

theorem through_ok {x i j : E} {a b : F} (hx : Regular F x) (hij : i ≠ j)
    (hab : a ≠ b) : (through i j x a b).2.1 ≠ 0 ∧
      label (through i j x a b) a = i ∧ label (through i j x a b) b = j := by
  let v := (j-i) / (curve x b - curve x a)
  have hv := sub_ne_zero.mpr ((curve_inj hx).ne hab.symm)
  have he : v * (curve x b - curve x a) = j-i := div_mul_cancel₀ _ hv
  refine ⟨div_ne_zero (sub_ne_zero.mpr hij.symm) hv, ?_, ?_⟩
  · exact sub_add_cancel i (v*curve x a)
  · change i - v*curve x a + v*curve x b = j
    linear_combination he

variable [Fintype F] [Fintype E]

def blocks (T : Finset E) : Finset (Block E) := T ×ˢ ((univ.erase 0) ×ˢ univ)

def sites (F : Type) [Field F] [Fintype F] (T : Finset E) : Finset (Site F E) :=
  blocks T ×ˢ univ

omit [Algebra F E] in
theorem mem_sites {T : Finset E} {z : Site F E} : z ∈ sites F T ↔ Valid T z.1 := by
  simp [sites,blocks,Valid]

def singles (K : Finset F) (T : Finset E) (i : E) :=
  (sites F T).filter fun z => Hit K z i

def pairs (K : Finset F) (T : Finset E) (i j : E) :=
  (sites F T).filter fun z => Hit K z i ∧ Hit K z j

def triples (K : Finset F) (T : Finset E) (i j l : E) :=
  (sites F T).filter fun z => Hit K z i ∧ Hit K z j ∧ Hit K z l

theorem triples_card (K : Finset F) {T : Finset E} (hT : Suitable F T)
    (hodd : (2 : F) ≠ 0) {i j l : E} (hij : i ≠ j) (hil : i ≠ l) (hjl : j ≠ l) :
    #(triples K T i j l) ≤ 1 := by
  rw [card_le_one]
  intro z hz z' hz'
  obtain ⟨h,hi,hj,hl⟩ := mem_filter.mp hz
  obtain ⟨h',hi',hj',hl'⟩ := mem_filter.mp hz'
  exact triple_same hodd hT (mem_sites.mp h) (mem_sites.mp h') hij hil hjl hi hj hl hi' hj' hl'

/-- Las parejas se cuentan sobre todas las posiciones de la misma tabla. -/
theorem pairs_card (K : Finset F) {T : Finset E} (hT : Suitable F T)
    {i j : E} (hij : i ≠ j) : #(pairs K T i j) = #T * (#K * (#K - 1)) := by
  let g : E × F × F → Site F E := fun u => center F (through i j u.1 u.2.1 u.2.2)
  have he : ∀ u ∈ T ×ˢ K.offDiag,
      Valid T (g u).1 ∧ label (g u).1 u.2.1 = i ∧ label (g u).1 u.2.2 = j := by
    intro u hu
    obtain ⟨hu₁,hu₂⟩ := mem_product.mp hu
    obtain ⟨_,_,hab⟩ := mem_offDiag.mp hu₂
    obtain ⟨hv,ha,hb⟩ := through_ok (hT.1 _ hu₁) hij hab
    exact ⟨⟨hu₁,hv⟩,ha,hb⟩
  have hc : #(T ×ˢ K.offDiag) = #T * (#K * (#K - 1)) := by
    rw [card_product, offDiag_card, Nat.mul_sub_one]
  rw [← hc]
  symm
  apply card_bij (fun u _ => g u)
  · intro u hu
    obtain ⟨hv,ha,hb⟩ := he u hu
    obtain ⟨h₁,h₂,_⟩ := mem_offDiag.mp (mem_product.mp hu).2
    exact mem_filter.mpr ⟨mem_sites.mpr hv, ⟨_,h₁,ha,by simp [g,center]⟩,
      ⟨_,h₂,hb,by simp [g,center]⟩⟩
  · intro u hu v hv heq
    change g u = g v at heq
    obtain ⟨_,ha,hb⟩ := he u hu
    obtain ⟨hv',hc',hd⟩ := he v hv
    have h₀ : u.1 = v.1 := congrArg (fun z : Site F E => z.1.1) heq
    rw [heq] at ha hb
    exact Prod.ext h₀ (Prod.ext (label_inj hT hv' (ha.trans hc'.symm))
      (label_inj hT hv' (hb.trans hd.symm)))
  · intro z hz
    obtain ⟨hz',hi,hj⟩ := mem_filter.mp hz
    have h₀ := hit_center hij hi hj
    obtain ⟨a,ha,hai,_⟩ := hi
    obtain ⟨b,hb,hbj,_⟩ := hj
    have hab : a ≠ b := by rintro rfl; exact hij (hai.symm.trans hbj)
    have hx := (mem_sites.mp hz').1
    have hm : (z.1.1,a,b) ∈ T ×ˢ K.offDiag :=
      mem_product.mpr ⟨hx,mem_offDiag.mpr ⟨ha,hb,hab⟩⟩
    obtain ⟨_,h₁,h₂⟩ := he _ hm
    exact ⟨_,hm,Prod.ext (pair_rigid (hT.1 _ hx) rfl hab
      (h₁.trans hai.symm) (h₂.trans hbj.symm)) h₀.symm⟩

/-- Para una etiqueta elegimos el parámetro, la escala, el índice y la abscisa. -/
def through_one (i : E) (u : E × E × F × F) : Site F E :=
  ((u.1,u.2.1,i-u.2.1*curve u.1 u.2.2.1), u.2.2.2, u.2.2.1*u.2.2.2)

omit [Fintype F] [Fintype E] in
theorem through_one_label (i : E) (u : E × E × F × F) :
    label (through_one i u).1 u.2.2.1 = i := sub_add_cancel _ _

theorem singles_card (K : Finset F) {T : Finset E} (hT : Suitable F T) (i : E) :
    #(singles K T i) = #T * ((Fintype.card E - 1) * (#K * Fintype.card F)) := by
  let L : Finset (E × E × F × F) := T ×ˢ ((univ.erase 0) ×ˢ (K ×ˢ univ))
  have hl : #L = #T * ((Fintype.card E - 1) * (#K * Fintype.card F)) := by
    simp [L, card_erase_of_mem]
  have hv : ∀ u ∈ L, Valid T (through_one i u).1 ∧ u.2.2.1 ∈ K := by
    intro u hu
    simp [L] at hu
    exact ⟨⟨hu.1,hu.2.1⟩,hu.2.2⟩
  rw [← hl]
  symm
  apply card_bij (fun u _ => through_one i u)
  · intro u hu
    obtain ⟨h₁,h₂⟩ := hv u hu
    exact mem_filter.mpr ⟨mem_sites.mpr h₁,_,h₂,through_one_label i u,rfl⟩
  · intro u hu v hV he
    change through_one i u = through_one i v at he
    have h := through_one_label i u
    rw [he] at h
    have ht := label_inj hT (hv v hV).1 (h.trans (through_one_label i v).symm)
    exact Prod.ext (congrArg (fun z : Site F E => z.1.1) he)
      (Prod.ext (congrArg (fun z : Site F E => z.1.2.1) he)
        (Prod.ext ht (congrArg (fun z : Site F E => z.2.1) he)))
  · intro z hz
    obtain ⟨hm,t,ht,he,hs⟩ := mem_filter.mp hz
    obtain ⟨hx,hb⟩ := mem_sites.mp hm
    refine ⟨(z.1.1,z.1.2.1,t,z.2.1), by simp [L,hx,hb,ht], ?_⟩
    refine Prod.ext (Prod.ext rfl (Prod.ext rfl ?_)) (Prod.ext rfl hs.symm)
    change i - z.1.2.1*curve z.1.1 t = z.1.2.2
    rw [← he]
    exact add_sub_cancel_right _ _

def degree (K : Finset F) (z : Site F E) : ℕ := #(univ.filter fun i => Hit K z i)

omit [Fintype F] in
theorem degree_center (K : Finset F) {T : Finset E} (hT : Suitable F T)
    {B : Block E} (hb : Valid T B) : degree K (center F B) = #K := by
  have he : (univ.filter fun i => Hit K (center F B) i) = K.image (label B) := by
    ext i
    simp [Hit,center]
  rw [degree, he, card_image_of_injective K (label_inj hT hb)]

omit [Fintype F] in
theorem degree_other (K : Finset F) {z : Site F E} (hz : z.2 ≠ (0,0)) :
    degree K z ≤ 1 := by
  apply card_le_one.mpr
  intro i hi j hj
  by_contra hn
  exact hz (hit_center hn (mem_filter.mp hi).2 (mem_filter.mp hj).2)

end Erdos688.Arc
end
