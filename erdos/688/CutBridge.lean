import RealBridge
import PrimeBridge
import Mathlib.Order.LiminfLimsup

/-!
# Erdős 688 · H-01, reducción condicional para 9/25

Las tres estimaciones asintóticas se mantienen como hipótesis explícitas.
Los pares se cuentan con orden. La cota del exceso solo es necesaria para
elecciones de residuos que cubran el intervalo completo.
-/

open Filter

namespace Erdos688.PrimeBridge

theorem cut_iff (n p : ℕ) :
    (n : ℝ) ^ ((9 : ℝ) / 25) < (p : ℝ) ↔ n ^ 9 < p ^ 25 := by
  simpa only [Nat.cast_ofNat] using rational_cut_iff n p 9 (k := 25) (by decide)

theorem exists_covers_iff_prop (n : ℕ) :
    (∃ a, Covers n a) ↔ Erdos688Prop n ((9 : ℝ) / 25) := by
  constructor
  · rintro ⟨a, ha⟩
    refine ⟨a, fun m hm hmn => ?_⟩
    obtain ⟨p, ⟨hp, hcut, hpn⟩, hmod⟩ := ha m hm hmn
    exact ⟨p, (prime_iff_isPrime p).mpr hp, (cut_iff n p).mpr hcut, hpn, hmod⟩
  · rintro ⟨a, ha⟩
    refine ⟨a, fun m hm hmn => ?_⟩
    obtain ⟨p, hp, hcut, hpn, hmod⟩ := ha m hm hmn
    exact ⟨p, ⟨(prime_iff_isPrime p).mp hp, (cut_iff n p).mp hcut, hpn⟩, hmod⟩

/-- En el caso de igualdad con 9/25 ya no hay cobertura con este corte. -/
theorem exists_covers_iff_lt_sup {n : ℕ} (hn : 1 < n) :
    (∃ a, Covers n a) ↔ (9 : ℝ) / 25 < epsilonFunction n :=
  (exists_covers_iff_prop n).trans (admissible_iff_lt_sup hn (by positivity))

/-- Basta controlar el exceso entre las coberturas hipotéticas. -/
theorem sup_le_of_cover_estimates {n : ℕ} (hn : 1 < n)
    (hp : ∀ a, Covers n a → 1079 * n ≤ 10000 * pairCount n a)
    (hi : 10000 * capacity n ≤ 10217 * n)
    (he : ∀ a, Covers n a → 50 * excessCount n 4 a ≤ n) :
    epsilonFunction n ≤ (9 : ℝ) / 25 := by
  apply le_of_not_gt
  intro hgt
  obtain ⟨a, hc⟩ := (exists_covers_iff_lt_sup hn).mpr hgt
  have hi' := (Nat.mul_le_mul_left 10000 (incidences_le_capacity n a)).trans hi
  have hlo := excess_required n a hc (hp a hc) hi'
  have hhi := he a hc
  omega

/-- Si las tres estimaciones rigen finalmente, también rige la cota puntual. -/
theorem eventually_sup_le_of_cover_estimates
    (hp : ∀ᶠ n in atTop, ∀ a, Covers n a → 1079 * n ≤ 10000 * pairCount n a)
    (hi : ∀ᶠ n in atTop, 10000 * capacity n ≤ 10217 * n)
    (he : ∀ᶠ n in atTop, ∀ a, Covers n a → 50 * excessCount n 4 a ≤ n) :
    ∀ᶠ n : ℕ in atTop, epsilonFunction n ≤ (9 : ℝ) / 25 := by
  filter_upwards [eventually_gt_atTop (1 : ℕ), hp, hi, he] with n hn h₁ h₂ h₃
  exact sup_le_of_cover_estimates hn h₁ h₂ h₃

/-- H-01, conclusión condicional con la hipótesis del exceso restringida. -/
theorem limsup_le_of_cover_estimates
    (hp : ∀ᶠ n in atTop, ∀ a, Covers n a → 1079 * n ≤ 10000 * pairCount n a)
    (hi : ∀ᶠ n in atTop, 10000 * capacity n ≤ 10217 * n)
    (he : ∀ᶠ n in atTop, ∀ a, Covers n a → 50 * excessCount n 4 a ≤ n) :
    limsup epsilonFunction atTop ≤ (9 : ℝ) / 25 := by
  refine limsup_le_of_le ?_ (eventually_sup_le_of_cover_estimates hp hi he)
  refine ⟨0, fun x hx => ?_⟩
  have hnn : ∀ᶠ n : ℕ in atTop, 0 ≤ epsilonFunction n :=
    (eventually_ge_atTop (1 : ℕ)).mono fun _ hn => sup_nonneg hn
  obtain ⟨_, hn, hnx⟩ := (hnn.and hx).exists
  exact hn.trans hnx

/-- Versión uniforme con los tres supuestos originales de A-02 y B-01. -/
theorem limsup_le_of_estimates
    (hp : ∀ᶠ n in atTop, ∀ a, 1079 * n ≤ 10000 * pairCount n a)
    (hi : ∀ᶠ n in atTop, 10000 * capacity n ≤ 10217 * n)
    (he : ∀ᶠ n in atTop, ∀ a, 50 * excessCount n 4 a ≤ n) :
    limsup epsilonFunction atTop ≤ (9 : ℝ) / 25 :=
  limsup_le_of_cover_estimates (hp.mono fun _ h a _ => h a) hi (he.mono fun _ h a _ => h a)

#print axioms exists_covers_iff_lt_sup
#print axioms eventually_sup_le_of_cover_estimates
#print axioms limsup_le_of_cover_estimates
#print axioms limsup_le_of_estimates

end Erdos688.PrimeBridge
