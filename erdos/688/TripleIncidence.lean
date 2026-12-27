import SmallWindow

/-!
# Energía de ternas de una familia de clases

Una terna m,x,y con m+y=2x y m en la clase de a(p) fuerza
2x ≡ a(p)+y. Cauchy por residuos y la unicidad del módulo de cada
par distinto de puntos acotan el número de ternas ponderadas.
-/
namespace Erdos688.AP
open Finset Energy

def extensions (A : Finset ℕ) (m : ℕ) :=
  (A ×ˢ A).filter fun z => m + z.2 = 2*z.1

private def collisions (A : Finset ℕ) (f g : ℕ → ℕ) :=
  (A ×ˢ A).filter fun z => f z.1 = g z.2

private theorem collision_count (A : Finset ℕ) (f g : ℕ → ℕ) (p : ℕ)
    (hf : ∀ i, f i < p) :
    (collisions A f g).card = ∑ r ∈ range p,
      (A.filter fun i => f i = r).card * (A.filter fun j => g j = r).card := by
  let C := collisions A f g
  have he : ∑ r ∈ range p, (C.filter fun z => f z.1 = r).card = C.card := by
    rw [sum_card_fiberwise_eq_card_filter, filter_true_of_mem]
    exact fun _ _ => mem_range.mpr (hf _)
  change C.card = _
  rw [← he]
  refine sum_congr rfl fun r _ => ?_
  rw [← card_product]
  congr 1
  ext ⟨i,j⟩
  simp only [C, collisions, mem_filter, mem_product]
  grind

private theorem cross_le (A : Finset ℕ) (p a : ℕ) (hp : 0 < p) (ho : Nat.Coprime 2 p) :
    (collisions A (fun x => 2*x%p) (fun y => (a+y)%p)).card ≤
      (collisions A (fun x => x%p) (fun y => y%p)).card := by
  let f := fun x => 2*x%p
  let g := fun y => (a+y)%p
  let r := fun x => x%p
  have hf : collisions A f f ⊆ collisions A r r := by
    intro z hz
    obtain ⟨h,he⟩ := mem_filter.mp hz
    exact mem_filter.mpr ⟨h,Nat.ModEq.cancel_left_of_coprime ho.symm he⟩
  have hg : collisions A g g ⊆ collisions A r r := by
    intro z hz
    obtain ⟨h,he⟩ := mem_filter.mp hz
    exact mem_filter.mpr ⟨h,Nat.ModEq.add_left_cancel (Nat.ModEq.refl a) he⟩
  have he : 2*(collisions A f g).card ≤ (collisions A f f).card + (collisions A g g).card := by
    have hu : ∀ i, f i < p := fun _ => Nat.mod_lt _ hp
    have hv : ∀ i, g i < p := fun _ => Nat.mod_lt _ hp
    rw [collision_count A f g p hu, collision_count A f f p hu, collision_count A g g p hv,
      mul_sum, ← sum_add_distrib]
    apply sum_le_sum
    intro i _
    have h (x y : ℕ) : 2*(x*y) ≤ x*x+y*y := by nlinarith [sq_nonneg ((x:ℤ)-y)]
    exact h _ _
  change (collisions A f g).card ≤ (collisions A r r).card
  have := card_le_card hf
  have := card_le_card hg
  omega

private theorem single_modulus (A : Finset ℕ) (p a : ℕ) (hp : 0 < p)
    (ho : Nat.Coprime 2 p) :
    (∑ m ∈ A with a%p = m%p, (extensions A m).card) ≤
      (collisions A (fun x => x%p) (fun y => y%p)).card := by
  let B := A.filter fun m => a%p = m%p
  have hd : (B : Set ℕ).PairwiseDisjoint (extensions A) := by
    intro i _ j _ hne
    apply disjoint_left.mpr
    intro z hi hj
    have := (mem_filter.mp hi).2
    have := (mem_filter.mp hj).2
    omega
  rw [← card_biUnion hd]
  refine le_trans (card_le_card ?_) (cross_le A p a hp ho)
  intro z hz
  obtain ⟨m,hm,hz⟩ := mem_biUnion.mp hz
  obtain ⟨ha,he⟩ := mem_filter.mp hz
  refine mem_filter.mpr ⟨ha,?_⟩
  change 2*z.1 ≡ a+z.2 [MOD p]
  rw [← he]
  exact Nat.ModEq.add_right _ (show m ≡ a [MOD p] from (mem_filter.mp hm).2.symm)

