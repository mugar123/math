import DenseMargin
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Data.Nat.GCD.Basic
import Mathlib.Tactic.Positivity

/-!
# Divisores densos y estabilidad ante productos

La definición usa todo R real entre 1 e Yd, como la densidad simple
de Polymath. No hace falta suponer que los enteros sean libres de cuadrados.
-/
namespace Erdos688.Dense

def Spread (Y : ℝ) (d : ℕ) : Prop :=
  1 ≤ Y ∧ 0 < d ∧ ∀ R : ℝ, 1 ≤ R → R ≤ Y*d →
    ∃ r : ℕ, r ∣ d ∧ (r:ℝ) ≤ R ∧ R ≤ Y*r

variable {Y Y' C : ℝ} {d e l : ℕ}

theorem spread_one (h : 1 ≤ Y) : Spread Y 1 := by
  refine ⟨h,by decide,fun R hl hr => ⟨1,dvd_refl 1,?_,hr⟩⟩
  simpa only [Nat.cast_one] using hl

theorem spread_mul (hd : Spread Y d) (hl : 0 < l) (hu : (l:ℝ) ≤ Y*d) :
    Spread Y (d*l) := by
  refine ⟨hd.1,Nat.mul_pos hd.2.1 hl,?_⟩
  intro R hR htop
  by_cases h : R ≤ Y*d
  · obtain ⟨r,hr,h₁,h₂⟩ := hd.2.2 R hR h
    exact ⟨r,hr.trans (dvd_mul_right _ _),h₁,h₂⟩
  have hp : (0:ℝ) < l := Nat.cast_pos.mpr hl
  have hlo : 1 ≤ R/l := (one_le_div hp).mpr (hu.trans (le_of_not_ge h))
  have hhi : R/l ≤ Y*d := by
    rw [div_le_iff₀ hp]
    simpa only [Nat.cast_mul,←mul_assoc] using htop
  obtain ⟨r,hr,h₁,h₂⟩ := hd.2.2 (R/l) hlo hhi
  refine ⟨r*l,mul_dvd_mul hr (dvd_refl l),?_,?_⟩
  · rw [Nat.cast_mul]
    exact (le_div_iff₀ hp).mp h₁
  rw [Nat.cast_mul,←mul_assoc]
  exact (div_le_iff₀ hp).mp h₂

theorem spread_divisor (hd : Spread Y' d) (he : e ∣ d)
    (hc : 1 ≤ C) (hsize : (d:ℝ) ≤ (e:ℝ)*C) (hY : Y'*C = Y) :
    Spread Y e := by
  have he0 := Nat.pos_of_dvd_of_pos he hd.2.1
  have hy : 1 ≤ Y := hY ▸ one_le_mul_of_one_le_of_one_le hd.1 hc
  refine ⟨hy,he0,?_⟩
  intro R hR ht
  rcases le_total (e:ℝ) R with h|h
  · exact ⟨e,dvd_refl _,h,ht⟩
  have htop : R ≤ Y'*d := h.trans ((Nat.cast_le.mpr (Nat.le_of_dvd hd.2.1 he)).trans
    (le_mul_of_one_le_left (Nat.cast_nonneg _) hd.1))
  obtain ⟨r,hr,h₁,h₂⟩ := hd.2.2 R hR htop
  obtain ⟨c,hc'⟩ := he
  have hc0 : 0 < c := Nat.pos_of_dvd_of_pos (hc' ▸ dvd_mul_left c e : c ∣ d) hd.2.1
  have hcl : (c:ℝ) ≤ C := by
    rw [hc',Nat.cast_mul] at hsize
    exact le_of_mul_le_mul_left hsize (Nat.cast_pos.mpr he0)
  rw [hc'] at hr
  obtain ⟨u,v,hu,hv,heq⟩ := Nat.dvd_mul.mp hr
  have hv0 := Nat.pos_of_dvd_of_pos hv hc0
  have hvC := (Nat.cast_le.mpr (Nat.le_of_dvd hc0 hv) : (v:ℝ) ≤ c).trans hcl
  rw [←heq,Nat.cast_mul] at h₁ h₂
  refine ⟨u,hu,(le_mul_of_one_le_right (Nat.cast_nonneg _) (Nat.one_le_cast.mpr hv0)).trans h₁,?_⟩
  calc
    R ≤ Y'*(u*v) := h₂
    _ ≤ Y'*(u*C) := mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hvC
      (Nat.cast_nonneg _)) (zero_le_one.trans hd.1)
    _ = Y*u := by rw [←hY,mul_comm (u:ℝ),mul_assoc]

theorem spread_lcm (he : Spread Y e) (hd : 0 < d) (hde : d ≤ e) :
    Spread Y (Nat.lcm e d) := by
  have he0 := he.2.1
  obtain ⟨l,h⟩ := Nat.dvd_lcm_left e d
  have hl := Nat.lcm_pos he0 hd
  rw [h] at hl ⊢
  have hdiv := Nat.lcm_dvd_mul e d
  rw [h] at hdiv
  have hld := (Nat.mul_dvd_mul_iff_left he0).mp hdiv
  have hl0 := Nat.pos_of_dvd_of_pos (dvd_mul_left l e) hl
  exact spread_mul he hl0 ((Nat.cast_le.mpr ((Nat.le_of_dvd hd hld).trans hde)).trans
    (le_mul_of_one_le_left (Nat.cast_nonneg _) he.1))

#print axioms spread_mul
#print axioms spread_divisor
#print axioms spread_lcm
end Erdos688.Dense
