import AnchorAverage
import AnchorTail

/-!
# Un mismo desplazamiento retiene suficientes ternas y tiene masa pequeña

Se usa el mismo control cuadrático para los dos fines. La desigualdad
en el recorte de masa tiene un parámetro de holgura c libre, y todas
las magnitudes son finitas. No se supone una ley de tres éxitos.
-/
namespace Erdos688.Anchor
open Finset Energy

noncomputable def target (P : Finset ℕ) (θ : ℕ → ℝ) : ℝ :=
  ∑ p ∈ P, (p:ℝ)⁻¹ * θ p

theorem flag_sum (P : Finset ℕ) (a : ℕ → ℕ) (M : ℕ → Finset ℕ) (h : ℕ) :
    (∑ p ∈ P, (p:ℝ)⁻¹ * flag a M h p) = Sync.weight (accepted P a M h) := by
  simp only [flag, success, Sync.weight, accepted, sum_filter]
  exact sum_congr rfl fun p _ => by split <;> norm_num

theorem mass_square {H : ℕ} {P : Finset ℕ} {a : ℕ → ℕ} {M : ℕ → Finset ℕ}
    {θ : ℕ → ℝ} {D : ℝ} (hq : QuadraticBound H P (centered a M θ) D) :
    (∑ h ∈ range H, (Sync.weight (accepted P a M h) - target P θ)^2) ≤ D * Sync.diag P := by
  have he := hq (fun p => (p:ℝ)⁻¹)
  simp only [centered, mul_sub, sum_sub_distrib, flag_sum] at he
  exact he

theorem retained_le {P : Finset ℕ} (hP : ∀ p ∈ P, p.Prime)
    (n : ℕ) (a : ℕ → ℕ) (M : ℕ → Finset ℕ) (h : ℕ) :
    retained n P a M h ≤ (n:ℝ)/2 * Sync.weight (accepted P a M h) ^ 2 + (P.card : ℝ)^2 := by
  let A := accepted P a M h
  have hs : A ⊆ P := filter_subset _ _
  have hp : ∀ p ∈ A, p.Prime := fun p hp => hP p (hs hp)
  have he := (abs_le.mp (pairs_round n (translate a h) hp)).2
  have hd : 0 ≤ Sync.diag A := sum_nonneg fun _ _ => sq_nonneg _
  have hn := mul_nonneg (Nat.cast_nonneg (α:=ℝ) n) hd
  have hc : (A.card : ℝ)^2 ≤ (P.card : ℝ)^2 := by
    exact pow_le_pow_left₀ (by positivity) (Nat.cast_le.mpr (card_le_card hs)) 2
  refine le_trans (b:=∑ x ∈ Icc 1 n, ((degree A (translate a h) x).choose 2 : ℝ)) ?_ ?_
  · exact sum_le_sum fun _ _ => Nat.cast_le.mpr (Nat.sub_le _ _)
  · change _ ≤ (n:ℝ) / 2 * Sync.weight A ^ 2 + (P.card : ℝ)^2
    linarith only [he, hn, hc, sq_nonneg (P.card : ℝ)]

/-- Si la masa supera el umbral m, su cuadrado se paga con la varianza. -/
theorem oversized {s t m c : ℝ} (hc : 1 ≤ c) (hs : 0 ≤ s)
    (hgap : c*t ≤ (c-1)*m) (h : m < s) : s^2 ≤ c^2 * (s-t)^2 := by
  rw [← mul_pow]
  apply pow_le_pow_left₀ hs
  have h₀ := mul_le_mul_of_nonneg_left h.le (sub_nonneg.mpr hc)
  linarith only [hgap,h₀]

