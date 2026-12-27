/-
The definitions Erdos688Prop and epsilonFunction are reproduced from
google-deepmind/formal-conjectures, FormalConjectures/ErdosProblems/688.lean.
Copyright 2026 The Formal Conjectures Authors.
Licensed under the Apache License, Version 2.0.
https://www.apache.org/licenses/LICENSE-2.0
-/
import Blueprint
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.Asymptotics.Defs
import Mathlib.Data.Nat.ModEq
import Mathlib.Data.Nat.Prime.Defs

/-!
# Erdős 688 · Equivalencia entre el objetivo discreto y la parte II

El umbral de cada primo es estricto. Al acotar el supremo desde arriba
no necesitamos que se alcance. El conjunto vacío tiene supremo real cero.
-/

open Filter

namespace Erdos688

def Erdos688Prop (n : ℕ) (ε : ℝ) : Prop :=
  ∃ (a : ℕ → ℕ), ∀ (m : ℕ), 1 ≤ m → m ≤ n →
    ∃ (p : ℕ), p.Prime ∧ (n : ℝ)^ε < p ∧ p ≤ n ∧
      a p ≡ m [MOD p]

noncomputable def epsilonFunction (n : ℕ) : ℝ := sSup {ε : ℝ | Erdos688Prop n ε}

/-- Convertir un corte racional en una comparación de enteros, sin redondeo. -/
theorem rational_cut_iff (n p r : ℕ) {k : ℕ} (hk : 1 ≤ k) :
    (n : ℝ) ^ ((r : ℝ) / k) < (p : ℝ) ↔ n ^ r < p ^ k := by
  have hk' : (0 : ℝ) < k := Nat.cast_pos.mpr hk
  rw [div_eq_mul_inv, Real.rpow_natCast_mul (Nat.cast_nonneg n),
    Real.rpow_inv_lt_iff_of_pos (pow_nonneg (Nat.cast_nonneg n) r) (Nat.cast_nonneg p) hk',
    Real.rpow_natCast]
  exact_mod_cast Iff.rfl

theorem reciprocal_cut_iff (n p : ℕ) {k : ℕ} (hk : 1 ≤ k) :
    (n : ℝ) ^ (1 / (k : ℝ)) < (p : ℝ) ↔ n < p ^ k := by
  simpa only [Nat.cast_one, pow_one] using rational_cut_iff n p 1 hk

theorem prime_iff_isPrime (p : ℕ) : p.Prime ↔ Blueprint.IsPrime p := Nat.prime_def

/-- La clase elegida para cada primo se conserva en ambos sentidos. -/
theorem reciprocal_cover_iff (n : ℕ) {k : ℕ} (hk : 1 ≤ k) :
    Erdos688Prop n (1 / (k : ℝ)) ↔ Blueprint.CanCover n k := by
  constructor
  · rintro ⟨a, ha⟩
    refine ⟨a, fun m hm hmn => ?_⟩
    obtain ⟨p, hp, hcut, hpn, hmod⟩ := ha m hm hmn
    exact ⟨p, ⟨(prime_iff_isPrime p).mp hp, (reciprocal_cut_iff n p hk).mp hcut, hpn⟩, hmod⟩
  · rintro ⟨a, ha⟩
    refine ⟨a, fun m hm hmn => ?_⟩
    obtain ⟨p, ⟨hp, hcut, hpn⟩, hmod⟩ := ha m hm hmn
    exact ⟨p, (prime_iff_isPrime p).mpr hp, (reciprocal_cut_iff n p hk).mpr hcut, hpn, hmod⟩

/-- Bajar el exponente preserva toda cobertura para n positivo. -/
theorem cover_of_exponent_le {n : ℕ} (hn : 1 ≤ n) {a b : ℝ} (hab : a ≤ b)
    (h : Erdos688Prop n b) : Erdos688Prop n a := by
  obtain ⟨res, hr⟩ := h
  refine ⟨res, fun m hm hmn => ?_⟩
  obtain ⟨p, hp, hcut, hpn, hmod⟩ := hr m hm hmn
  have hbase : 1 ≤ (n : ℝ) := by exact_mod_cast hn
  exact ⟨p, hp, lt_of_le_of_lt (Real.rpow_le_rpow_of_exponent_le hbase hab) hcut, hpn, hmod⟩

/-- En el exponente uno ni siquiera se puede cubrir el entero uno. -/
theorem admissible_bounded {n : ℕ} (hn : 1 ≤ n) :
    BddAbove {ε : ℝ | Erdos688Prop n ε} := by
  refine ⟨1, fun ε hε => le_of_not_gt fun hgt => ?_⟩
  obtain ⟨a, ha⟩ := cover_of_exponent_le hn hgt.le hε
  obtain ⟨p, _, hcut, hpn, _⟩ := ha 1 le_rfl hn
  rw [Real.rpow_one] at hcut
  exact (not_lt_of_ge (show (p : ℝ) ≤ n by exact_mod_cast hpn)) hcut

theorem exponent_le_sup {n : ℕ} (hn : 1 ≤ n) {c : ℝ} (h : Erdos688Prop n c) :
    c ≤ epsilonFunction n := le_csSup (admissible_bounded hn) h

