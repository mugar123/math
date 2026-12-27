import AnchorFibers

/-!
# De una criba para combinaciones lineales a la media de ternas trasladadas

Las sumas son totales en h, no medias. La criba entra como una única
hipótesis sobre las filas centradas, formulada sin mencionar ternas.
Se prueba la versión dual, incluidas las combinaciones con norma cero.
-/
namespace Erdos688.Anchor
open Finset Energy

/-- Suma cuadrática de una combinación lineal de las filas dadas. -/
def QuadraticBound (H : ℕ) (P : Finset ℕ) (g : ℕ → ℕ → ℝ) (D : ℝ) : Prop :=
  ∀ c : ℕ → ℝ, (∑ h ∈ range H, (∑ p ∈ P, c p * g h p)^2) ≤ D * ∑ p ∈ P, c p ^ 2

/-- Dualidad en un espacio euclídeo finito. -/
theorem dual {H : ℕ} {P : Finset ℕ} {g : ℕ → ℕ → ℝ} {D : ℝ}
    (hD : 0 ≤ D) (hs : QuadraticBound H P g D) (f : ℕ → ℝ) :
    (∑ p ∈ P, (∑ h ∈ range H, f h * g h p)^2) ≤ D * ∑ h ∈ range H, (f h)^2 := by
  let c := fun p => ∑ h ∈ range H, f h * g h p
  let z := fun h => ∑ p ∈ P, c p * g h p
  let v := ∑ p ∈ P, c p ^ 2
  have he : (∑ h ∈ range H, f h * z h) = v := by
    simp only [z, mul_sum]
    rw [sum_comm]
    unfold v
    refine sum_congr rfl fun p _ => ?_
    calc
      _ = ∑ h ∈ range H, (f h * g h p) * c p := sum_congr rfl fun _ _ => by ring
      _ = c p ^ 2 := by rw [← sum_mul, pow_two]
  have h₁ := sum_mul_sq_le_sq_mul_sq (range H) f z
  rw [he] at h₁
  have h₂ : (∑ h ∈ range H, z h ^ 2) ≤ D * v := hs c
  have ht : v * v ≤ (D * ∑ h ∈ range H, f h ^ 2) * v := by
    calc
      _ = v ^ 2 := by ring
      _ ≤ _ := h₁
      _ ≤ (∑ h ∈ range H, f h ^ 2) * (D * v) :=
        mul_le_mul_of_nonneg_left h₂ (sum_nonneg fun _ _ => sq_nonneg _)
      _ = _ := by ring
  change v ≤ D * ∑ h ∈ range H, f h ^ 2
  by_cases hp : 0 < v
  · exact le_of_mul_le_mul_right ht hp
  have hv : v ≤ 0 := le_of_not_gt hp
  exact hv.trans (mul_nonneg hD (sum_nonneg fun _ _ => sq_nonneg _))

noncomputable def flag (a : ℕ → ℕ) (M : ℕ → Finset ℕ) (h p : ℕ) : ℝ :=
  success a M h p

noncomputable def centered (a : ℕ → ℕ) (M : ℕ → Finset ℕ) (θ : ℕ → ℝ) (h p : ℕ) :=
  flag a M h p - θ p

noncomputable def paired (a : ℕ → ℕ) (M : ℕ → Finset ℕ) (p q h : ℕ) :=
  flag a M h p * flag a M h q

noncomputable def pairTotal (H : ℕ) (a : ℕ → ℕ) (M : ℕ → Finset ℕ) (p q : ℕ) :=
  ∑ h ∈ range H, paired a M p q h

noncomputable def err (H : ℕ) (a : ℕ → ℕ) (M : ℕ → Finset ℕ) (θ : ℕ → ℝ) (p q r : ℕ) :=
  ∑ h ∈ range H, paired a M p q h * centered a M θ h r

noncomputable def tally (H : ℕ) (a : ℕ → ℕ) (M : ℕ → Finset ℕ) (T : Finset ℕ) : ℝ :=
  ∑ h ∈ range H, ∏ p ∈ T, flag a M h p

noncomputable def retained (n : ℕ) (P : Finset ℕ) (a : ℕ → ℕ) (M : ℕ → Finset ℕ)
    (h : ℕ) : ℝ :=
  ∑ x ∈ Icc 1 n, (B (degree (accepted P a M h) (translate a h) x) : ℝ)

