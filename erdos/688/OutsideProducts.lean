import OutsideResidue

/-!
# Lista de distancias formadas por un cofactor y un primo grande

La familia P puede omitir cualquier primo. Las únicas clases que
todavía pueden acertar en la lista son las excepciones grandes.
-/
namespace Erdos688.Outside
open Finset

abbrev Pair := ℕ × ℕ
def distance (u : Pair) : ℕ := u.1*u.2
def point (r : Bool) (n a : ℕ) (u : Pair) := place r n a (distance u)

structure Valid (r : Bool) (n a Z : ℕ) (P : Finset ℕ) (c : ℕ → ℕ) (u : Pair) : Prop where
  pos : 0 < u.1
  small : u.1 ≤ Z
  large : n < u.2
  prime : u.2.Prime
  inside : distance u ∈ Ioc a (a+n)
  factors : ∀ p ∈ P, p ∣ u.1 → ¬fixedAt r n a p (c p)
  certified : ∀ p ∈ P, p ≤ Z → ¬fixedAt r n a p (c p) → ¬p ∣ u.1 →
    ¬mark r n a p (c p) (distance u)

noncomputable def exceptions (r : Bool) (n a Z : ℕ) (P : Finset ℕ) (c : ℕ → ℕ) := by
  classical
  exact P.filter fun p => Z < p ∧ ¬fixedAt r n a p (c p)

variable {r : Bool} {n a Z p : ℕ} {P : Finset ℕ} {c : ℕ → ℕ} {u u' : Pair}

theorem point_in (hu : Valid r n a Z P c u) : point r n a u ∈ Icc 1 n :=
  place_in hu.inside

theorem point_unique (hz : Z ≤ n) (hu : Valid r n a Z P c u)
    (hu' : Valid r n a Z P c u') (he : point r n a u = point r n a u') :
    u = u' := by
  have hh := place_inj hu.inside hu'.inside he
  unfold distance at hh
  have hl : u.2 ∣ u'.1*u'.2 := hh ▸ dvd_mul_left u.2 u.1
  have hn : ¬u.2 ∣ u'.1 := fun hd =>
    hu.large.not_ge ((Nat.le_of_dvd hu'.pos hd).trans (hu'.small.trans hz))
  have hq := (Nat.prime_dvd_prime_iff_eq hu.prime hu'.prime).mp
    ((hu.prime.dvd_mul.mp hl).resolve_left hn)
  rw [← hq] at hh
  exact Prod.ext (Nat.eq_of_mul_eq_mul_right hu.prime.pos hh) hq

theorem active_large (hu : Valid r n a Z P c u) (hp : p ∈ P) (hpr : p.Prime)
    (hpn : p ≤ n) (he : point r n a u % p = c p % p) :
    p ∈ exceptions r n a Z P c := by
  classical
  have hm := (mark_iff hu.inside).mpr he
  have hs : p ∣ distance u ↔ p ∣ u.1 := by
    refine ⟨fun h => (hpr.dvd_mul.mp h).resolve_right ?_,fun h => dvd_mul_of_dvd_left h _⟩
    intro hd
    exact hu.large.not_ge (((Nat.prime_dvd_prime_iff_eq hpr hu.prime).mp hd) ▸ hpn)
  have hn : ¬fixedAt r n a p (c p) := by
    intro hf
    exact hu.factors p hp (hs.mp ((mark_at_center hf).mp hm)) hf
  have hk : ¬p ∣ u.1 := fun hd =>
    hn ((mark_move (Nat.modEq_zero_iff_dvd.mpr (hs.mpr hd))).mp hm)
  exact mem_filter.mpr ⟨hp,lt_of_not_ge (fun h => hu.certified p hp h hn hk hm),hn⟩

#print axioms point_unique
#print axioms active_large
end Erdos688.Outside
