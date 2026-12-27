import Mathlib.Data.Nat.Sqrt
import Mathlib.NumberTheory.ArithmeticFunction.Moebius
import Mathlib.NumberTheory.Harmonic.Bounds

/-!
# Erdős 688 · Masa de Möbius y primos en un intervalo

La comparación con la suma armónica es incondicional. La cota de primos
requiere la desigualdad finita de criba con error de orden cuatro.
-/

namespace Erdos688.SieveMass
open Finset

noncomputable def mass (D : ℕ) : ℝ :=
  ∑ d ∈ Icc 1 D, (ArithmeticFunction.moebius d : ℝ) ^ 2 / (d : ℝ)

-- La diferencia de 2/t y 2/(t+1) domina 1/t² desde t = 1.
private theorem sum_inv_sq_le_two (D : ℕ) :
    (∑ t ∈ Icc 1 D, (t : ℝ)⁻¹ ^ 2) ≤ 2 := by
  suffices (∑ t ∈ Icc 1 D, (t : ℝ)⁻¹ ^ 2) ≤ 2 - 2 / ((D : ℝ) + 1) from
    this.trans (sub_le_self _ (by positivity))
  induction D with
  | zero => norm_num
  | succ D ih =>
    rw [sum_Icc_succ_top (Nat.succ_pos D), Nat.cast_succ]
    refine (add_le_add ih le_rfl).trans ?_
    field_simp
    linarith only [Nat.cast_nonneg (α := ℝ) D]

-- Para cada m basta elegir un par (d,t). Se recupera m como t²d.
private theorem harmonic_sum_le (D : ℕ) :
    (∑ m ∈ Icc 1 D, (m : ℝ)⁻¹) ≤ mass D * ∑ t ∈ Icc 1 D, (t : ℝ)⁻¹ ^ 2 := by
  have hex : ∀ m : ℕ, ∃ p : ℕ × ℕ, p.2 ^ 2 * p.1 = m ∧ Squarefree p.1 := by
    intro m
    obtain ⟨t, d, he, hd⟩ := exists_sq_mul_squarefree m
    exact ⟨(d, t), he, hd⟩
  choose e he hs using hex
  have hinj : Function.LeftInverse (fun p : ℕ × ℕ => p.2 ^ 2 * p.1) e := he
  rw [mass, sum_mul_sum, ← sum_product']
  refine sum_le_sum_of_injOn e hinj.injective.injOn ?_ ?_ ?_
  · intro p hp
    obtain ⟨m, hm, rfl⟩ := mem_image.mp hp
    obtain ⟨hpos, hle⟩ := mem_Icc.mp hm
    have mem : ∀ k : ℕ, k ∣ m → k ∈ Icc 1 D := fun _ h =>
      mem_Icc.mpr ⟨Nat.pos_of_dvd_of_pos h hpos, (Nat.le_of_dvd hpos h).trans hle⟩
    refine mem_product.mpr ⟨mem _ ?_, mem _ ?_⟩
    · exact ⟨(e m).2 ^ 2, by rw [mul_comm, he]⟩
    · exact ⟨(e m).2 * (e m).1, by rw [← mul_assoc, ← sq, he]⟩
  · intro m _
    have hmul : (m : ℝ) = ((e m).2 : ℝ) ^ 2 * (e m).1 := by exact_mod_cast (he m).symm
    have hμ : (ArithmeticFunction.moebius (e m).1 : ℝ) ^ 2 = 1 := by
      exact_mod_cast ArithmeticFunction.moebius_sq_eq_one_of_squarefree (hs m)
    rw [hmul, hμ, mul_inv_rev, one_div, inv_pow]
  · intro p _ _
    positivity

theorem log_le_mass (D : ℕ) : Real.log ((D : ℝ) + 1) / 2 ≤ mass D := by
  have h := log_add_one_le_harmonic D
  simp only [Nat.cast_add, Nat.cast_one, harmonic_eq_sum_Icc, Rat.cast_sum, Rat.cast_inv,
    Rat.cast_natCast] at h
  have hmass : 0 ≤ mass D := sum_nonneg fun _ _ => by positivity
  exact (div_le_iff₀ (by norm_num : (0 : ℝ) < 2)).mpr
    ((h.trans (harmonic_sum_le D)).trans (mul_le_mul_of_nonneg_left (sum_inv_sq_le_two D) hmass))

theorem prime_count_le
    (hBound : ∀ A H D : ℕ, 1 ≤ D → D ≤ A →
      (((Ioc A (A + H)).filter Nat.Prime).card : ℝ) * mass D ^ 2 ≤
        (H : ℝ) * mass D + (D : ℝ) ^ 4)
    (H : ℕ) (hH : 8 ≤ Real.log H) (A : ℕ) (hA : H ≤ A) :
    (((Ioc A (A + H)).filter Nat.Prime).card : ℝ) ≤ 16 * (H : ℝ) / Real.log H := by
  have hpos : 0 < H := by
    by_contra! hz
    norm_num [show H = 0 by omega] at hH
  let D := Nat.sqrt (Nat.sqrt H)
  have hD : 1 ≤ D := Nat.sqrt_pos.mpr (Nat.sqrt_pos.mpr hpos)
  have hDA : D ≤ A := ((Nat.sqrt_le_self _).trans (Nat.sqrt_le_self H)).trans hA
  have hlow : D ^ 4 ≤ H := by
    rw [show 4 = 2 * 2 by rfl, pow_mul]
    exact Nat.le_sqrt'.mp (Nat.sqrt_le' _)
  have hupp : H < (D + 1) ^ 4 := by
    rw [show 4 = 2 * 2 by rfl, pow_mul]
    exact Nat.sqrt_lt'.mp (Nat.lt_succ_sqrt' _)
  have hlog := Real.log_le_log (Nat.cast_pos.mpr hpos : 0 < (H : ℝ))
    (show (H : ℝ) ≤ ((D : ℝ) + 1) ^ 4 by exact_mod_cast hupp.le)
  rw [Real.log_pow] at hlog
  norm_num at hlog
  have hm : Real.log H ≤ 8 * mass D := by linarith only [hlog, log_le_mass D]
  have h1 : 1 ≤ mass D := by linarith only [hm, hH]
  have herr : (D : ℝ) ^ 4 ≤ (H : ℝ) * mass D :=
    (show (D : ℝ) ^ 4 ≤ H by exact_mod_cast hlow).trans
      (le_mul_of_one_le_right (Nat.cast_nonneg H) h1)
  let P : ℝ := ((Ioc A (A + H)).filter Nat.Prime).card
  have hp : P * mass D ≤ 2 * (H : ℝ) := by
    apply le_of_mul_le_mul_right _ (zero_lt_one.trans_le h1)
    dsimp [P]
    linarith only [hBound A H D hD hDA, herr]
  rw [le_div_iff₀ (show 0 < Real.log H by linarith)]
  refine (mul_le_mul_of_nonneg_left hm (show 0 ≤ P by positivity)).trans ?_
  linarith only [hp]

#print axioms log_le_mass
#print axioms prime_count_le

end Erdos688.SieveMass