theorem paired_sq (a : ℕ → ℕ) (M : ℕ → Finset ℕ) (p q h : ℕ) :
    (paired a M p q h)^2 = paired a M p q h := by
  simp only [paired, flag, success]
  split <;> split <;> norm_num

theorem err_eq {p q r : ℕ} (a : ℕ → ℕ) (M : ℕ → Finset ℕ) (θ : ℕ → ℝ) (H : ℕ)
    (hpq : p ≠ q) (hpr : p ≠ r) (hqr : q ≠ r) :
    err H a M θ p q r = tally H a M {p,q,r} - pairTotal H a M p q * θ r := by
  have hp : p ∉ ({q,r} : Finset ℕ) := by simp [hpq,hpr]
  have hq : q ∉ ({r} : Finset ℕ) := by simp [hqr]
  simp only [err, tally, pairTotal, centered, mul_sub, sum_sub_distrib,
    sum_mul, prod_insert hp, prod_insert hq, prod_singleton, paired, mul_assoc]

theorem total_tally (n H : ℕ) (P : Finset ℕ) (a : ℕ → ℕ) (M : ℕ → Finset ℕ) :
    (∑ T ∈ edges (n-H) P a, tally H a M T) ≤
      ∑ h ∈ range H, retained n P a M h := by
  have h := Nat.cast_le (α:=ℝ) |>.mpr (sum_translations n H P a M)
  simpa only [retained,tally,flag,Nat.cast_sum,Nat.cast_prod] using h

/-- Dos cotas de los totales por pareja, una cota por abajo para las densidades
y la criba en la variable de traslación bastan. No se presupone que los
sucesos de tres etiquetas sean independientes. -/
theorem total_retained {n H : ℕ} {P : Finset ℕ} {a : ℕ → ℕ} {M : ℕ → Finset ℕ}
    {θ : ℕ → ℝ} {b₀ L U D : ℝ} (hD : 0 ≤ D) (hL : 0 ≤ L) (hU : 0 ≤ U) (hb₀ : 0 ≤ b₀)
    (hθ : ∀ p ∈ P, b₀ ≤ θ p)
    (hpair : ∀ p ∈ P, ∀ q ∈ P, p ≠ q → L ≤ pairTotal H a M p q ∧ pairTotal H a M p q ≤ U)
    (hq : QuadraticBound H P (centered a M θ) D) :
    ((edges (n-H) P a).card : ℝ) * (L * b₀) ≤
      (∑ h ∈ range H, retained n P a M h) +
        Real.sqrt (((edges (n-H) P a).card : ℝ) * ((P.card : ℝ)^2 * (D*U))) := by
  let c := fun T => L * b₀ - tally H a M T
  have h₁ : ∀ p ∈ P, ∀ q ∈ P, p ≠ q → (∑ r ∈ P, err H a M θ p q r ^ 2) ≤ D * U := by
    intro p hp q hq' hpq
    have h := dual hD hq (paired a M p q)
    simp only [paired_sq] at h
    exact h.trans (mul_le_mul_of_nonneg_left (hpair p hp q hq' hpq).2 hD)
  have h₂ : ∀ p ∈ P, ∀ q ∈ P, ∀ r ∈ P, p ≠ q → p ≠ r → q ≠ r →
      c {p,q,r} ≤ |err H a M θ p q r| := by
    intro p hp q hq' r hr hpq hpr hqr
    have he := (hpair p hp q hq' hpq).1
    have hs := mul_le_mul he (hθ r hr) hb₀ (hL.trans he)
    apply le_trans _ (neg_le_abs _)
    rw [err_eq a M θ H hpq hpr hqr]
    unfold c
    linarith only [hs]
  have hb := square_budget (L:=n-H) (a:=a) (err H a M θ) c (mul_nonneg hD hU) h₁ h₂
  simp only [c, sum_sub_distrib, sum_const, nsmul_eq_mul] at hb
  linarith only [hb,total_tally n H P a M]

#print axioms dual
#print axioms paired_sq
#print axioms err_eq
#print axioms total_tally
#print axioms total_retained

end Erdos688.Anchor