/-- Si todos los h de masa pequeña tienen recuento acotado, obtenemos
un mayorante para el total, incluyendo también las masas excepcionales. -/
theorem capped_total {n H : ℕ} {P : Finset ℕ} {a : ℕ → ℕ} {M : ℕ → Finset ℕ}
    {θ : ℕ → ℝ} {D c m K : ℝ} (hP : ∀ p ∈ P, p.Prime)
    (hc : 1 ≤ c) (hK : 0 ≤ K) (hgap : c * target P θ ≤ (c-1)*m)
    (hq : QuadraticBound H P (centered a M θ) D)
    (hcap : ∀ h ∈ range H, Sync.weight (accepted P a M h) ≤ m → retained n P a M h ≤ K) :
    (∑ h ∈ range H, retained n P a M h) ≤
      H * (K + (P.card : ℝ)^2) + (n:ℝ)/2 * c^2 * (D * Sync.diag P) := by
  let e := fun h => (Sync.weight (accepted P a M h) - target P θ)^2
  let z := (n:ℝ)/2 * c^2
  have hz : 0 ≤ z := by unfold z; positivity
  have hsum : (∑ h ∈ range H, retained n P a M h) ≤
      ∑ h ∈ range H, (K + (P.card : ℝ)^2 + z * e h) := by
    refine sum_le_sum fun h hh => ?_
    rcases le_or_gt (Sync.weight (accepted P a M h)) m with h₁ | h₁
    · exact (hcap h hh h₁).trans (le_add_of_le_of_nonneg
        (le_add_of_nonneg_right (sq_nonneg _)) (mul_nonneg hz (sq_nonneg _)))
    have hw : 0 ≤ Sync.weight (accepted P a M h) := sum_nonneg fun _ _ => by positivity
    have hh' := mul_le_mul_of_nonneg_left (oversized hc hw hgap h₁)
       (show (0:ℝ) ≤ n/2 by positivity)
    apply (retained_le hP n a M h).trans
    unfold z e
    linarith only [hh', hK]
  apply hsum.trans
  rw [sum_add_distrib, sum_const, card_range, nsmul_eq_mul, ← mul_sum]
  exact add_le_add le_rfl (mul_le_mul_of_nonneg_left (mass_square hq) hz)

/-- Traslación simultánea. L y U son cotas para el número de éxitos dobles.
D controla las combinaciones lineales de las indicadoras centradas.
K es el umbral que se pretende superar para el número de ternas. -/
theorem select_shift {n H : ℕ} {P : Finset ℕ} {a : ℕ → ℕ} {M : ℕ → Finset ℕ}
    {θ : ℕ → ℝ} {D c m K b₀ L U : ℝ} (hP : ∀ p ∈ P, p.Prime)
    (hD : 0 ≤ D) (hL : 0 ≤ L) (hU : 0 ≤ U) (hb₀ : 0 ≤ b₀)
    (hc : 1 ≤ c) (hK : 0 ≤ K) (hgap : c * target P θ ≤ (c-1)*m)
    (hθ : ∀ p ∈ P, b₀ ≤ θ p)
    (hpair : ∀ p ∈ P, ∀ q ∈ P, p ≠ q → L ≤ pairTotal H a M p q ∧ pairTotal H a M p q ≤ U)
    (hq : QuadraticBound H P (centered a M θ) D)
    (hmargin : (H:ℝ) * (K + (P.card : ℝ)^2) + (n:ℝ)/2 * c^2 * (D * Sync.diag P) +
        Real.sqrt (((edges (n-H) P a).card : ℝ) * ((P.card : ℝ)^2 * (D*U))) <
       ((edges (n-H) P a).card : ℝ) * (L * b₀)) :
    ∃ h < H, Sync.weight (accepted P a M h) ≤ m ∧ K < retained n P a M h := by
  by_contra! h
  have hu := capped_total (n:=n) hP hc hK hgap hq (fun k hk => h k (mem_range.mp hk))
  have hl := total_retained (n:=n) hD hL hU hb₀ hθ hpair hq
  exact (not_lt.mpr (hl.trans (add_le_add hu le_rfl))) hmargin

#print axioms flag_sum
#print axioms mass_square
#print axioms retained_le
#print axioms oversized
#print axioms capped_total
#print axioms select_shift

end Erdos688.Anchor
