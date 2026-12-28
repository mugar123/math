import TupleSieve

/-!
# Erdős 688 · Clasificar los desplazamientos por los divisores del cociente

La ventana de traslaciones tiene exactamente M enteros. Al añadir p a los
primos permitidos separamos los cocientes que ya eran válidos de los que
se vuelven válidos tras dividir por p.
-/

namespace Erdos688.Tuple
open Finset

def Allowed (M : ℕ) (S : Finset ℕ) (k : ℕ) : Prop :=
  ∀ p : ℕ, p.Prime → (p:ℝ) ≤ (M:ℝ) ^ (3/5:ℝ) → p ∣ k → p ∈ S

noncomputable def block (M x t : ℕ) (S : Finset ℕ) : Finset ℕ := by
  classical
  exact (Icc 1 M).filter fun h => ∃ k : ℕ, x+M+h = t*k ∧ Allowed M S k

theorem mem_block {M x t h : ℕ} {S : Finset ℕ} :
    h ∈ block M x t S ↔
      h ∈ Icc 1 M ∧ ∃ k : ℕ, x+M+h = t*k ∧ Allowed M S k := by
  classical
  exact mem_filter

theorem mono_block (M x t : ℕ) {S T : Finset ℕ} (h : S ⊆ T) :
    block M x t S ⊆ block M x t T := by
  intro i hi
  obtain ⟨hi',k,hk,hk'⟩ := mem_block.mp hi
  exact mem_block.mpr ⟨hi',k,hk,fun p a b c => h (hk' p a b c)⟩

theorem divide_block (M x t : ℕ) (S : Finset ℕ) {p : ℕ} (hp : p.Prime) :
    block M x (t*p) (insert p S) ⊆ block M x t (insert p S) := by
  intro i hi
  obtain ⟨hi',k,hk,hk'⟩ := mem_block.mp hi
  refine mem_block.mpr ⟨hi',p*k,hk.trans (Nat.mul_assoc _ _ _),?_⟩
  intro q hq hq' hd
  rcases hq.dvd_mul.mp hd with h|h
  · have he := (Nat.prime_dvd_prime_iff_eq hq hp).mp h
    exact mem_insert.mpr (.inl he)
  · exact hk' q hq hq' h

theorem split_block {M x t p : ℕ} {S : Finset ℕ} (ht : 0 < t)
    (hp : p ∈ small M) (hn : p ∉ S) (hm : 1 ≤ M) :
    (block M x t S).card + (block M x (t*p) (insert p S)).card ≤
      (block M x t (insert p S)).card := by
  obtain ⟨hp',hp''⟩ := mem_small.mp hp
  have hh : (p:ℝ) ≤ (M:ℝ) ^ (3/5:ℝ) :=
    hp'.trans (Real.rpow_le_rpow_of_exponent_le (by exact_mod_cast hm) (by norm_num))
  have hd : Disjoint (block M x t S) (block M x (t*p) (insert p S)) := by
    refine disjoint_left.mpr ?_
    intro h h1 h2
    obtain ⟨_,k,hk,ha⟩ := mem_block.mp h1
    obtain ⟨_,l,hl,_⟩ := mem_block.mp h2
    have he : k = p*l :=
      Nat.eq_of_mul_eq_mul_left ht (hk.symm.trans (hl.trans (Nat.mul_assoc _ _ _)))
    exact hn (ha p hp'' hh ⟨l,he⟩)
  rw [← card_union_of_disjoint hd]
  exact card_le_card (union_subset (mono_block _ _ _ (subset_insert _ _))
    (divide_block _ _ _ _ hp''))

theorem prime_allowed {M p : ℕ} (hp : p.Prime)
    (h : (M:ℝ) ^ (3/5:ℝ) < (p:ℝ)) : Allowed M ∅ p := by
  intro q hq hq' hdiv
  have he := (Nat.prime_dvd_prime_iff_eq hq hp).mp hdiv
  subst q
  exact False.elim (h.not_ge hq')

/-- Cada primo de la ventana con extremo inferior excluido corresponde a un desplazamiento. -/
theorem first_count {M x t : ℕ} {a b : ℝ} (ht : 0 < t)
    (ha : a = ((x:ℝ)+M)/t) (hb : b = ((x:ℝ)+M+M)/t)
    (hp : (M:ℝ) ^ (3/5:ℝ) ≤ a) :
    (Nat.primeCounting ⌊b⌋₊:ℝ) - Nat.primeCounting ⌊a⌋₊ ≤ (block M x t ∅).card := by
  have ht' : (0:ℝ) < t := Nat.cast_pos.mpr ht
  have ha0 : 0 ≤ a := by rw [ha]; positivity
  have hab : a ≤ b := by rw [ha,hb]; gcongr; linarith
  have hsub : (⌊a⌋₊).primesLE ⊆ (⌊b⌋₊).primesLE := by
    intro p h
    obtain ⟨hle,hp'⟩ := Nat.mem_primesLE.mp h
    exact Nat.mem_primesLE.mpr ⟨hle.trans (Nat.floor_mono hab),hp'⟩
  let T := (⌊b⌋₊).primesLE \ (⌊a⌋₊).primesLE
  have hv : ∀ p ∈ T, (x+M < t*p ∧ t*p ≤ x+M+M) ∧ Allowed M ∅ p := by
    intro p h
    obtain ⟨h₁,h₂⟩ := mem_sdiff.mp h
    obtain ⟨hb',hp'⟩ := Nat.mem_primesLE.mp h₁
    have ha' : a < (p:ℝ) := (Nat.floor_lt ha0).mp
      (lt_of_not_ge fun h' => h₂ (Nat.mem_primesLE.mpr ⟨h',hp'⟩))
    refine ⟨⟨?_,?_⟩,prime_allowed hp' (hp.trans_lt ha')⟩
    · rw [ha, div_lt_iff₀ ht', mul_comm] at ha'
      exact_mod_cast ha'
    · have h' := (Nat.le_floor_iff (ha0.trans hab)).mp hb'
      rw [hb, le_div_iff₀ ht', mul_comm] at h'
      exact_mod_cast h'
  have hc : T.card ≤ (block M x t ∅).card := by
    refine card_le_card_of_injOn (fun p => t*p-(x+M)) ?_ ?_
    · intro p h
      obtain ⟨⟨h1,h2⟩,h3⟩ := hv p h
      change t*p-(x+M) ∈ block M x t ∅
      exact mem_block.mpr ⟨mem_Icc.mpr ⟨by omega,by omega⟩, p, by omega,h3⟩
    · intro p h q h' he
      have hp1 := (hv p h).1.1
      have hq1 := (hv q h').1.1
      change t*p-(x+M) = t*q-(x+M) at he
      exact Nat.eq_of_mul_eq_mul_left ht (by omega)
  have hle : (T.card:ℝ) ≤ ((block M x t ∅).card:ℝ) := Nat.cast_le.mpr hc
  unfold T at hle
  rw [card_sdiff_of_subset hsub, Nat.cast_sub (card_le_card hsub),
    Nat.primesLE_card_eq_primeCounting, Nat.primesLE_card_eq_primeCounting] at hle
  exact hle

#print axioms mem_block
#print axioms mono_block
#print axioms divide_block
#print axioms split_block
#print axioms prime_allowed
#print axioms first_count
end Erdos688.Tuple
