import MixTest

/-!
# Condiciones numéricas para la escala de dos franjas

Con P positivo, S contenido por debajo de 2P y T de masa al menos 1/10,
se reserva una mitad del cruce para el error del traslado. Se puede
reservar otra mitad del saldo para el recorte de grados.
-/

namespace Erdos688.Mix
open Finset Sync

theorem mass_floor {S : Finset ℕ} {P : ℝ} (_hp : 0 < P)
    (hs : ∀ p ∈ S, 0 < p) (hu : ∀ p ∈ S, (p:ℝ) ≤ 2*P) :
    (S.card:ℝ) / (2*P) ≤ weight S := by
  calc
    _ = ∑ _p ∈ S, (2*P)⁻¹ := by rw [sum_const, nsmul_eq_mul, div_eq_mul_inv]
    _ ≤ _ := by
      refine sum_le_sum fun p h => ?_
      have hx : 0 < (p:ℝ) := by exact_mod_cast hs p h
      simpa only [one_div] using one_div_le_one_div_of_le hx (hu p h)

theorem round_scale {h : ℕ} {S T : Finset ℕ} {P : ℝ}
    (hp : 0 < P) (hs : ∀ p ∈ S, 0 < p) (hu : ∀ p ∈ S, (p:ℝ) ≤ 2*P)
    (ht : 1/10 ≤ weight T) (hh : 40 * P * T.card ≤ (h:ℝ)) :
    (S.card:ℝ) * T.card ≤ h *
      (weight S * weight T - (S.card / (80*P) + S.card / (80*P))) := by
  have ha := mass_floor hp hs hu
  have hm := mul_le_mul ha ht (by norm_num) ((by positivity : 0 ≤ (S.card:ℝ)/(2*P)).trans ha)
  calc
    _ = 40 * P * T.card * ((S.card:ℝ) / (40 * P)) := by field_simp
    _ ≤ h * ((S.card:ℝ) / (40 * P)) := mul_le_mul_of_nonneg_right hh (by positivity)
    _ ≤ _ := by
      apply mul_le_mul_of_nonneg_left _ (Nat.cast_nonneg _)
      rw [le_sub_iff_add_le]
      apply le_trans _ hm
      exact le_of_eq (by field_simp; ring)

theorem side_cost {n : ℕ} {T : Finset ℕ}
    (hn : 0 < (n:ℝ)) (ht : weight T ≤ 1) (hs : (T.card:ℝ)^2 ≤ n) :
    8 / (n:ℝ) * (n * weight T^2 + (T.card:ℝ)^2) ≤ 16 := by
  have h0 : 0 ≤ weight T := sum_nonneg fun _ _ => by positivity
  have hw : weight T^2 ≤ 1 := by simpa using pow_le_pow_left₀ h0 ht 2
  calc
    _ ≤ 8 / (n:ℝ) * (n * (1:ℝ) + n) :=
      mul_le_mul_of_nonneg_left
        (add_le_add (mul_le_mul_of_nonneg_left hw hn.le) hs) (by positivity)
    _ = _ := by field_simp; ring

theorem trim_scale {n : ℕ} {S T : Finset ℕ} {P : ℝ}
    (hn : 0 < (n:ℝ)) (hp : 0 < P) (ht : weight T ≤ 1)
    (hs : (T.card:ℝ)^2 ≤ n) (hm : 1740800 * P^2 ≤ n) :
    (8 / (n:ℝ) * (2*(S.card:ℝ)^2)) *
      (8 / (n:ℝ) * (n * weight T^2 + (T.card:ℝ)^2) + 1) ≤
        ((S.card:ℝ) / (80*P))^2 := by
  calc
    _ ≤ (8 / (n:ℝ) * (2*(S.card:ℝ)^2)) * (16 + 1) :=
      mul_le_mul_of_nonneg_left (add_le_add (side_cost hn ht hs) le_rfl) (by positivity)
    _ = (1740800 * P^2 / n) * ((S.card:ℝ) / (80*P))^2 := by field_simp; ring
    _ ≤ _ := mul_le_of_le_one_left (sq_nonneg _) ((div_le_one hn).mpr hm)

#print axioms mass_floor
#print axioms round_scale
#print axioms side_cost
#print axioms trim_scale

end Erdos688.Mix
