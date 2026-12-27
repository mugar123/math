import PackDiagonal

/-!
# Multiplicidad de las coincidencias que no son racionales

El numerador cruzado es un entero de módulo a lo sumo n^8. Como cada
primo admisible tiene cubo mayor que n, bastan 24 divisores distintos.
-/
namespace Erdos688.Pack
open Finset PrimeBridge

theorem many_divisors {n M : ℕ} {S : Finset ℕ} (hn : 1 < n) (hm : 0 < M) (hM : M ≤ n^8)
    (hp : ∀ p ∈ S, Admissible n p) (hd : ∀ p ∈ S, p ∣ M) : S.card ≤ 24 := by
  have hp' (p : ℕ) (h : p ∈ S) : Prime p :=
    ((prime_iff_isPrime p).mpr (hp p h).1).prime
  have h := prod_primes_dvd M hp' hd
  have hprod := (Nat.le_of_dvd hm h).trans hM
  have hcube (p : ℕ) (h : p ∈ S) : n ≤ p^3 := by
    rw [pow_succ,sq]
    exact (Centers.triple_gt (hp _ h) (hp _ h) (hp _ h)).le
  have hl := prod_le_prod hcube
  rw [prod_const,prod_pow] at hl
  have hf := hl.trans (Nat.pow_le_pow_left hprod 3)
  rw [← pow_mul,Nat.pow_le_pow_iff_right hn] at hf
  exact hf

theorem rare_congruence {n A B : ℕ} {S : Finset ℕ} (hn : 1 < n) (hA : A ≤ n^8)
    (hB : B ≤ n^8) (hne : A ≠ B) (hp : ∀ p ∈ S, Admissible n p)
    (he : ∀ p ∈ S, A ≡ B [MOD p]) : S.card ≤ 24 := by
  rcases Nat.lt_or_gt_of_ne hne with h|h
  · exact many_divisors hn (Nat.sub_pos_of_lt h) ((Nat.sub_le B A).trans hB) hp
      (fun p hh => (Nat.modEq_iff_dvd' h.le).mp (he p hh))
  · exact many_divisors hn (Nat.sub_pos_of_lt h) ((Nat.sub_le A B).trans hA) hp
      (fun p hh => (Nat.modEq_iff_dvd' h.le).mp (he p hh).symm)

theorem ticket_size {X : Finset ℕ} {n U : ℕ} {z : Ticket}
    (hn : 1 < n) (hp : ∀ p ∈ X, Admissible n p)
    (hl : ∀ p ∈ X, U < p) (hz : z ∈ tickets (edges X) U) :
    num z ≤ n^4 ∧ den z ≤ n^4 := by
  obtain ⟨⟨⟨he,hf⟩,_⟩,ha,hb⟩ := mem_tickets.mp hz
  have hbnd (e : Edge) (h : e ∈ edges X) : side e ≤ n^2 := by
    obtain ⟨⟨hx,hy⟩,_⟩ := mem_edges.mp h
    rw [sq]
    exact Nat.mul_le_mul (hp _ hx).2.2 (hp _ hy).2.2
  have h : U ≤ n :=
    (hl _ (mem_edges.mp he).1.1).le.trans (hp _ (mem_edges.mp he).1.1).2.2
  constructor
  · calc
      num z ≤ n*n^2+n*n^2 :=
        Nat.add_le_add (Nat.mul_le_mul (ha.2.trans h) (hbnd _ hf))
          (Nat.mul_le_mul (hb.2.trans h) (hbnd _ he))
      _ = 2*n^3 := by ring
      _ ≤ n*n^3 := Nat.mul_le_mul_right _ hn
      _ = n^4 := by ring
  · refine (Nat.mul_le_mul (hbnd _ he) (hbnd _ hf)).trans ?_
    rw [← pow_add]

theorem off_diagonal_fiber {X S : Finset ℕ} {n U : ℕ} {z t : Ticket}
    (hn : 1 < n) (hp : ∀ p ∈ X, Admissible n p)
    (hl : ∀ p ∈ X, U < p) (hz : z ∈ tickets (edges X) U) (ht : t ∈ tickets (edges X) U)
    (hne : ¬same z t) (hs : ∀ p ∈ S, Admissible n p)
    (he : ∀ r ∈ S, num z * den t ≡ num t * den z [MOD r]) : S.card ≤ 24 := by
  obtain ⟨hnz,hdz⟩ := ticket_size hn hp hl hz
  obtain ⟨hnt,hdt⟩ := ticket_size hn hp hl ht
  have h : n^4*n^4=n^8 := (pow_add n 4 4).symm
  exact rare_congruence hn ((Nat.mul_le_mul hnz hdt).trans h.le)
    ((Nat.mul_le_mul hnt hdz).trans h.le) hne hs he

#print axioms many_divisors
#print axioms off_diagonal_fiber
end Erdos688.Pack
