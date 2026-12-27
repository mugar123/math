import DensePrime

/-!
# Los dos niveles con los parámetros de C-20

El resultado decide qué estimación se requiere en cada término del
polinomio y establece que el primo final queda determinado por el módulo.
La estimación de distribución sobre estos soportes no se presupone aquí.
-/
namespace Erdos688.Dense
open Real

variable {x H v : ℝ} {e d q p m : ℕ}

def Term (x H v : ℝ) (d : ℕ) : Prop :=
  Envelope (x^((H-v)/2)) (x^width) (x^(gap-width)) d

structure Scale (x H v : ℝ) (q : ℕ) : Prop where
  size : 1 < x
  lower : 499/1000 ≤ H
  top : H ≤ 1/2
  left : first < v
  right : v ≤ last
  label : (q:ℝ) = x^v
  prime : q.Prime

theorem power_square (hx : 0 < x) (t : ℝ) : (x^t)^2 = x^(t+t) := by
  rw [sq,rpow_add hx]

theorem Scale.normal (h : Scale x H v q) : (q:ℝ)*(x^((H-v)/2))^2 = x^H := by
  have hx := zero_lt_one.trans h.size
  rw [h.label,power_square hx,← rpow_add hx,show v+((H-v)/2+(H-v)/2) = H by ring]

theorem Scale.last_factor (h : Scale x H v q) : (q:ℝ)^2 ≤ x^gap*x^H := by
  have hx := zero_lt_one.trans h.size
  rw [h.label,power_square hx,← rpow_add hx]
  apply rpow_le_rpow_of_exponent_le h.size.le
  linarith only [h.lower,h.right,admissible.2.2.2.2]

theorem Scale.separate (h : Scale x H v q) :
    x^((H-v)/2) < (q:ℝ) ∧ x^(gap-width)*(x^((H-v)/2)*x^width) < (q:ℝ)^2 := by
  have hx := zero_lt_one.trans h.size
  rw [h.label,power_square hx,← rpow_add hx,← rpow_add hx]
  have hv := h.left
  unfold first at hv
  constructor <;> apply rpow_lt_rpow_of_exponent_lt h.size
  · linarith only [hv,h.top]
  unfold gap
  linarith only [hv,h.top]

theorem strip_control (h : Scale x H v q) (he : Term x H v e) (hd : Term x H v d) :
    let m := q*Nat.lcm e d
    (m:ℝ) ≤ x^H ∨ ((m:ℝ) ≤ x^(H+2*width) ∧ Spread (x^gap) m) := by
  have hx := zero_lt_one.trans h.size
  have hC := Real.one_le_rpow h.size.le admissible.1.le
  have hY : x^(gap-width)*x^width = x^gap := by rw [←rpow_add hx,sub_add_cancel]
  have hb : x^(H+2*width) = x^H*(x^width)^2 := by
    rw [two_mul,rpow_add hx,power_square hx]
  dsimp only
  rw [hb]
  exact square_support hd he hC hY h.prime.pos h.normal.le h.last_factor

theorem strip_last (h : Scale x H v q) (he : Term x H v e) (hd : Term x H v d)
    (hp : p.Prime) (hm : p ∣ q*Nat.lcm e d) : p ≤ q := by
  rcases hp.dvd_or_dvd hm with hpq|hdiv
  · exact Nat.le_of_dvd h.prime.pos hpq
  exact (dominant hd he h.separate.1 h.separate.2 hp hdiv).le

def Ending (x H : ℝ) (q m : ℕ) : Prop :=
  ∃ (v : ℝ) (e d : ℕ), Scale x H v q ∧ Term x H v e ∧ Term x H v d ∧ m = q*Nat.lcm e d

theorem unique_end (hp : Ending x H p m) (hq : Ending x H q m) : p = q := by
  obtain ⟨v,e,d,hp,he,hd,hm⟩ := hp
  obtain ⟨v',e',d',hq,he',hd',hm'⟩ := hq
  have hm₁ : p ∣ m := hm ▸ dvd_mul_right p (Nat.lcm e d)
  have hm₂ : q ∣ m := hm' ▸ dvd_mul_right q (Nat.lcm e' d')
  rw [hm'] at hm₁
  rw [hm] at hm₂
  exact le_antisymm (strip_last hq he' hd' hp.prime hm₁) (strip_last hp he hd hq.prime hm₂)

#print axioms strip_control
#print axioms strip_last
#print axioms unique_end
end Erdos688.Dense
