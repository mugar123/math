import concentracion.Triangle
import PairCount

namespace Erdos688.Triangle

/-- Suma de las capacidades mínimas de los pares elegibles, independiente de a. -/
def floorSum (n : Nat) (ps : List Nat) : Nat :=
  ((edgeList n ps).map (fun t => n / (t.1 * t.2))).sum

theorem floorSum_le (n : Nat) (ps : List Nat) (a : Nat → Nat)
    (hp : ∀ p ∈ ps, Blueprint.IsPrime p) :
    floorSum n ps ≤ triangleTotal n ps a := by
  have hh := PrimeBridge.pairFloor_le n a (edgeList n ps) (edgeList_primes n ps hp)
  rw [edgeList_count] at hh
  exact hh

/-- Si el déficit de capacidad exige más de B puntos de multiplicidad al menos
    diez, cualquier cobertura satisface esa restricción. -/
theorem many_tenfold_of_floorSum (n B : Nat) (ps : List Nat) (a t : Nat → Nat)
    (hp : ∀ p ∈ ps, Blueprint.IsPrime p)
    (h : ∀ m ∈ List.range' 1 n, 1 ≤ t m ∧ total ps a m ≤ t m)
    (hgap : 9 * ((List.range' 1 n).map t).sum + edges n ps * B <
      floorSum n ps + 9*n) :
    B < (peaks n 9 ps a).length := by
  apply many_tenfold n B ps a t h
  exact Nat.lt_of_lt_of_le hgap (Nat.add_le_add_right (floorSum_le n ps a hp) _)

open PrimeBridge

/-- La condición de la desigualdad solo depende de n y B, no de los residuos. -/
theorem tenfold_of_cover (n B : Nat) (a : Nat → Nat) (hc : Covers n a)
    (hgap : 9 * capacity n + edges n (primes n) * B <
      floorSum n (primes n) + 9*n) :
    B < (peaks n 9 (primes n) a).length := by
  apply many_tenfold_of_floorSum n B (primes n) a (total (primes n) a)
  · intro p hp
    exact ((mem_primes n p).mp hp).1
  · intro m hm
    obtain ⟨hlo,hhi⟩ := List.mem_range'_1.mp hm
    exact ⟨(covers_iff_total n a).mp hc m hlo (by omega), Nat.le_refl _⟩
  · exact Nat.lt_of_le_of_lt (Nat.add_le_add_right
      (Nat.mul_le_mul_left 9 (incidences_le_capacity n a)) _) hgap

#print axioms many_tenfold_of_floorSum
#print axioms tenfold_of_cover

/-- Suma con corte de producto z independiente de la longitud n. -/
def truncatedFloor (n z : Nat) : Nat :=
  ((edgeList z (primes n)).map (fun t => n / (t.1 * t.2))).sum

/-- La condición de concentración vale para todo k y z, incluido z = ⌊n^(624/625)⌋. -/
theorem concentration (n z k : Nat) (a : Nat → Nat) (hc : Covers n a) :
    truncatedFloor n z + k*n ≤
      k * capacity n + edges z (primes n) * (peaks n k (primes n) a).length := by
  have hpr : ∀ p ∈ primes n, Blueprint.IsPrime p :=
    fun p hp => ((mem_primes n p).mp hp).1
  have lo := pairFloor_le n a (edgeList z (primes n)) (edgeList_primes z (primes n) hpr)
  rw [truncated_edgeList_count] at lo
  have mid := truncated_bound n z k (primes n) a (total (primes n) a) (by
    intro m hm
    obtain ⟨hlo,hhi⟩ := List.mem_range'_1.mp hm
    exact ⟨(covers_iff_total n a).mp hc m hlo (by omega), Nat.le_refl _⟩)
  exact Nat.le_trans (Nat.add_le_add_right lo _) (Nat.le_trans mid
    (Nat.add_le_add_right (Nat.mul_le_mul_left k (incidences_le_capacity n a)) _))

theorem tenfold_truncated (n z B : Nat) (a : Nat → Nat) (hc : Covers n a)
    (hgap : 9 * capacity n + edges z (primes n) * B <
      truncatedFloor n z + 9*n) :
    B < (peaks n 9 (primes n) a).length := by
  apply Nat.lt_of_not_ge
  intro he
  have hu := Nat.mul_le_mul_left (edges z (primes n)) he
  have ht := concentration n z 9 a hc
  omega

#print axioms concentration
#print axioms tenfold_truncated

end Erdos688.Triangle
