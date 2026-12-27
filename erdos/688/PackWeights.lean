import PackBase

/-!
# Fracciones asociadas a dos pares de primos

Cada tupla lleva dos pares disjuntos y dos pesos positivos acotados por U.
La fracción correspondiente tiene denominador reducido igual al producto
de los cuatro primos. Fijada la fracción y ambos pares, se recuperan los
dos pesos.
-/
namespace Erdos688.Pack
open Finset

abbrev Edge := ℕ × ℕ
abbrev Ticket := (Edge × Edge) × (ℕ × ℕ)
def side (e : Edge) := e.1*e.2
def num (z : Ticket) := z.2.1*side z.1.2 + z.2.2*side z.1.1
def den (z : Ticket) := side z.1.1*side z.1.2
def same (z t : Ticket) : Prop := num z*den t = num t*den z

def apart (Y : Finset Edge) := (Y ×ˢ Y).filter fun z => (side z.1).Coprime (side z.2)
def tickets (Y : Finset Edge) (U : ℕ) := apart Y ×ˢ (Icc 1 U ×ˢ Icc 1 U)

theorem mem_tickets {Y : Finset Edge} {U : ℕ} {z : Ticket} :
    z ∈ tickets Y U ↔ ((z.1.1 ∈ Y ∧ z.1.2 ∈ Y) ∧ (side z.1.1).Coprime (side z.1.2)) ∧
      (1 ≤ z.2.1 ∧ z.2.1 ≤ U) ∧ (1 ≤ z.2.2 ∧ z.2.2 ≤ U) := by
  simp only [tickets,apart,mem_product,mem_filter,mem_Icc]

theorem card_tickets (Y : Finset Edge) (U : ℕ) :
    (tickets Y U).card = (apart Y).card*U^2 := by
  simp [tickets,card_product,Nat.card_Icc,sq]

theorem ticket_mono {Y Z : Finset Edge} (h : Y ⊆ Z) (U : ℕ) : tickets Y U ⊆ tickets Z U := by
  intro z hz
  obtain ⟨⟨⟨ha,hb⟩,hd⟩,hw⟩ := mem_tickets.mp hz
  exact mem_tickets.mpr ⟨⟨⟨h ha,h hb⟩,hd⟩,hw⟩

theorem side_gt {X : Finset ℕ} {U : ℕ} {e : Edge} (hl : ∀ p ∈ X, U < p)
    (he : e ∈ edges X) : U < side e := by
  obtain ⟨⟨hp,hq⟩,_⟩ := mem_edges.mp he
  exact (hl _ hp).trans_le (Nat.le_mul_of_pos_right _ (Nat.zero_lt_of_lt (hl _ hq)))

theorem side_weight {X : Finset ℕ} {U a : ℕ} {e : Edge} (hp : ∀ p ∈ X, p.Prime)
    (hl : ∀ p ∈ X, U < p) (he : e ∈ edges X) (ha : 1 ≤ a ∧ a ≤ U) :
    (side e).Coprime a := by
  have hh (p) (h : p ∈ X) : p.Coprime a :=
    (hp p h).coprime_iff_not_dvd.mpr
      (fun hd => (not_le_of_gt (ha.2.trans_lt (hl p h))) (Nat.le_of_dvd ha.1 hd))
  obtain ⟨⟨hu,hv⟩,_⟩ := mem_edges.mp he
  exact (hh _ hu).mul_left (hh _ hv)

theorem reduced {X : Finset ℕ} {U : ℕ} {z : Ticket} (hp : ∀ p ∈ X, p.Prime)
    (hl : ∀ p ∈ X, U < p) (hz : z ∈ tickets (edges X) U) : (den z).Coprime (num z) := by
  obtain ⟨⟨⟨he,hf⟩,h⟩,ha,hb⟩ := mem_tickets.mp hz
  apply Nat.Coprime.mul_left
  · rw [num,Nat.coprime_add_mul_right_right]
    exact (side_weight hp hl he ha).mul_right h
  · rw [num,add_comm,Nat.coprime_add_mul_right_right]
    exact (side_weight hp hl hf hb).mul_right h.symm

theorem same_den {X : Finset ℕ} {U : ℕ} {z t : Ticket} (hp : ∀ p ∈ X, p.Prime)
    (hl : ∀ p ∈ X, U < p) (hz : z ∈ tickets (edges X) U)
    (ht : t ∈ tickets (edges X) U) (h : same z t) : den z = den t := by
  unfold same at h
  apply Nat.dvd_antisymm
  · exact (reduced hp hl hz).dvd_of_dvd_mul_left (h.symm ▸ dvd_mul_left _ _)
  · exact (reduced hp hl ht).dvd_of_dvd_mul_left (h ▸ dvd_mul_left _ _)

theorem ticket_unique {X : Finset ℕ} {U : ℕ} {z t : Ticket} (hl : ∀ p ∈ X, U < p)
    (hz : z ∈ tickets (edges X) U) (ht : t ∈ tickets (edges X) U)
    (heq : z.1 = t.1) (h : same z t) : z = t := by
  rcases z with ⟨⟨e,f⟩,a,b⟩
  rcases t with ⟨uv,c,d⟩
  change (e,f)=uv at heq
  subst uv
  obtain ⟨⟨⟨he,hf⟩,hco⟩,ha,hb⟩ := mem_tickets.mp hz
  obtain ⟨_,hc,hd⟩ := mem_tickets.mp ht
  have hE := side_gt hl he
  have hF := side_gt hl hf
  have h1 : a*side f+b*side e = c*side f+d*side e :=
    Nat.eq_of_mul_eq_mul_right (Nat.mul_pos (Nat.zero_lt_of_lt hE) (Nat.zero_lt_of_lt hF)) h
  have he' : b*side e ≡ d*side e [MOD side e] := by simp [Nat.ModEq]
  have h2 := Nat.ModEq.add_right_cancel he'
    (show a*side f+b*side e ≡ c*side f+d*side e [MOD side e] by rw [h1])
  have hac : a = c := (Nat.ModEq.cancel_right_of_coprime hco h2).eq_of_lt_of_lt
    (ha.2.trans_lt hE) (hc.2.trans_lt hE)
  subst c
  have hbd : b = d := Nat.eq_of_mul_eq_mul_right (Nat.zero_lt_of_lt hE) (Nat.add_left_cancel h1)
  subst d
  rfl

#print axioms reduced
#print axioms same_den
#print axioms ticket_unique
end Erdos688.Pack
