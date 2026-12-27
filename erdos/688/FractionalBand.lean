import Fractional
import WeightedCover

/-!
# Relajación del problema 688 en el intervalo exacto

Un primo puede repartir la unidad en todos sus residuos. Cada entero
debe recibir al menos una unidad. El extremo inferior es estricto.
-/

namespace Erdos688.Fractional
open Finset Weighted Bands

def Covers (n : ℕ) (c : ℝ) : Prop :=
  Feasible (band n c 1) (Icc 1 n) 1

noncomputable def exponent (n : ℕ) : ℝ := sSup {c : ℝ | Covers n c}

theorem mem_primes (n p : ℕ) (c : ℝ) :
    p ∈ band n c 1 ↔ ((n : ℝ) ^ c < p ∧ p ≤ n) ∧ p.Prime := by
  rw [mem_band, Real.rpow_one, Nat.cast_le]

theorem modules_pos (n : ℕ) (c : ℝ) : ∀ p ∈ band n c 1, 0 < p :=
  fun p hp => ((mem_primes n p c).mp hp).2.pos

theorem of_integer {n : ℕ} {c : ℝ} (h : Erdos688Prop n c) :
    Covers n c := by
  obtain ⟨a, ha⟩ := h
  refine ⟨single a, single_valid a (modules_pos n c), ?_⟩
  intro x hx
  obtain ⟨hl, hu⟩ := mem_Icc.mp hx
  obtain ⟨p,hp,hc,hpn,hm⟩ := ha x hl hu
  exact load_of_hit ((mem_primes n p c).mpr ⟨⟨hc,hpn⟩,hp⟩) hm

theorem lower_cut {n : ℕ} (hn : 1 ≤ n) {a b : ℝ} (hab : a ≤ b)
    (h : Covers n b) : Covers n a := by
  refine enlarge ?_ (modules_pos n a) h
  intro p hp
  obtain ⟨⟨hpb,hpn⟩,hpr⟩ := (mem_primes n p b).mp hp
  have hn' : 1 ≤ (n:ℝ) := by exact_mod_cast hn
  exact (mem_primes n p a).mpr
    ⟨⟨lt_of_le_of_lt (Real.rpow_le_rpow_of_exponent_le hn' hab) hpb,hpn⟩,hpr⟩

theorem at_zero {n : ℕ} {a : ℝ} (h : Covers n a) : Covers n 0 := by
  refine enlarge ?_ (modules_pos n 0) h
  intro p hp
  obtain ⟨⟨_,hpn⟩,hpr⟩ := (mem_primes n p a).mp hp
  refine (mem_primes n p 0).mpr ⟨⟨?_,hpn⟩,hpr⟩
  rw [Real.rpow_zero]
  exact_mod_cast hpr.one_lt

theorem at_one {n : ℕ} (hn : 1 ≤ n) : ¬ Covers n 1 := by
  have he : band n 1 1 = ∅ := by
    ext p
    simp [mem_band]
  unfold Covers
  rw [he]
  exact no_modules ⟨1, mem_Icc.mpr ⟨le_rfl, hn⟩⟩ zero_lt_one

theorem bounded {n : ℕ} (hn : 1 ≤ n) :
    BddAbove {c : ℝ | Covers n c} := by
  exact ⟨1, fun c hc => le_of_not_gt fun h => at_one hn (lower_cut hn h.le hc)⟩

theorem le_exponent {n : ℕ} (hn : 1 ≤ n) {c : ℝ} (h : Covers n c) :
    c ≤ exponent n := le_csSup (bounded hn) h

theorem nonneg {n : ℕ} (hn : 1 ≤ n) : 0 ≤ exponent n := by
  by_cases hs : {c : ℝ | Covers n c}.Nonempty
  · obtain ⟨c, hc⟩ := hs
    exact le_exponent hn (at_zero hc)
  · rw [exponent, Set.not_nonempty_iff_eq_empty.mp hs, Real.sSup_empty]

theorem integer_le {n : ℕ} (hn : 1 ≤ n) :
    epsilonFunction n ≤ exponent n :=
  Real.sSup_le (fun _ hc => le_exponent hn (of_integer hc)) (nonneg hn)

#print axioms mem_primes
#print axioms modules_pos
#print axioms of_integer
#print axioms lower_cut
#print axioms at_zero
#print axioms at_one
#print axioms bounded
#print axioms le_exponent
#print axioms nonneg
#print axioms integer_le

end Erdos688.Fractional
