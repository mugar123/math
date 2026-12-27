import Steps
import ChainCount

/-!
# Positive steps of three-term progressions

The projection argument of Katz and Tao, arXiv:math/9906097, Section 3.
We select a single progression per step. Equal differences are expressed by
cross addition in ℕ, so no truncation of negative differences is involved.
-/
namespace Erdos688.AP
open Finset

private abbrev Edge := ℕ × ℕ
private abbrev Fork := Edge × Edge
private abbrev Walk := (Fork × Fork) × (Fork × Fork)

private def verts (E : Finset Edge) := joined E E Prod.fst Prod.fst

private def sumMap (v : Fork) := (v.1.1 + v.1.2, v.2.1 + v.2.2)
private def endMap (v : Fork) := (v.1.2, v.2.2)
private def mixMap (v : Fork) := (v.1.1 + v.1.2, v.2.2)

private def walks (E : Finset Edge) := chains (verts E) sumMap endMap mixMap

private def project (w : Walk) : Fork × ℕ × ℕ := (w.1.2, w.2.1.1.1, w.2.2.1.2)

private theorem mem_walk {E : Finset Edge} {v₁ v₀ v₂ v₃ : Fork} :
    ((v₁,v₀),(v₂,v₃)) ∈ walks E ↔
      v₁ ∈ verts E ∧ v₀ ∈ verts E ∧ v₂ ∈ verts E ∧ v₃ ∈ verts E ∧
      sumMap v₁ = sumMap v₀ ∧ endMap v₁ = endMap v₂ ∧ mixMap v₂ = mixMap v₃ := by
  simp only [walks, chains, mem_joined]
  tauto

/-- The second coordinate equality for the middle map is b′₁ = b′₂
(correcting the last equality of (15) in the paper). -/
private theorem project_inj {E : Finset Edge}
    (hd : ∀ x ∈ E, ∀ y ∈ E, x.1 + y.2 = y.1 + x.2 → x = y) :
    Set.InjOn project (walks E : Set Walk) := by
  rintro ⟨⟨u₁,u₀⟩,u₂,u₃⟩ hu ⟨⟨v₁,v₀⟩,v₂,v₃⟩ hv he
  obtain ⟨u₁e,u₀e,u₂e,u₃e,us,ue,um⟩ := mem_walk.mp hu
  obtain ⟨v₁e,v₀e,v₂e,v₃e,vs,ve,vm⟩ := mem_walk.mp hv
  simp only [project, Prod.mk.injEq] at he
  obtain ⟨rfl,ha,hb⟩ := he
  simp only [sumMap, endMap, mixMap, Prod.mk.injEq] at us ue um vs ve vm
  have eqA {v : Fork} (he : v ∈ verts E) : v.1.1 = v.2.1 := (mem_joined.mp he).2
  have h₁ := eqA u₁e
  have h₂ := eqA u₂e
  have h₃ := eqA u₃e
  have g₁ := eqA v₁e
  have g₂ := eqA v₂e
  have g₃ := eqA v₃e
  have hlast := hd u₃.2 (mem_joined.mp u₃e).1.2 v₃.2 (mem_joined.mp v₃e).1.2 (by omega)
  have heq := congrArg Prod.fst hlast
  change u₃.2.1 = v₃.2.1 at heq
  have heq₂ : u₃.2.2 = v₃.2.2 := congrArg Prod.snd hlast
  simp only [Prod.ext_iff]
  repeat' first | constructor | omega

private theorem walks_upper {E : Finset Edge} {A : Finset ℕ}
    (he : ∀ e ∈ E, e.1 ∈ A ∧ e.2 ∈ A)
    (hd : ∀ x ∈ E, ∀ y ∈ E, x.1 + y.2 = y.1 + x.2 → x = y) :
    (walks E).card ≤ (verts E).card * (A.card * A.card) := by
  rw [← card_product, ← card_product]
  refine card_le_card_of_injOn project ?_ (project_inj hd)
  rintro ⟨⟨v₁,v₀⟩,v₂,v₃⟩ hv
  obtain ⟨_,h₀,h₂,h₃,_⟩ := mem_walk.mp hv
  exact mem_product.mpr ⟨h₀, mem_product.mpr ⟨(he _ (mem_joined.mp h₂).1.1).1,
    (he _ (mem_joined.mp h₃).1.1).2⟩⟩

private theorem walks_lower {E : Finset Edge} {A C : Finset ℕ}
    (he : ∀ e ∈ E, e.1 ∈ A ∧ e.2 ∈ A)
    (hs : ∀ e ∈ E, e.1 + e.2 ∈ C) :
    (verts E).card ^ 4 ≤ ((A.card * A.card) * (walks E).card) *
      ((C.card * C.card) * (C.card * A.card)) := by
  have h₁ : ∀ v ∈ verts E, sumMap v ∈ C ×ˢ C := by
    intro v hv
    exact mem_product.mpr ⟨hs _ (mem_joined.mp hv).1.1, hs _ (mem_joined.mp hv).1.2⟩
  have h₂ : ∀ v ∈ verts E, endMap v ∈ A ×ˢ A := by
    intro v hv
    exact mem_product.mpr ⟨(he _ (mem_joined.mp hv).1.1).2, (he _ (mem_joined.mp hv).1.2).2⟩
  have h₃ : ∀ v ∈ verts E, mixMap v ∈ C ×ˢ A := by
    intro v hv
    exact mem_product.mpr ⟨hs _ (mem_joined.mp hv).1.1, (he _ (mem_joined.mp hv).1.2).2⟩
  simpa only [card_product, walks] using chain_lower h₁ h₂ h₃

