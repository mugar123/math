import RecoverMix

/-!
# Comparación al detener las actualizaciones

La derivada de log(2+f) se expresa por su cociente. La condición de
parada se exige contra toda elección de clases. Una prueba puntual
con las dos anclas da después la estimación de (6) de B-190.
-/

namespace Erdos688.Recover
open Finset Window Sync Redundancy
open Energy (degree)

noncomputable def total (n : ℕ) (T : Batch) (f : ℕ → ℕ → ℝ) : ℝ :=
  ∑ j ∈ T.ids, ∑ x ∈ interval n, T.mass j x * f j x

/-- El valor e mide el error en sumas sin dividir por n.
Sobre una pareja de peso positivo basta que el perfil acierte una vez. -/
def Sampled (n : ℕ) (P : Finset ℕ) (a : ℕ → ℕ) (T : Batch) (e : ℝ) : Prop :=
  (∀ j ∈ T.ids, ∀ x ∈ interval n, 0 ≤ T.mass j x ∧
    (0 < T.mass j x → 0 < degree P a x)) ∧
  together n P P a - e ≤ total n T (fun _ _ => 1) ∧
  total n T (fun _ x => 1 / (degree P a x : ℝ)) ≤ lost n P a + e

def Stationary (n : ℕ) (P : Finset ℕ) (T : Batch) (B : Blend) (e : ℝ) : Prop :=
  ∀ y : ℕ → ℕ, total n T (fun j x =>
    (rest P T j y x - mixed P T B j x) / (2 + mixed P T B j x)) ≤ e

/-- Consulta con las dos anclas excluidas. -/
noncomputable def testPay (n : ℕ) (P : Finset ℕ) (a : ℕ → ℕ)
    (T : Batch) (y : ℕ → ℕ) : ℝ :=
  total n T (fun j x => rest P T j y x / degree P a x)

theorem mean_test (n : ℕ) (P : Finset ℕ) (a : ℕ → ℕ) (T : Batch) (B : Blend) :
    mean B (fun i => testPay n P a T (B.pick i)) =
      total n T (fun j x => mixed P T B j x / degree P a x) := by
  unfold testPay total
  rw [mean_sum]
  apply sum_congr rfl
  intro j _
  rw [mean_sum]
  apply sum_congr rfl
  intro x _
  rw [mean_mul]
  simp only [mixed, mean, mul_div_assoc, sum_div]

theorem two_anchors {d z f : ℝ} (hd : 0 < d) (hz : d ≤ 2 + z) (hf : 0 ≤ f) :
    1 - 2 * (1/d) - (z-f)/(2+f) ≤ f/d := by
  have hf' : 0 < 2+f := by positivity
  field_simp
  nlinarith only [sq_nonneg (d-(2+f)), mul_nonneg hd.le (sub_nonneg.mpr hz)]

theorem test_lower {n : ℕ} {P : Finset ℕ} {a : ℕ → ℕ}
    {T : Batch} {B : Blend} {e : ℝ} (ht : Sampled n P a T e)
    (hb : Stationary n P T B e) :
    together n P P a - 2 * lost n P a - 4*e ≤
      mean B (fun i => testPay n P a T (B.pick i)) := by
  rw [mean_test]
  have h : total n T (fun _ _ => 1) - 2 * total n T (fun _ x => 1 / (degree P a x : ℝ)) -
      total n T (fun j x => (rest P T j a x - mixed P T B j x) / (2 + mixed P T B j x)) ≤
      total n T (fun j x => mixed P T B j x / degree P a x) := by
    unfold total
    simp only [mul_sum, ← sum_sub_distrib]
    apply sum_le_sum
    intro j hj
    apply sum_le_sum
    intro x hx
    obtain ⟨hm,hd⟩ := ht.1 j hj x hx
    rcases hm.eq_or_lt with he|hl
    · simp [← he]
    have hpos : (0:ℝ) < degree P a x := Nat.cast_pos.mpr (hd hl)
    have hpoint := mul_le_mul_of_nonneg_left
      (two_anchors hpos (omit_two P T j a x) (mixed_nonneg P T B j x)) hl.le
    linarith only [hpoint]
  linarith only [ht.2.1, ht.2.2, hb a, h]

#print axioms mean_test
#print axioms two_anchors
#print axioms test_lower
end Erdos688.Recover