theorem triple_energy (P A : Finset ℕ) (a : ℕ → ℕ)
    (hp : ∀ p ∈ P, 0 < p)
    (huniq : ∀ x ∈ A, ∀ y ∈ A, x ≠ y → (P.filter fun p => x % p = y % p).card ≤ 1)
    (hodd : ∀ p ∈ P, Nat.Coprime 2 p) :
    (∑ m ∈ A, (extensions A m).card * degree P a m) ≤ A.card * (P.card + A.card) := by
  have he : (∑ m ∈ A, (extensions A m).card * degree P a m) =
      ∑ p ∈ P, ∑ m ∈ A with a p%p = m%p, (extensions A m).card := by
    simp only [sum_filter,degree,card_filter,mul_sum,mul_ite,mul_one,mul_zero]
    rw [sum_comm]
  rw [he]
  refine le_trans (sum_le_sum fun p h => single_modulus A p (a p) (hp p h) (hodd p h)) ?_
  simp only [collisions,card_filter]
  rw [sum_comm,sum_product, ← sum_const_nat (s := A) (m := P.card + A.card)
    (f := fun _ => P.card + A.card) (fun _ _ => rfl)]
  refine sum_le_sum fun x hx => ?_
  calc
    _ ≤ ∑ y ∈ A, ((if x = y then P.card else 0)+1) := by
      refine sum_le_sum fun y hy => ?_
      rw [← card_filter]
      by_cases h : x = y
      · rw [ite_eq_left h]
        exact (card_filter_le _ _).trans (Nat.le_succ _)
      · rw [ite_eq_right h,zero_add]
        exact huniq _ hx _ hy h
    _ = _ := by simp [sum_add_distrib,hx]

/-- Solo se necesitan K continuaciones por cada módulo que queramos contar. -/
def continuations (A : Finset ℕ) (m p : ℕ) :=
  (extensions A m).filter fun z => m ≠ z.1 ∧ m%p = z.1%p