/-- Si hay alguna cobertura también la hay en cero. Tratamos el vacío por separado. -/
theorem sup_nonneg {n : ℕ} (hn : 1 ≤ n) : 0 ≤ epsilonFunction n := by
  by_cases hs : {ε : ℝ | Erdos688Prop n ε}.Nonempty
  · obtain ⟨ε, a, ha⟩ := hs
    apply exponent_le_sup hn
    refine ⟨a, fun m hm hmn => ?_⟩
    obtain ⟨p, hp, _, hpn, hmod⟩ := ha m hm hmn
    refine ⟨p, hp, ?_, hpn, hmod⟩
    rw [Real.rpow_zero]
    exact_mod_cast hp.one_lt
  · rw [epsilonFunction, Set.not_nonempty_iff_eq_empty.mp hs, Real.sSup_empty]

theorem sup_le_of_no_cover {n : ℕ} (hn : 1 ≤ n) {c : ℝ} (hc : 0 ≤ c)
    (h : ¬ Erdos688Prop n c) : epsilonFunction n ≤ c := by
  refine Real.sSup_le (fun ε hε => le_of_not_gt fun hgt => ?_) hc
  exact h (cover_of_exponent_le hn hgt.le hε)

/-- El corte es estricto. Todo exponente admisible se puede aumentar un poco
    sin perder ningún primo, pues el siguiente entero está a distancia positiva. -/
theorem admissible_lt_sup {n : ℕ} (hn : 1 < n) {c : ℝ} (h : Erdos688Prop n c) :
    c < epsilonFunction n := by
  have hn' : 1 < (n : ℝ) := by exact_mod_cast hn
  have hn0 := zero_lt_one.trans hn'
  let q := ⌊(n : ℝ) ^ c⌋₊.succ
  have hq : (n : ℝ) ^ c < (q : ℝ) := Nat.lt_succ_floor _
  have hq0 := (Real.rpow_pos_of_pos hn0 c).trans hq
  have hlog := Real.log_pos hn'
  have hc : c < Real.log q / Real.log n :=
    (lt_div_iff₀ hlog).mpr ((Real.rpow_lt_iff_lt_log hn0 hq0).mp hq)
  obtain ⟨b, hcb, hb⟩ := exists_between hc
  have hbq : (n : ℝ) ^ b < q :=
    (Real.rpow_lt_iff_lt_log hn0 hq0).mpr ((lt_div_iff₀ hlog).mp hb)
  refine hcb.trans_le (exponent_le_sup hn.le ?_)
  obtain ⟨a, ha⟩ := h
  refine ⟨a, fun m hm hmn => ?_⟩
  obtain ⟨p, hp, hcut, hpn, hmod⟩ := ha m hm hmn
  have hqp : q ≤ p := (Nat.floor_lt (Real.rpow_pos_of_pos hn0 c).le).mpr hcut
  exact ⟨p, hp, hbq.trans_le (Nat.cast_le.mpr hqp), hpn, hmod⟩

/-- Caracterización puntual, válida incluso si el conjunto de exponentes es vacío. -/
theorem admissible_iff_lt_sup {n : ℕ} (hn : 1 < n) {c : ℝ} (hc : 0 ≤ c) :
    Erdos688Prop n c ↔ c < epsilonFunction n := by
  refine ⟨admissible_lt_sup hn, fun h => ?_⟩
  exact Classical.byContradiction fun hno => h.not_ge (sup_le_of_no_cover hn.le hc hno)

/-- R-02. El objetivo del plan y la parte II de Formal Conjectures son equivalentes. -/
theorem targetII_iff_littleO : Blueprint.TargetII ↔
    epsilonFunction =o[atTop] (fun (_ : ℕ) ↦ (1 : ℝ)) := by
  rw [Asymptotics.isLittleO_iff]
  simp only [Real.norm_eq_abs, abs_one, mul_one]
  constructor
  · intro ht c hc
    obtain ⟨j, hj⟩ := exists_nat_one_div_lt hc
    have hk : 1 ≤ j + 1 := Nat.succ_pos j
    obtain ⟨N, hN⟩ := ht (j + 1) hk
    refine eventually_atTop.2 ⟨max N 1, fun n hn => ?_⟩
    have hn' := (le_max_right N 1).trans hn
    have hno := (Blueprint.no_cover_iff n (j+1)).mpr (hN n ((le_max_left N 1).trans hn))
    have hreal := mt (reciprocal_cover_iff n hk).mp hno
    rw [abs_of_nonneg (sup_nonneg hn')]
    refine (sup_le_of_no_cover hn' (by positivity) hreal).trans ?_
    simpa only [Nat.cast_add, Nat.cast_one] using hj.le
  · intro h k hk
    have hk' : (0 : ℝ) < k := Nat.cast_pos.mpr hk
    have hp : (0 : ℝ) < 1 / (k : ℝ) := one_div_pos.mpr hk'
    obtain ⟨N, hN⟩ := eventually_atTop.1 (h (half_pos hp))
    refine ⟨max N 1, fun n hn => (Blueprint.no_cover_iff n k).mp ?_⟩
    intro hcov
    have hlo := exponent_le_sup ((le_max_right N 1).trans hn) ((reciprocal_cover_iff n hk).mpr hcov)
    have hhi := hN n ((le_max_left N 1).trans hn)
    exact (not_le_of_gt (half_lt_self hp)) (hlo.trans ((le_abs_self _).trans hhi))

#print axioms rational_cut_iff
#print axioms reciprocal_cover_iff
#print axioms admissible_iff_lt_sup
#print axioms targetII_iff_littleO

end Erdos688
