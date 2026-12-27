import CenterConstruction

/-!
# Un cambio de régimen en 71 posiciones

Para cada primo 2 < p ≤ 71 se permite una clase. Las clases hasta
un corte z deben pasar por 36. La cobertura es posible hasta z = 28
e imposible desde z = 29. No se presupone que los primos libres
permanezcan cerca de la clase del centro.
-/

namespace Erdos688.Center
open Finset

def eligible (n y : ℕ) := (Ioc y n).filter Nat.Prime

def FixedThrough (n b y z : ℕ) : Prop :=
  ∃ a : ℕ → ℕ, ∀ m ∈ Icc 1 n, ∃ p ∈ eligible n y,
    (if p ≤ z then b else a p) % p = m % p

def example71 (p : ℕ) : ℕ := match p with
  | 29 => 38
  | 31 => 35
  | 37 => 28
  | 41 => 20
  | 43 => 32
  | 47 => 5
  | 53 => 34
  | 59 => 37
  | 61 => 7
  | 67 => 40
  | 71 => 44
  | _ => 36

def obstruction71 : Finset ℕ := {4,20,28,32,34,35,37,38,40,44,52,68}

def allowance71 (p : ℕ) := if p ≤ 29 then 0 else if p = 31 then 2 else 1

set_option maxRecDepth 8192 in
set_option maxHeartbeats 1000000 in
theorem realize71 :
    ∀ m ∈ Icc 1 71, ∃ p ∈ eligible 71 2, example71 p % p = m % p := by
  decide +kernel

set_option maxRecDepth 8192 in
set_option maxHeartbeats 1500000 in
theorem cap71 :
    ∀ p ∈ eligible 71 2, ∀ r ∈ range p,
      (obstruction71.filter fun m =>
        (if p ≤ 29 then 36 else r) % p = m % p).card ≤ allowance71 p := by
  decide +kernel

theorem impossible71 : ¬FixedThrough 71 36 2 29 := by
  rintro ⟨a,ha⟩
  let row := fun p => obstruction71.filter fun m =>
    (if p ≤ 29 then 36 else a p) % p = m % p
  have hs : obstruction71 ⊆ Icc 1 71 := by decide +kernel
  have hsub : obstruction71 ⊆ (eligible 71 2).biUnion row := by
    intro m hm
    obtain ⟨p,hp,he⟩ := ha m (hs hm)
    exact mem_biUnion.mpr ⟨p,hp,mem_filter.mpr ⟨hm,he⟩⟩
  have hu (p : ℕ) (hp : p ∈ eligible 71 2) : (row p).card ≤ allowance71 p := by
    have hc := cap71 p hp (a p % p) (mem_range.mpr (Nat.mod_lt _ (mem_filter.mp hp).2.pos))
    by_cases h : p ≤ 29 <;> simpa [row,h] using hc
  have h := (card_le_card hsub).trans (card_biUnion_le.trans (sum_le_sum hu))
  have hl : obstruction71.card = 12 := by decide +kernel
  have hb : ∑ p ∈ eligible 71 2, allowance71 p = 11 := by decide +kernel
  omega

theorem fixed71_iff (z : ℕ) : FixedThrough 71 36 2 z ↔ z < 29 := by
  constructor
  · intro h
    by_contra! hz
    obtain ⟨a,ha⟩ := h
    apply impossible71
    refine ⟨fun p => if p ≤ z then 36 else a p,?_⟩
    intro m hm
    obtain ⟨p,hp,he⟩ := ha m hm
    refine ⟨p,hp,?_⟩
    by_cases h' : p ≤ 29
    · rw [ite_eq_left h']
      rwa [ite_eq_left (h'.trans hz)] at he
    rwa [ite_eq_right h']
  intro hz
  refine ⟨example71,?_⟩
  intro m hm
  obtain ⟨p,hp,he⟩ := realize71 m hm
  refine ⟨p,hp,?_⟩
  by_cases h : p ≤ z
  · have hh : ∀ q ∈ range 29, example71 q = 36 := by decide +kernel
    rwa [ite_eq_left h,← hh p (mem_range.mpr (h.trans_lt hz))]
  rwa [ite_eq_right h]

theorem cover71 : Erdos688Prop 71 (1/5) := by
  refine ⟨example71,?_⟩
  intro m hl hu
  obtain ⟨p,hp,he⟩ := realize71 m (mem_Icc.mpr ⟨hl,hu⟩)
  obtain ⟨h,hh⟩ := mem_filter.mp hp
  obtain ⟨hlo,hup⟩ := mem_Ioc.mp h
  have hc := (reciprocal_cut_iff 71 p (show 1 ≤ 5 by decide)).mpr
    (lt_of_lt_of_le (by decide : 71 < 3^5) (Nat.pow_le_pow_left hlo 5))
  exact ⟨p,hh,by norm_num at hc ⊢; exact hc,hup,he⟩

#print axioms realize71
#print axioms cap71
#print axioms impossible71
#print axioms fixed71_iff
#print axioms cover71
end Erdos688.Center
