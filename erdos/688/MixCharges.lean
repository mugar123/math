import MixHolder
import OverlapMoment

/-!
# Cobrar la diagonal del segundo grado en el cruce

La primera función puede ser un recorte del grado de S. La segunda
se sustituye por cero donde la primera es cero. En los demás puntos,
el segundo grado completo está pagado por el exceso en S ∪ T.
-/

namespace Erdos688.Mix
open Finset Energy Sync

def kept (x y : ℕ) : ℕ := if x = 0 then 0 else y

theorem kept_le {S T : Finset ℕ} (hd : Disjoint S T) (a : ℕ → ℕ) (i x : ℕ)
    (hx : x ≤ degree S a i) :
    (kept x (degree T a i) : ℝ) ≤ charge (S ∪ T) a i := by
  have he : degree (S ∪ T) a i = degree S a i + degree T a i := by
    simpa [disjoint_iff_inter_eq_empty.mp hd, degree] using degree_add S T a i
  rw [Sync.charge, he, Nat.cast_le]
  unfold kept
  split <;> omega

theorem kept_square (x y : ℕ) : (kept x y : ℝ)^2 ≤ (pairs y : ℝ) + kept x y := by
  have hy : (y : ℝ)^2 = (pairs y : ℝ) + y := by
    cases y with
    | zero => simp [pairs]
    | succ y => simp [pairs, Nat.cast_add]; ring
  unfold kept
  split
  · simp
  · exact hy.le

theorem mixed {S T I : Finset ℕ} (hd : Disjoint S T) (a : ℕ → ℕ)
    {w : ℕ → ℝ} (hw : ∀ i ∈ I, 0 ≤ w i)
    {x : ℕ → ℕ} (hx : ∀ i ∈ I, x i ≤ degree S a i) :
    (∑ i ∈ I, w i * ((x i:ℝ) * degree T a i))^3 ≤
      (∑ i ∈ I, w i * (x i:ℝ)^3) *
        ((∑ i ∈ I, w i * (pairs (degree T a i):ℝ)) +
          ∑ i ∈ I, w i * charge (S ∪ T) a i) *
        (∑ i ∈ I, w i * charge (S ∪ T) a i) := by
  let z := fun i => (kept (x i) (degree T a i) : ℝ)
  let A := ∑ i ∈ I, w i * (x i:ℝ)^3
  let P := ∑ i ∈ I, w i * (pairs (degree T a i):ℝ)
  let C := ∑ i ∈ I, w i * charge (S ∪ T) a i
  have he : (∑ i ∈ I, w i * ((x i:ℝ) * degree T a i)) =
      ∑ i ∈ I, w i * ((x i:ℝ) * z i) := by
    apply sum_congr rfl
    intro i _
    by_cases h : x i = 0 <;> simp [h,z,kept]
  have h₁ : ∑ i ∈ I, w i * z i ≤ C :=
    sum_le_sum fun i hi =>
      mul_le_mul_of_nonneg_left (kept_le hd a i _ (hx i hi)) (hw i hi)
  have h₂ : ∑ i ∈ I, w i * z i ^ 2 ≤ P + C := by
    refine le_trans ?_ (add_le_add le_rfl h₁)
    unfold P
    rw [← sum_add_distrib]
    refine sum_le_sum fun i hi => ?_
    rw [← mul_add]
    exact mul_le_mul_of_nonneg_left (kept_square _ _) (hw i hi)
  have hA : 0 ≤ A := sum_nonneg fun i hi => mul_nonneg (hw i hi) (by positivity)
  have hP : 0 ≤ P := sum_nonneg fun i hi => mul_nonneg (hw i hi) (Nat.cast_nonneg _)
  have hZ : 0 ≤ ∑ i ∈ I, w i * z i :=
    sum_nonneg fun i hi => mul_nonneg (hw i hi) (Nat.cast_nonneg _)
  rw [he]
  refine (product_cube I w (fun i => (x i:ℝ)) z hw
    (fun _ _ => Nat.cast_nonneg _) (fun _ _ => Nat.cast_nonneg _)).trans ?_
  exact mul_le_mul (mul_le_mul_of_nonneg_left h₂ hA) h₁ hZ
    (mul_nonneg hA (add_nonneg hP (hZ.trans h₁)))

#print axioms kept_le
#print axioms kept_square
#print axioms mixed

end Erdos688.Mix
