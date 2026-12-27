import Redundancy
import Dyadic

/-!
# Erdős 688 · Una pérdida incondicional en el recuento de clases

En la banda entre y = ⌊n^(9/25)⌋ y 2y se fuerzan incidencias dobles.
Tres primos distintos solo pueden compartir una posición. El argumento
de segundo momento ya obliga a perder al menos n^(23/25)/(768 log n)
incidencias en el conteo de la unión. La cota es sublineal.
-/

open Filter
namespace Erdos688.Redundancy
open PrimeBridge Peak Finset

theorem min_square {t w s : ℕ} (ht : t^2 ≤ w * (s^3 + 2*t)) :
    (min t (s^3))^2 ≤ 3*w*s^3 := by
  rcases Nat.le_total t (s^3) with h | h
  · rw [min_eq_left h]
    refine ht.trans ((Nat.mul_le_mul_left w (show s^3 + 2*t ≤ 3*s^3 by omega)).trans ?_)
    exact le_of_eq (by ring)
  · rw [min_eq_right h]
    by_cases hz : t = 0
    · simp [Nat.eq_zero_of_le_zero (by omega : s^3 ≤ 0)]
    · have h' := ht.trans (Nat.mul_le_mul_left w (show s^3 + 2*t ≤ 3*t by omega))
      have h₁ : t ≤ 3*w := Nat.le_of_mul_le_mul_right
        (show t*t ≤ 3*w*t by nlinarith only [h']) (Nat.pos_of_ne_zero hz)
      rw [pow_two]
      exact Nat.mul_le_mul_right _ (h.trans h₁)

theorem finite_loss (n y s t w : ℕ) (hn : 0 < n) (hy : 8*y^2 ≤ n) (hs : n ≤ s*y^2)
    (ht : s*(s-1)*(n / (4*y^2)) ≤ t)
    (hw : t^2 ≤ w * (s^3 + 2*t)) :
    n^2 * s ≤ 768 * w * y^4 := by
  have hy' : 0 < y^2 := by
    by_contra! h
    rw [show y^2 = 0 by omega, Nat.mul_zero] at hs
    omega
  have hs' : 8 ≤ s := Nat.le_of_mul_le_mul_right (hy.trans hs) hy'
  have hf : n ≤ 8*y^2*(n / (4*y^2)) := by
    have hu := Nat.mod_lt n (show 0 < 4*y^2 by omega)
    have he := Nat.mod_add_div n (4*y^2)
    rw [show 8*y^2 = 2*(4*y^2) by ring, Nat.mul_assoc]
    omega
  have hlo : s^2*n ≤ 16*y^2*t := by
    calc
      _ ≤ (2*(s*(s-1))) * (8*y^2*(n / (4*y^2))) :=
        Nat.mul_le_mul (by
          rw [Nat.mul_sub, Nat.mul_one]
          nlinarith [Nat.sub_add_cancel (show s ≤ s*s by nlinarith)]) hf
      _ = 16*y^2*(s*(s-1)*(n / (4*y^2))) := by ring
      _ ≤ _ := Nat.mul_le_mul_left _ ht
  have hlo' : s^2*n ≤ 16*y^2*s^3 := by
    calc
      _ ≤ s^2*(s*y^2) := Nat.mul_le_mul_left _ hs
      _ = y^2*s^3 := by ring
      _ ≤ _ := by rw [Nat.mul_assoc]; omega
  have hboth : s^2*n ≤ 16*y^2*(min t (s^3)) := by
    rcases Nat.le_total t (s^3) with h | h
    · rwa [min_eq_left h]
    · rwa [min_eq_right h]
  apply Nat.le_of_mul_le_mul_left _ (show 0 < s^3 by positivity)
  calc
    _ = (s^2*n)^2 := by ring
    _ ≤ (16*y^2*(min t (s^3)))^2 := Nat.pow_le_pow_left hboth 2
    _ = (16*y^2)^2 * (min t (s^3))^2 := by ring
    _ ≤ (16*y^2)^2 * (3*w*s^3) := Nat.mul_le_mul_left _ (min_square hw)
    _ = _ := by ring

theorem real_loss {n y s w : ℕ} (hn : 1 < n) (hy : 0 < y)
    (hu : (y:ℝ) ≤ (n:ℝ)^((9:ℝ)/25)) (hs : (y:ℝ) / Real.log n ≤ s)
    (hw : n^2 * s ≤ 768 * w * y^4) :
    (n:ℝ)^((23:ℝ)/25) / (768 * Real.log (n:ℝ)) ≤ w := by
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  have hn₀ := zero_lt_one.trans hn'
  have hl := Real.log_pos hn'
  have hy' : 0 < (y:ℝ) := Nat.cast_pos.mpr hy
  have h₁ : (n:ℝ)^2 * s ≤ 768 * w * (y:ℝ)^4 := by exact_mod_cast hw
  have h₂ : (n:ℝ)^2 ≤ 768 * (w:ℝ) * (y:ℝ)^3 * Real.log n := by
    apply le_of_mul_le_mul_right _ hy'
    calc
      _ ≤ (n:ℝ)^2 * (s * Real.log n) :=
        mul_le_mul_of_nonneg_left ((div_le_iff₀ hl).mp hs) (by positivity)
      _ = ((n:ℝ)^2 * s) * Real.log n := by ring
      _ ≤ _ := (mul_le_mul_of_nonneg_right h₁ hl.le).trans (by ring_nf; exact le_rfl)
  apply (div_le_iff₀ (by positivity)).mpr
  apply le_of_mul_le_mul_right _ (show 0 < ((n:ℝ)^((9:ℝ)/25))^3 by positivity)
  calc
    _ = (n:ℝ)^2 := by
      rw [← Real.rpow_mul_natCast hn₀.le, ← Real.rpow_add hn₀]
      norm_num
    _ ≤ 768 * (w:ℝ) * (y:ℝ)^3 * Real.log n := h₂
    _ ≤ 768 * (w:ℝ) * ((n:ℝ)^((9:ℝ)/25))^3 * Real.log n := by gcongr
    _ = _ := by ring

theorem eventually_lost :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ,
      (n:ℝ)^((23:ℝ)/25) / (768 * Real.log (n:ℝ)) ≤ (Rows.redundancy n a : ℝ) := by
  filter_upwards [eventually_gt_atTop (1:ℕ), eventually_admissible, eventually_card_lower,
    eventually_square_le, eventually_card_square] with n hn had hs hy hns a
  have hn' : 0 < n := by omega
  have hp : 0 < y n := by
    by_contra! h
    simp [show y n = 0 by omega] at hns
    omega
  have ht := T_lower (y:=y n) a had fun p h => ((mem_S n p).mp h).1.2
  exact real_loss hn hp (y_le n) hs
    (finite_loss n _ _ _ _ hn' hy hns ht (T_sq_le a had))

theorem eventual_capacity_loss :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ,
      (n:ℝ) + (n:ℝ)^((23:ℝ)/25) / (768 * Real.log (n:ℝ)) ≤
        (capacity n:ℝ) + (holes n a).length := by
  filter_upwards [eventually_lost] with n he a
  refine (add_le_add (le_refl (n:ℝ)) (he a)).trans ?_
  rw [add_comm]
  exact_mod_cast Rows.redundancy_le n a

theorem eventual_cover_capacity :
    ∀ᶠ n : ℕ in atTop, (∃ a : ℕ → ℕ, Covers n a) →
      (n:ℝ) + (n:ℝ)^((23:ℝ)/25) / (768 * Real.log (n:ℝ)) ≤ (capacity n:ℝ) := by
  filter_upwards [eventual_capacity_loss] with n he h
  obtain ⟨a,ha⟩ := h
  simpa only [Stair.zero_holes ha, List.length_nil, Nat.cast_zero, add_zero] using he a

#print axioms finite_loss
#print axioms real_loss
#print axioms eventually_lost
#print axioms eventual_capacity_loss
#print axioms eventual_cover_capacity
end Erdos688.Redundancy