theorem triple_partial (K : ℕ) (P A : Finset ℕ) (a : ℕ → ℕ) (S : ℕ → Finset ℕ)
    (hp : ∀ p ∈ P, 0 < p)
    (huniq : ∀ x ∈ A, ∀ y ∈ A, x ≠ y → (P.filter fun p => x % p = y % p).card ≤ 1)
    (hodd : ∀ p ∈ P, Nat.Coprime 2 p)
    (hs : ∀ m ∈ A, ∀ p ∈ S m, p ∈ P ∧ a p % p = m % p ∧ K ≤ (continuations A m p).card) :
    K * (∑ m ∈ A, (S m).card)^2 ≤ A.card^2 * (P.card + A.card) := by
  have hm (m : ℕ) (hma : m ∈ A) :
      K * (S m).card ^ 2 ≤ (extensions A m).card * degree P a m := by
    have hd : (S m : Set ℕ).PairwiseDisjoint (continuations A m) := by
      intro p hp q hq hne
      apply disjoint_left.mpr
      intro z hz hz'
      obtain ⟨he,hne',h⟩ := mem_filter.mp hz
      have ha := (mem_product.mp (mem_filter.mp he).1).1
      exact hne (card_le_one.mp (huniq m hma _ ha hne') p
        (mem_filter.mpr ⟨(hs m hma p hp).1,h⟩) q
        (mem_filter.mpr ⟨(hs m hma q hq).1,(mem_filter.mp hz').2.2⟩))
    have hc : K * (S m).card ≤ (extensions A m).card := by
      calc
        _ = ∑ _p ∈ S m, K := by simp [Nat.mul_comm]
        _ ≤ ∑ p ∈ S m, (continuations A m p).card :=
          sum_le_sum fun p h => (hs m hma p h).2.2
        _ ≤ _ := by
          rw [← card_biUnion hd]
          exact card_le_card (biUnion_subset.mpr fun _ _ => filter_subset _ _)
    rw [sq, ← mul_assoc]
    exact Nat.mul_le_mul hc (card_le_card fun p h =>
      mem_filter.mpr ⟨(hs m hma p h).1,(hs m hma p h).2.1⟩)
  have he := sq_sum_le_card_mul_sum_sq (s := A) (f := fun m => (S m).card)
  rw [Nat.cast_id] at he
  calc
    _ ≤ K*(A.card * ∑ m ∈ A, (S m).card^2) := Nat.mul_le_mul_left _ he
    _ = A.card*(∑ m ∈ A, K*(S m).card^2) := by rw [← mul_sum,Nat.mul_left_comm]
    _ ≤ A.card*(A.card*(P.card+A.card)) := Nat.mul_le_mul_left _
      ((sum_le_sum hm).trans (triple_energy P A a hp huniq hodd))
    _ = _ := by ring

private theorem full_extensions {A : Finset ℕ} {m L K p : ℕ}
    (hm : m ∈ Icc 1 L) (hp : 0 < p) (hL : 4*K*p < L)
    (ha : ∀ x ∈ Icc 1 L, m%p = x%p → x ∈ A) :
    K ≤ (continuations A m p).card := by
  obtain ⟨hl,hu⟩ := mem_Icc.mp hm
  rw [← show (Icc 1 K).card = K by rw [Nat.card_Icc,Nat.add_sub_cancel]]
  have hb (i : ℕ) (hi : i ∈ Icc 1 K) : 0 < i*p ∧ 4*(i*p) < L := by
    obtain ⟨hi,hk⟩ := mem_Icc.mp hi
    rw [mul_assoc] at hL
    exact ⟨Nat.mul_pos hi hp,lt_of_le_of_lt (Nat.mul_le_mul_left _
      (Nat.mul_le_mul_right _ hk)) hL⟩
  by_cases h : 2*m ≤ L
  · refine card_le_card_of_injOn (fun i => (m+i*p,m+2*i*p)) ?_ ?_
    · intro i hi
      obtain ⟨hi',hb'⟩ := hb i hi
      have hx : m%p = (m+i*p)%p := (Nat.add_mul_mod_self_right ..).symm
      have hy : m%p = (m+2*i*p)%p := (Nat.add_mul_mod_self_right ..).symm
      refine mem_filter.mpr ⟨mem_filter.mpr ⟨mem_product.mpr ⟨ha _ ?_ hx,ha _ ?_ hy⟩,?_⟩,?_,hx⟩ <;>
        simp only [mem_Icc, mul_assoc] <;> omega
    · intro i _ j _ he
      exact Nat.eq_of_mul_eq_mul_right hp (Nat.add_left_cancel (Prod.mk.inj he).1)
  · have hsub {i : ℕ} (hi : i*p ≤ m) : m%p = (m-i*p)%p := by
      simpa only [Nat.sub_add_cancel hi] using Nat.add_mul_mod_self_right (m-i*p) i p
    refine card_le_card_of_injOn (fun i => (m-i*p,m-2*i*p)) ?_ ?_
    · intro i hi
      obtain ⟨hi',hb'⟩ := hb i hi
      have hx : m%p = (m-i*p)%p := hsub (by omega)
      have hy : m%p = (m-2*i*p)%p := hsub (by rw [mul_assoc]; omega)
      refine mem_filter.mpr ⟨mem_filter.mpr ⟨mem_product.mpr ⟨ha _ ?_ hx,ha _ ?_ hy⟩,?_⟩,?_,hx⟩ <;>
        simp only [mem_Icc, mul_assoc] <;> omega
    · intro i hi j hj he
      have := (hb i hi).2
      have := (hb j hj).2
      have he' : m-i*p = m-j*p := (Prod.mk.inj he).1
      exact Nat.eq_of_mul_eq_mul_right hp (by omega)

/-- Cota para clases completas, sin pasar por la transformada de Fourier. -/
theorem triple_incidence (L K : ℕ) (P A : Finset ℕ) (a : ℕ → ℕ)
    (hA : A ⊆ Icc 1 L) (hp : ∀ p ∈ P, 0 < p ∧ 4*K*p < L)
    (huniq : ∀ x ∈ A, ∀ y ∈ A, x ≠ y → (P.filter fun p => x % p = y % p).card ≤ 1)
    (hodd : ∀ p ∈ P, Nat.Coprime 2 p)
    (hcover : ∀ p ∈ P, ∀ m ∈ Icc 1 L, a p % p = m % p → m ∈ A) :
    K^3 * P.card^2 ≤ A.card^2 * (P.card + A.card) := by
  let S := fun m => P.filter fun p => a p % p = m % p
  have hc : K * P.card ≤ ∑ m ∈ A, (S m).card := by
    calc
      _ = ∑ _p ∈ P, K := by simp [Nat.mul_comm]
      _ ≤ ∑ p ∈ P, (A.filter fun m => a p % p = m % p).card := by
        apply sum_le_sum
        intro p h
        obtain ⟨hp',hL⟩ := hp p h
        rw [← show (Icc 1 K).card = K by rw [Nat.card_Icc,Nat.add_sub_cancel]]
        refine card_le_card_of_injOn (fun i => a p%p+i*p) ?_ ?_
        · intro i hi
          have he : a p%p = (a p%p+i*p)%p := by rw [Nat.add_mul_mod_self_right,Nat.mod_mod]
          refine mem_filter.mpr ⟨hcover p h _ (mem_Icc.mpr ?_) he,he⟩
          obtain ⟨hl,hu⟩ := mem_Icc.mp hi
          have := Nat.mul_pos hl hp'
          have := Nat.mod_lt (a p) hp'
          have := Nat.mul_le_mul_right p hu
          have := Nat.le_mul_of_pos_left p hl
          rw [mul_assoc] at hL
          change 1 ≤ a p%p+i*p ∧ a p%p+i*p ≤ L
          clear he
          omega
        · intro i _ j _ he
          exact Nat.eq_of_mul_eq_mul_right hp' (Nat.add_left_cancel he)
      _ = _ := by simp only [S,card_filter]; rw [sum_comm]
  calc
    _ = K*(K*P.card)^2 := by ring
    _ ≤ K*(∑ m ∈ A, (S m).card)^2 := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hc _)
    _ ≤ _ := by
      apply triple_partial K P A a S (fun p h => (hp p h).1) huniq hodd
      intro m hm p h
      obtain ⟨h,he⟩ := mem_filter.mp h
      exact ⟨h,he,full_extensions (hA hm) (hp p h).1 (hp p h).2
        (fun x hx h' => hcover p h x hx (he.trans h'))⟩

#print axioms triple_energy
#print axioms triple_partial
#print axioms triple_incidence
end Erdos688.AP