/-- The arithmetic projection estimate for edges with distinct differences. -/
theorem projection_edges (E : Finset (ℕ × ℕ)) (A C : Finset ℕ)
    (he : ∀ e ∈ E, e.1 ∈ A ∧ e.2 ∈ A)
    (hs : ∀ e ∈ E, e.1 + e.2 ∈ C)
    (hd : ∀ x ∈ E, ∀ y ∈ E, x.1 + y.2 = y.1 + x.2 → x = y) :
    E.card ^ 6 ≤ A.card ^ 8 * C.card ^ 3 := by
  have hv : (verts E).card ^ 3 ≤ A.card ^ 5 * C.card ^ 3 := by
    by_cases hz : (verts E).card = 0
    · simp [hz]
    apply Nat.le_of_mul_le_mul_left _ (Nat.pos_of_ne_zero hz)
    calc
      _ = (verts E).card ^ 4 := by ring
      _ ≤ _ := walks_lower he hs
      _ ≤ ((A.card * A.card) * ((verts E).card * (A.card * A.card))) *
          ((C.card * C.card) * (C.card * A.card)) :=
        Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ (walks_upper he hd))
      _ = _ := by ring
  have h₀ : ∀ e ∈ E, e.1 ∈ A := fun e he' => (he e he').1
  calc
    _ = (E.card ^ 2) ^ 3 := by ring
    _ ≤ (A.card * (verts E).card) ^ 3 := Nat.pow_le_pow_left (joined_lower h₀) 3
    _ = A.card ^ 3 * (verts E).card ^ 3 := mul_pow _ _ _
    _ ≤ A.card ^ 3 * (A.card ^ 5 * C.card ^ 3) := Nat.mul_le_mul_left _ hv
    _ = _ := by ring

/-- Select one pair of endpoints per positive step, retaining the midpoint constraint. -/
theorem projection_exact (A : Finset ℕ) : (steps A).card ^ 6 ≤ A.card ^ 11 := by
  have choose_start : ∀ d : ℕ, ∃ t, d ∈ steps A → t ∈ A ∧ t+d ∈ A ∧ t+2*d ∈ A := by
    intro d
    by_cases hd : d ∈ steps A
    · obtain ⟨x,hx⟩ := ((mem_steps A d).mp hd).2
      exact ⟨x, fun _ => hx⟩
    · exact ⟨0, fun h => (hd h).elim⟩
  let x := fun d => Classical.choose (choose_start d)
  have hx (d : ℕ) (hd : d ∈ steps A) : x d ∈ A ∧ x d+d ∈ A ∧ x d+2*d ∈ A :=
    Classical.choose_spec (choose_start d) hd
  let p := fun d => (x d, x d+2*d)
  let E := (steps A).image p
  let C := A.image (fun m => 2*m)
  have hc : E.card = (steps A).card := by
    refine card_image_of_injOn ?_
    intro d _ e _ h
    simp only [p, Prod.mk.injEq] at h
    omega
  have he : ∀ e ∈ E, e.1 ∈ A ∧ e.2 ∈ A := by
    intro e h
    obtain ⟨d,hd,rfl⟩ := mem_image.mp h
    exact ⟨(hx d hd).1, (hx d hd).2.2⟩
  have hs : ∀ e ∈ E, e.1 + e.2 ∈ C := by
    intro e h
    obtain ⟨d,hd,rfl⟩ := mem_image.mp h
    exact mem_image.mpr ⟨x d+d, (hx d hd).2.1, by dsimp [p]; ring⟩
  have hdiff : ∀ s ∈ E, ∀ t ∈ E, s.1 + t.2 = t.1 + s.2 → s = t := by
    intro s h t h'
    obtain ⟨d,_,rfl⟩ := mem_image.mp h
    obtain ⟨e,_,rfl⟩ := mem_image.mp h'
    intro heq
    dsimp [p] at heq
    exact congrArg p (by omega)
  rw [← hc]
  calc
    _ ≤ _ := projection_edges E A C he hs hdiff
    _ ≤ A.card ^ 8 * A.card ^ 3 := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left card_image_le 3)
    _ = _ := by ring

theorem projection : ∃ C : ℕ, ∀ A : Finset ℕ, (steps A).card ^ 6 ≤ C * A.card ^ 11 :=
  ⟨1, fun A => by simpa using projection_exact A⟩

#print axioms projection_edges
#print axioms projection_exact
#print axioms projection
end Erdos688.AP
