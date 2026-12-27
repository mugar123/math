import CenterMatching
import CenterSmooth

/-!
# Desplazar clases y emparejar los huecos restantes

Se parte de las clases que contienen el centro medio. Solo se mueven
primos del último cuarto antes de n/2. Al retirar una clase pueden
aparecer a lo sumo dos obligaciones, aparte del centro que conservamos
cubierto. Los extremos de las clases desplazadas se cuentan de manera
opcional, para permitir que alguno caiga fuera de la banda elegida.
-/

namespace Erdos688.Center
open Finset

/-- Contamos también el punto ficticio 0 cuando el centro es n/2 y p=n/2. -/
noncomputable def obligations (n : ℕ) (y : ℝ) (A : Finset ℕ) :=
  gaps n (mid n) y ∪ A.image (fun p => mid n - p) ∪ A.image (fun p => mid n + p)

theorem obligations_card (n : ℕ) (y : ℝ) (A : Finset ℕ) :
    (obligations n y A).card ≤ (gaps n (mid n) y).card + 2*A.card := by
  unfold obligations
  refine (card_union_le _ _).trans ((Nat.add_le_add (card_union_le _ _) card_image_le).trans ?_)
  rw [two_mul, ← Nat.add_assoc]
  exact Nat.add_le_add_right (Nat.add_le_add_left card_image_le _) _

def Movable (n : ℕ) (y : ℝ) (A : Finset ℕ) : Prop :=
  (∀ p ∈ A, Nat.Prime p ∧ y < (p:ℝ) ∧ n/4 < p ∧ p ≤ n/2) ∧
  ∃ q : ℕ, q.Prime ∧ y < q ∧ q ≤ n/2 ∧ q ∉ A

