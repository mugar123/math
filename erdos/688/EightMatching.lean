import EightSelect

/-!
# Familias de certificados disjuntos de ocho primos pequeños

Las posiciones son distintas y los primos usados por cada una de
ellas son distintos de los ocho usados por cualquier otra posición.
-/
open Filter Topology
namespace Erdos688.Eight
open Finset Energy Window PrimeBridge Bands Stair Sync Peak

def DistinctCertificates (n : ℕ) (a : ℕ → ℕ) (Z : Finset ℕ) (f : ℕ → Finset ℕ) : Prop :=
  Z ⊆ interval n ∧
  (∀ m ∈ Z, (f m).card = 8 ∧ f m ⊆ labels n a m ∧ ∀ p ∈ f m, (n:ℝ)^(0.36007:ℝ) < p) ∧
  ∀ m ∈ Z, ∀ r ∈ Z, m ≠ r → Disjoint (f m) (f r)

theorem used_bound {n : ℕ} {a : ℕ → ℕ} {Z : Finset ℕ} {f : ℕ → Finset ℕ}
    (h : DistinctCertificates n a Z f) :
    (Z.biUnion f).card ≤ 8*Z.card ∧ ∀ p ∈ Z.biUnion f, (n:ℝ)^(0.36007:ℝ) < p := by
  constructor
  · refine (card_biUnion_le).trans ?_
    rw [sum_congr rfl (fun m hm => (h.2.1 m hm).1),sum_const,smul_eq_mul,mul_comm]
  · intro p hp
    obtain ⟨m,hm,hp⟩ := mem_biUnion.mp hp
    exact (h.2.1 m hm).2.2 p hp

theorem insert_eight {n m : ℕ} {a : ℕ → ℕ} {Z S : Finset ℕ} {f : ℕ → Finset ℕ}
    (h : DistinctCertificates n a Z f) (hm : m ∈ interval n \ Z) (hc : S.card = 8)
    (hs : S ⊆ labels n a m) (hd : Disjoint S (Z.biUnion f))
    (hp : ∀ p ∈ S, (n:ℝ)^(0.36007:ℝ) < p) :
    DistinctCertificates n a (insert m Z) (fun x => if x=m then S else f x) := by
  obtain ⟨hi,hz⟩ := mem_sdiff.mp hm
  have he (r) (hr : r ∈ Z) : r ≠ m := fun e => hz (e ▸ hr)
  have hd' (r) (hr : r ∈ Z) : Disjoint S (f r) :=
    disjoint_left.mpr fun p hs' hp' => disjoint_left.mp hd hs' (mem_biUnion.mpr ⟨r,hr,hp'⟩)
  refine ⟨insert_subset hi h.1,?_,?_⟩
  · intro x hx
    rcases mem_insert.mp hx with rfl | hx
    · simpa only [ite_true] using And.intro hc (And.intro hs hp)
    · simpa only [he x hx,ite_false] using h.2.1 x hx
  · intro x hx y hy hxy
    rcases mem_insert.mp hx with rfl | hxZ
    · rcases mem_insert.mp hy with rfl | hy
      · exact (hxy rfl).elim
      · simpa only [ite_true,he y hy,ite_false] using hd' y hy
    · rcases mem_insert.mp hy with rfl | hy
      · simpa only [ite_true,he x hxZ,ite_false] using (hd' x hxZ).symm
      · simpa only [he x hxZ,he y hy,ite_false] using h.2.2 x hxZ y hy hxy

theorem disjoint_eight :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, 50000*(holes n a).length ≤ n →
      ∃ (Z : Finset ℕ) (f : ℕ → Finset ℕ), target n < (Z.card:ℝ) ∧
        DistinctCertificates n a Z f := by
  filter_upwards [next_eight] with n he a hu
  have step (k : ℕ) (hk : k ≤ ⌊target n⌋₊+1) :
      ∃ (Z : Finset ℕ) (f : ℕ → Finset ℕ), Z.card = k ∧ DistinctCertificates n a Z f := by
    induction k with
    | zero => exact ⟨∅,fun _ => ∅,rfl,by simp [DistinctCertificates]⟩
    | succ k ih =>
      obtain ⟨Z,f,hZ,hf⟩ := ih (by omega)
      have ht : 0 ≤ target n := by unfold target;positivity
      have hk' : (Z.card:ℝ) ≤ target n := by
        rw [hZ]
        exact (Nat.cast_le.mpr (show k ≤ ⌊target n⌋₊ by omega)).trans (Nat.floor_le ht)
      obtain ⟨hP,hp⟩ := used_bound hf
      have hP' : ((Z.biUnion f).card:ℝ) ≤ 8*target n :=
        (show ((Z.biUnion f).card:ℝ) ≤ 8*(Z.card:ℝ) by exact_mod_cast hP).trans
          (mul_le_mul_of_nonneg_left hk' (by norm_num))
      obtain ⟨m,S,hm,hc,hs,hd,hl⟩ := he a _ _ hu hk' hf.1 hP' hp
      refine ⟨insert m Z,_,?_,insert_eight hf hm hc hs hd hl⟩
      rw [card_insert_of_notMem (mem_sdiff.mp hm).2,hZ]
  obtain ⟨Z,f,hz,hf⟩ := step _ (le_refl _)
  refine ⟨Z,f,?_,hf⟩
  rw [hz,Nat.cast_add,Nat.cast_one]
  exact Nat.lt_floor_add_one _

theorem cover_matching :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, Covers n a →
      ∃ (Z : Finset ℕ) (f : ℕ → Finset ℕ),
      (n:ℝ)^(0.36007:ℝ)/2000000 < (Z.card:ℝ) ∧ Z ⊆ interval n ∧
      (∀ m ∈ Z, (f m).card = 8 ∧ ∀ p ∈ f m, p.Prime ∧ (n:ℝ)^(0.36007:ℝ) < p ∧
        p*p ≤ n ∧ a p % p = m % p) ∧
      ∀ m ∈ Z, ∀ r ∈ Z, m ≠ r → Disjoint (f m) (f r) := by
  filter_upwards [disjoint_eight] with n he a hc
  obtain ⟨Z,f,hz,hf⟩ := he a (by simp [zero_holes hc])
  refine ⟨Z,f,hz,hf.1,?_,hf.2.2⟩
  intro m hm
  obtain ⟨h8,hs,hl⟩ := hf.2.1 m hm
  refine ⟨h8,fun p hp => ?_⟩
  obtain ⟨⟨ha,hc⟩,hu⟩ := mem_labels.mp (hs hp)
  exact ⟨(prime_iff_isPrime p).mpr ha.1,hl p hp,hu,hc⟩

#print axioms used_bound
#print axioms insert_eight
#print axioms disjoint_eight
#print axioms cover_matching
end Erdos688.Eight
