import OverlapMoment

/-!
# Coincidencia de las redundancias de grupos de primos

El límite de la distancia depende de dos errores. La pérdida total de
cobertura controla los puntos que usan las dos familias. El otro término
solo depende de los tamaños y las masas, incluidos los redondeos del CRT.
-/
namespace Erdos688.Sync
open Finset Window Energy Redundancy

theorem weight_nonneg (S : Finset ℕ) : 0 ≤ weight S := by
  exact sum_nonneg fun _ _ => by positivity

theorem weight_mono {S T : Finset ℕ} (h : S ⊆ T) : weight S ≤ weight T :=
  sum_le_sum_of_subset_of_nonneg h (by intros; positivity)

theorem diag_mono {S T : Finset ℕ} (h : S ⊆ T) : diag S ≤ diag T :=
  sum_le_sum_of_subset_of_nonneg h (by intros; positivity)

theorem diag_cost (S T : Finset ℕ) (s t : ℝ) :
    0 ≤ t^2*diag S+s^2*diag T-2*s*t*diag (S ∩ T) := by
  have hs := mul_le_mul_of_nonneg_left (diag_mono (inter_subset_left (s₁:=S) (s₂:=T)))
    (sq_nonneg t)
  have ht := mul_le_mul_of_nonneg_left (diag_mono (inter_subset_right (s₁:=S) (s₂:=T)))
    (sq_nonneg s)
  have hi : 0 ≤ diag (S ∩ T) := sum_nonneg fun _ _ => sq_nonneg _
  linarith only [hs,ht,mul_nonneg (sq_nonneg (s-t)) hi]

noncomputable def gap (n : ℕ) (S T : Finset ℕ) (a : ℕ → ℕ) : ℝ :=
  ∑ m ∈ interval n, (weight T*charge S a m - weight S*charge T a m)^2

theorem gap_expand (n : ℕ) (S T : Finset ℕ) (a : ℕ → ℕ) :
    gap n S T a = weight T^2 * cross n S S a + weight S^2 * cross n T T a -
      (2*weight S*weight T) * cross n S T a := by
  unfold gap cross
  simp only [mul_sum, ← sum_add_distrib, ← sum_sub_distrib]
  exact sum_congr rfl fun _ _ => by ring

/-- S y T pueden coincidir en cualquier parte, incluso en todos sus primos. -/
theorem finite_sync {P S T : Finset ℕ} (n : ℕ) (a : ℕ → ℕ)
    (hP : ∀ p ∈ P, p.Prime) (hs : S ⊆ P) (ht : T ⊆ P) :
    gap n S T a ≤ (weight T*S.card+weight S*T.card)^2 +
      2*weight S*weight T*(lost n P a:ℝ) := by
  have hp (p) (h : p ∈ S) := hP p (hs h)
  have hq (q) (h : q ∈ T) := hP q (ht h)
  have hx := mul_le_mul_of_nonneg_left (cross_upper n a hp hp) (sq_nonneg (weight T))
  have hy := mul_le_mul_of_nonneg_left (cross_upper n a hq hq) (sq_nonneg (weight S))
  simp only [inter_self] at hx hy
  have hz := mul_le_mul_of_nonneg_left (cross_lower n a hP hs ht)
    (show 0 ≤ 2*weight S*weight T from
     mul_nonneg (mul_nonneg (by norm_num) (weight_nonneg S)) (weight_nonneg T))
  have hd := mul_nonneg (Nat.cast_nonneg (α:=ℝ) n) (diag_cost S T (weight S) (weight T))
  rw [gap_expand]
  linarith only [hx,hy,hz,hd]

/-- En masas de tamaño positivo, la distancia tiene una cota normalizada. -/
theorem normalized_sync {P S T : Finset ℕ} (n : ℕ) (a : ℕ → ℕ)
    (hP : ∀ p ∈ P, p.Prime) (hs : S ⊆ P) (ht : T ⊆ P)
    (hS : 0 < weight S) (hT : 0 < weight T) :
    (∑ m ∈ interval n, (charge S a m/weight S - charge T a m/weight T)^2) ≤
      ((S.card:ℝ)/weight S + (T.card:ℝ)/weight T)^2 +
      2*(lost n P a:ℝ)/(weight S*weight T) := by
  apply (mul_le_mul_iff_right₀ (sq_pos_of_pos (mul_pos hS hT))).mp
  convert finite_sync n a hP hs ht using 1
  · rw [mul_sum]
    exact sum_congr rfl fun _ _ => by field_simp
  · field_simp

#print axioms gap_expand
#print axioms finite_sync
#print axioms normalized_sync
end Erdos688.Sync
