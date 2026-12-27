import CenterParity

/-!
# Posiciones que quedan expuestas a cada lado de un centro

En una distancia impar que solo tiene factores pequeños, o en distancia
prima mayor que n/4, no acierta ninguna de las clases fijadas en el centro.
La longitud de un lado es un entero r, que puede ser cero.
-/
namespace Erdos688.Center.Side
open Finset

def high (n r : ℕ) := r.primesLE \ (n/4).primesLE

noncomputable def smoothOdd (y : ℝ) (r : ℕ) :=
  (smoothUpTo y r).filter (fun d => d%2 = 1)

noncomputable def forced (n : ℕ) (y : ℝ) (r : ℕ) :=
  smoothOdd y r ∪ high n r

variable {n d r p : ℕ} {y : ℝ}

theorem mem_high :
    p ∈ high n r ↔ n/4 < p ∧ p ≤ r ∧ p.Prime := by
  simp only [high,mem_sdiff,Nat.mem_primesLE]
  exact ⟨fun h => ⟨lt_of_not_ge (fun hp => h.2 ⟨hp,h.1.2⟩),h.1⟩,
    fun h => ⟨h.2,fun hp => h.1.not_ge hp.1⟩⟩

theorem high_count (n r : ℕ) :
    (high n r).card + Nat.primeCounting (n/4) = Nat.primeCounting (max r (n/4)) := by
  have hh : high n r ∪ (n/4).primesLE = (max r (n/4)).primesLE := by
    ext p
    rw [mem_union,mem_high,Nat.mem_primesLE,Nat.mem_primesLE]
    constructor
    · rintro (⟨_,hr,hp⟩|⟨hn,hp⟩)
      · exact ⟨le_max_of_le_left hr,hp⟩
      exact ⟨le_max_of_le_right hn,hp⟩
    rintro ⟨hl,hp⟩
    rcases le_or_gt p (n/4) with hn|hn
    · exact Or.inr ⟨hn,hp⟩
    exact Or.inl ⟨hn,(le_max_iff.mp hl).resolve_right hn.not_ge,hp⟩
  have hd : Disjoint (high n r) (n/4).primesLE := disjoint_left.mpr fun _ hp h =>
    (mem_high.mp hp).1.not_ge (Nat.mem_primesLE.mp h).1
  simpa only [card_union_of_disjoint hd,Nat.primesLE_card_eq_primeCounting] using
    congrArg card hh

theorem mem_smoothOdd :
    d ∈ smoothOdd y r ↔ (1 ≤ d ∧ d ≤ r) ∧ Smooth y d ∧ d%2 = 1 := by
  simp only [smoothOdd,smoothUpTo,mem_filter,mem_Icc,and_assoc]

theorem forced_spec (hn : 8 ≤ n) (hd : d ∈ forced n y r) :
    (1 ≤ d ∧ d ≤ r) ∧ d%2 = 1 := by
  rcases mem_union.mp hd with hl|hh
  · exact ⟨(mem_smoothOdd.mp hl).1,(mem_smoothOdd.mp hl).2.2⟩
  obtain ⟨hl,hu,hp⟩ := mem_high.mp hh
  obtain ⟨k,hk⟩ := hp.odd_of_ne_two (by omega)
  omega

theorem avoids (hd : d ∈ forced n y r) (hp : p.Prime) (hl : ⌊y⌋₊ < p) (hu : p ≤ n/4) :
    ¬p ∣ d := by
  intro hf
  rcases mem_union.mp hd with hs|hh
  · exact (Nat.lt_of_floor_lt hl).not_ge ((mem_smoothOdd.mp hs).2.1 p hp hf)
  obtain ⟨hq,_,hdp⟩ := mem_high.mp hh
  exact hq.not_ge ((Nat.prime_dvd_prime_iff_eq hp hdp).mp hf ▸ hu)

theorem forced_card (hy : ⌊y⌋₊ ≤ n/4) (r : ℕ) :
    (forced n y r).card = (smoothOdd y r).card + (high n r).card := by
  apply card_union_of_disjoint
  refine disjoint_left.mpr fun p hs hh => ?_
  obtain ⟨hl,_,hp⟩ := mem_high.mp hh
  exact (Nat.lt_of_floor_lt (hy.trans_lt hl)).not_ge
    ((mem_smoothOdd.mp hs).2.1 p hp (dvd_refl _))

theorem odd_lower (y : ℝ) (r : ℕ) :
    (smoothUpTo y r).card ≤ (smoothOdd y r).card + (smoothUpTo y (r/2)).card := by
  classical
  let S := smoothUpTo y r
  let E := S.filter fun d => ¬d%2 = 1
  have he : E.card ≤ (smoothUpTo y (r/2)).card := by
    apply card_le_card_of_injOn (fun d => d/2)
    · intro d hd
      obtain ⟨hd,ho⟩ := mem_filter.mp hd
      obtain ⟨hl,hu⟩ := mem_Icc.mp (mem_filter.mp hd).1
      have he : 1 ≤ d/2 ∧ d/2 ≤ r/2 := by omega
      refine mem_filter.mpr ⟨mem_Icc.mpr he,?_⟩
      intro q hq hdiv
      have hh : d/2 ∣ d := ⟨2,by omega⟩
      exact (mem_filter.mp hd).2 q hq (hdiv.trans hh)
    intro d hd e he h
    have := (mem_filter.mp hd).2
    have := (mem_filter.mp he).2
    dsimp at h
    omega
  have hh := card_filter_add_card_filter_not (s := S) (fun d => d%2 = 1)
  exact hh.symm.le.trans (Nat.add_le_add_left he _)

theorem side_count (hy : ⌊y⌋₊ ≤ n/4) (r : ℕ) :
    (smoothUpTo y r).card + Nat.primeCounting (max r (n/4)) ≤
      (forced n y r).card + (smoothUpTo y (r/2)).card + Nat.primeCounting (n/4) := by
  rw [←high_count,forced_card hy]
  have := odd_lower y r
  omega

#print axioms high_count
#print axioms avoids
#print axioms side_count
end Erdos688.Center.Side