private theorem next_hit {u v p : ℕ} (h : u < v) (hs : v-u < 2*p)
    (he : u % p = v % p) : u+p = v := by
  obtain ⟨k,hk⟩ := (Nat.modEq_iff_dvd' h.le).mp he
  have hk' : k < 2 := by
    by_contra! h'
    have := Nat.mul_le_mul_left p h'
    rw [Nat.mul_comm p 2] at this
    omega
  interval_cases k <;> simp only [Nat.mul_zero, Nat.mul_one] at hk <;> omega

theorem obligation_or_fixed {n m : ℕ} {y : ℝ} {A : Finset ℕ}
    (h : Movable n y A) (hm : m ∈ Icc 1 n) :
    m ∈ obligations n y A ∨
      ∃ p : ℕ, p.Prime ∧ y < p ∧ p ≤ n/2 ∧ p ∉ A ∧ mid n % p = m % p := by
  classical
  by_cases hb : m = mid n
  · obtain ⟨q,hq,hl,hu,ha⟩ := h.2
    exact .inr ⟨q,hq,hl,hu,ha,by rw [hb]⟩
  by_cases hz : ∃ p : ℕ, p.Prime ∧ y < p ∧ p ≤ n/2 ∧ mid n % p = m % p
  · obtain ⟨p,hp,hy,hu,he⟩ := hz
    by_cases ha : p ∈ A
    · have hp' := (h.1 p ha).2.2.1
      obtain ⟨hl,hh⟩ := mem_Icc.mp hm
      rcases lt_or_gt_of_ne hb with h'|h'
      · have ht := next_hit h' (show mid n - m < 2*p by unfold mid; omega) he.symm
        exact .inl (mem_union.mpr (.inl (mem_union.mpr (.inr
          (mem_image.mpr ⟨p,ha,by omega⟩)))))
      · have ht := next_hit h' (show m - mid n < 2*p by unfold mid; omega) he
        exact .inl (mem_union.mpr (.inr (mem_image.mpr ⟨p,ha,ht⟩)))
    exact .inr ⟨p,hp,hy,hu,ha,he⟩
  left
  have hg : m ∈ gaps n (mid n) y := by unfold gaps; exact mem_filter.mpr ⟨hm,hz⟩
  exact mem_union.mpr (.inl (mem_union.mpr (.inl hg)))

/-- Un vértice interior y los extremos que se han decidido contabilizar. -/
structure Move where
  pos : ℕ
  left : Bool
  right : Bool

def Move.points (r : Move) (p : ℕ) : Finset ℕ :=
  insert r.pos ((if r.left then {r.pos-p} else ∅) ∪ (if r.right then {r.pos+p} else ∅))

def Move.gain (r : Move) := 1 + r.left.toNat + r.right.toNat

def Move.Legal (r : Move) (n p : ℕ) (y : ℝ) (A : Finset ℕ) : Prop :=
  r.pos ∈ gaps n (mid n) y ∧
  (r.left = true → p ≤ r.pos ∧ ∃ q ∈ A, mid n - q = r.pos - p) ∧
  (r.right = true → ∃ q ∈ A, mid n + q = r.pos + p)

theorem Move.points_card (r : Move) {p : ℕ} (hp : 0 < p) (hr : 0 < r.pos) :
    (r.points p).card = r.gain := by
  have h₁ : r.pos ≠ r.pos-p := by omega
  have h₂ : r.pos ≠ r.pos+p := by omega
  have h₃ : r.pos-p ≠ r.pos+p := by omega
  cases h : r.left <;> cases h' : r.right <;>
    simp only [points, gain, h, h', Bool.false_eq_true, ite_false, ite_true,
      union_empty, empty_union, singleton_union, card_insert_of_notMem, mem_singleton,
      mem_insert, not_false_eq_true, h₁, h₂, h₃, notMem_empty, card_empty, card_singleton,
      Bool.toNat_true, Bool.toNat_false, or_self, Nat.add_zero]

theorem Move.legal_points {r : Move} {n p : ℕ} {y : ℝ} {A : Finset ℕ}
    (hr : r.Legal n p y A) {m : ℕ} (hm : m ∈ r.points p) :
    m ∈ obligations n y A ∧ r.pos % p = m % p := by
  obtain ⟨hg,hl,hu⟩ := hr
  simp only [points,mem_insert,mem_union] at hm
  rcases hm with rfl|hm|hm
  · exact ⟨mem_union.mpr (.inl (mem_union.mpr (.inl hg))),rfl⟩
  · split at hm
    · rename_i h
      rw [mem_singleton] at hm
      subst m
      obtain ⟨hp,hq⟩ := hl h
      refine ⟨mem_union.mpr (.inl (mem_union.mpr (.inr (mem_image.mpr hq)))),?_⟩
      simpa only [Nat.sub_add_cancel hp] using Nat.add_mod_right (r.pos-p) p
    · simp at hm
  · split at hm
    · rename_i h
      rw [mem_singleton] at hm
      subst m
      exact ⟨mem_union.mpr (.inr (mem_image.mpr (hu h))),(Nat.add_mod_right r.pos p).symm⟩
    · simp at hm

def moved (T : Finset ℕ) (r : ℕ → Move) :=
  T.biUnion fun p => (r p).points p

/-- El emparejamiento de movimientos no puede reclamar dos veces un punto. -/
structure Packing (n : ℕ) (y : ℝ) (A T : Finset ℕ) (r : ℕ → Move) : Prop where
  allowed : Movable n y A
  choices : T ⊆ A
  legal : ∀ p ∈ T, (r p).Legal n p y A
  separate : (T : Set ℕ).PairwiseDisjoint (fun p => (r p).points p)

theorem Packing.moved_card {n : ℕ} {y : ℝ} {A T : Finset ℕ} {r : ℕ → Move}
    (h : Packing n y A T r) :
    (moved T r).card = ∑ p ∈ T, (r p).gain := by
  classical
  rw [moved, card_biUnion h.separate]
  apply sum_congr rfl
  intro p hp
  have hg := (h.legal p hp).1
  unfold gaps at hg
  exact Move.points_card _ (h.allowed.1 p (h.choices hp)).1.pos
    (mem_Icc.mp (mem_filter.mp hg).1).1

theorem Packing.remaining {n : ℕ} {y : ℝ} {A T : Finset ℕ} {r : ℕ → Move}
    (h : Packing n y A T r) :
    (obligations n y A \ moved T r).card + (∑ p ∈ T, (r p).gain) ≤
      (gaps n (mid n) y).card + 2*A.card := by
  have hsub : moved T r ⊆ obligations n y A := by
    intro m hm
    obtain ⟨p,hp,hmp⟩ := mem_biUnion.mp hm
    exact (Move.legal_points (h.legal p hp) hmp).1
  rw [← h.moved_card, card_sdiff_add_card_eq_card hsub]
  exact obligations_card n y A

theorem Packing.cover {n : ℕ} {c : ℝ} {A T : Finset ℕ} {r : ℕ → Move}
    (h : Packing n ((n:ℝ)^c) A T r)
    (hrest : Assignable n (obligations n ((n:ℝ)^c) A \ moved T r)) :
    Erdos688Prop n c := by
  obtain ⟨q,_,hlo,hhi,_⟩ := h.allowed.2
  obtain ⟨a,ha⟩ := hrest
  refine ⟨fun p => if p ≤ n/2 then (if p ∈ T then (r p).pos else mid n) else a p,?_⟩
  intro m hl hu
  change ∃ p : ℕ, Nat.Prime p ∧ (n:ℝ)^c < p ∧ p ≤ n ∧
    (if p ≤ n/2 then (if p ∈ T then (r p).pos else mid n) else a p) % p = m % p
  rcases obligation_or_fixed h.allowed (mem_Icc.mpr ⟨hl,hu⟩) with hm|⟨p,hp,hy,hp',hn,he⟩
  · by_cases hm' : m ∈ moved T r
    · obtain ⟨p,hp,hm''⟩ := mem_biUnion.mp hm'
      obtain ⟨hprime,hy,_,hsmall⟩ := h.allowed.1 p (h.choices hp)
      refine ⟨p,hprime,hy,by omega,?_⟩
      rw [ite_eq_left hsmall,ite_eq_left hp]
      exact (Move.legal_points (h.legal p hp) hm'').2
    obtain ⟨p,hp,he⟩ := ha m (mem_sdiff.mpr ⟨hm,hm'⟩)
    obtain ⟨hi,hprime⟩ := mem_filter.mp hp
    obtain ⟨hl',hu'⟩ := mem_Ioc.mp hi
    have hqp : (q:ℝ) < p := by exact_mod_cast hhi.trans_lt hl'
    exact ⟨p,hprime,hlo.trans hqp,hu',by rwa [ite_eq_right (not_le_of_gt hl')]⟩
  · have hn' : p ∉ T := fun ht => hn (h.choices ht)
    exact ⟨p,hp,hy,by omega,by rwa [ite_eq_left hp', ite_eq_right hn']⟩

