import ShiftChoice

/-!
# Unicidad de la parte de una distancia formada por primos desplazados

El primer factor d puede tener potencias repetidas. La parte lisa
determina con d una distancia que no pertenece a la lista original.
-/
namespace Erdos688.Center.Shift
open Finset Side

def Large (n b z : ℕ) (y : ℝ) (a : ℕ → ℕ) (d : ℕ) : Prop :=
  1 < d ∧ ∀ p : ℕ, p.Prime → p ∣ d → p ∈ moved n b z y a

variable {n b z x p d m d' m' : ℕ} {y : ℝ} {a : ℕ → ℕ}

theorem large_coprime (hd : Large n b z y a d) (hm : Smooth y m) :
    d.Coprime m := by
  apply Nat.coprime_of_dvd
  intro p hp hpd hpm
  have ht := (mem_moved.mp (hd.2 p hp hpd)).1.1
  exact (Nat.lt_of_floor_lt ht).not_ge (hm p hp hpm)

theorem product_unique (hd : Large n b z y a d) (hm : Smooth y m)
    (hd' : Large n b z y a d') (hm' : Smooth y m') (h : d*m=d'*m') :
    d = d' ∧ m = m' := by
  have h₁ := (large_coprime hd hm').dvd_of_dvd_mul_right
    (show d ∣ d'*m' by rw [←h]; exact dvd_mul_right _ _)
  have h₂ := (large_coprime hd' hm).dvd_of_dvd_mul_right
    (show d' ∣ d*m by rw [h]; exact dvd_mul_right _ _)
  have he := Nat.dvd_antisymm h₁ h₂
  rw [←he] at h
  exact ⟨he,Nat.eq_of_mul_eq_mul_left (Nat.zero_lt_of_lt hd.1) h⟩

theorem product_new (hd : Large n b z y a d) (m r : ℕ) :
    d*m ∉ forced n y r := by
  obtain ⟨p,hp,hpd⟩ := Nat.exists_prime_and_dvd (show d ≠ 1 from hd.1.ne')
  obtain ⟨⟨hl,_⟩,_,_,hu,_⟩ := mem_moved.mp (hd.2 p hp hpd)
  exact fun h => avoids h hp hl hu (hpd.trans (dvd_mul_right _ _))

theorem product_divisor (hd : Large n b z y a d) (hm : Smooth y m)
    (hp : p ∈ eligible n ⌊y⌋₊) (hdiv : p ∣ d*m) :
    p ∈ moved n b z y a := by
  obtain ⟨hr,hp⟩ := mem_filter.mp hp
  rcases hp.dvd_or_dvd hdiv with h|h
  · exact hd.2 p hp h
  exact False.elim ((Nat.lt_of_floor_lt (mem_Ioc.mp hr).1).not_ge (hm p hp h))

theorem product_disjoint (hn : 8 ≤ n) (hb : b ≤ n) (hd : Large n b z y a d)
    (hx : distance b x = d*m) : x ∉ exposed n b y := by
  intro he
  have h := (exposed_spec hn hb he).2.2
  rw [hx] at h
  exact h.elim (product_new hd m _) (product_new hd m _)

theorem product_high (hd : Large n b z y a d) (hm : Smooth y m)
    (hx : distance b x = d*m) (hr : ¬rescued n b z y a x)
    (hh : hit n b z y a x) : ∃ p ∈ high n n, a p % p = x % p := by
  obtain ⟨p,hp,he⟩ := hh
  by_cases hu : p ≤ n/4
  · rcases plan_changed hp hu he with h|h
    · exact False.elim (hr ⟨p,h⟩)
    have hdiv := hit_dvd h
    rw [hx] at hdiv
    have hc := (mem_moved.mp (product_divisor hd hm hp hdiv)).2.2
    have hl := hc.1
    rw [plan,ite_eq_right (fun g => (not_lt.mpr hl) g.1)] at he
    exact False.elim (hc.2.2 (he.trans h.symm))
  obtain ⟨hh,hpr⟩ := mem_filter.mp hp
  refine ⟨p,mem_high.mpr ⟨lt_of_not_ge hu,(mem_Ioc.mp hh).2,hpr⟩,?_⟩
  simpa [plan,hu] using he

#print axioms large_coprime
#print axioms product_unique
#print axioms product_disjoint
#print axioms product_high
end Erdos688.Center.Shift
