import DenseRange
import Mathlib.Data.Nat.Prime.Basic

/-!
# El primo final es mayor que los factores del cuadrado

Si un primo p divide a d y los divisores son Y-densos, entonces
p² ≤ Yd. Esto garantiza que el prefijo no excluye un generador
necesario para la cuenta de C-20.
-/
namespace Erdos688.Dense

variable {B C Y : ℝ} {d m p q : ℕ}

theorem prime_gap (h : Spread Y m) (hp : p.Prime) (hd : p ∣ m) :
    (p:ℝ)^2 ≤ Y*m := by
  have hu := (Nat.cast_le.mpr (Nat.le_of_dvd h.2.1 hd) : (p:ℝ) ≤ m)
  obtain ⟨k,he⟩ := hd
  have hk : 0 < k := Nat.pos_of_dvd_of_pos (he ▸ dvd_mul_left k p : k ∣ m) h.2.1
  have hpk : (p:ℝ) ≤ Y*k := by
    by_contra! hlt
    obtain ⟨R,hr,hr'⟩ := exists_between hlt
    have ht : 1 ≤ R := (one_le_mul_of_one_le_of_one_le h.1 (Nat.one_le_cast.mpr hk)).trans hr.le
    have ht' := hr'.le.trans (hu.trans (le_mul_of_one_le_left (Nat.cast_nonneg _) h.1))
    obtain ⟨z,hz,hz₁,hz₂⟩ := h.2.2 R ht ht'
    have hz0 := Nat.pos_of_dvd_of_pos hz h.2.1
    have hpz : ¬p ∣ z := fun hv =>
      hr'.not_ge ((Nat.cast_le.mpr (Nat.le_of_dvd hz0 hv)).trans hz₁)
    have hco := (hp.coprime_iff_not_dvd.mpr hpz).symm
    rw [he,mul_comm] at hz
    have hkz := Nat.le_of_dvd hk (hco.dvd_of_dvd_mul_right hz)
    exact hr.not_ge (hz₂.trans
      (mul_le_mul_of_nonneg_left (Nat.cast_le.mpr hkz) (zero_le_one.trans h.1)))
  rw [he,Nat.cast_mul,sq,mul_left_comm Y]
  exact mul_le_mul_of_nonneg_left hpk (Nat.cast_nonneg _)

theorem below (hd : Envelope B C Y d) (hb : B < q) (hy : Y*(B*C) < (q:ℝ)^2)
    (hp : p.Prime) (hdiv : p ∣ d) : p < q := by
  rcases hd.2 with hl|⟨m,hm,hu,hs⟩
  · exact Nat.cast_lt.mp (((Nat.cast_le.mpr (Nat.le_of_dvd hd.1 hdiv)).trans hl).trans_lt hb)
  have he := prime_gap hs hp (hdiv.trans hm)
  have hq := (he.trans (mul_le_mul_of_nonneg_left hu (zero_le_one.trans hs.1))).trans_lt hy
  by_contra! h
  exact hq.not_ge (pow_le_pow_left₀ (Nat.cast_nonneg _) (Nat.cast_le.mpr h) 2)

theorem dominant (hd : Envelope B C Y d) (he : Envelope B C Y m)
    (hb : B < q) (hy : Y*(B*C) < (q:ℝ)^2)
    (hp : p.Prime) (hdiv : p ∣ Nat.lcm m d) : p < q := by
  rcases hp.dvd_or_dvd (hdiv.trans (Nat.lcm_dvd_mul _ _)) with h|h
  · exact below he hb hy hp h
  exact below hd hb hy hp h

#print axioms prime_gap
#print axioms dominant
end Erdos688.Dense