/-- Basta que las parejas y los puntos reclamados compensen el coste total.
No se presupone que los primos desplazados cubran sus dos extremos. -/
theorem move_and_pair {n : ℕ} {c : ℝ} {A T P : Finset ℕ} {r : ℕ → Move} {x : ℕ → ℕ}
    (h : Packing n ((n:ℝ)^c) A T r) (hP : P ⊆ freePrimes n)
    (hx : ∀ p ∈ P, x p ∈ obligations n ((n:ℝ)^c) A \ moved T r ∧
      x p + p ∈ obligations n ((n:ℝ)^c) A \ moved T r)
    (hd : (P : Set ℕ).PairwiseDisjoint (fun p => ({x p,x p+p} : Finset ℕ)))
    (hc : (gaps n (mid n) ((n:ℝ)^c)).card + 2*A.card ≤
      (freePrimes n).card + P.card + ∑ p ∈ T, (r p).gain) :
    Erdos688Prop n c := by
  apply h.cover
  apply paired_assignable
  exact ⟨P,hP,x,hx,hd,Nat.le_of_add_le_add_right (h.remaining.trans hc)⟩

#print axioms obligations_card
#print axioms obligation_or_fixed
#print axioms Move.points_card
#print axioms Move.legal_points
#print axioms Packing.moved_card
#print axioms Packing.remaining
#print axioms Packing.cover
#print axioms move_and_pair
end Erdos688.Center
