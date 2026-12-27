import BandLimit
import ExtraBand

/-!
# Erdős 688 · Control de los errores para pesos arbitrarios

Los tres productos de longitudes admiten cualquier coeficiente constante.
-/

open Filter Topology
namespace Erdos688.Bands
open PrimeBridge

theorem eventually_band_product {P Q : ℕ → List ℕ} {u v w z : ℝ}
    (hnd : ∀ n, (P n).Nodup) (hP : ∀ n, 1 < n → (P n).toFinset = band n u v)
    (hnd' : ∀ n, (Q n).Nodup) (hQ : ∀ n, 1 < n → (Q n).toFinset = band n w z)
    (hv : 0 < v) (hz : 0 < z) (hs : v + z ≤ 1) (C : ℕ) :
    ∀ᶠ n : ℕ in atTop, C * (P n).length * (Q n).length ≤ n := by
  have h := (tendsto_band_length_product hnd hP hnd' hQ hv hz hs).const_mul (C : ℝ)
  rw [mul_zero] at h
  filter_upwards [eventually_gt_atTop (0:ℕ), h.eventually_lt_const zero_lt_one] with n hn hb
  rw [← mul_div_assoc, ← mul_assoc, div_lt_one (Nat.cast_pos.mpr hn)] at hb
  exact_mod_cast hb.le

theorem eventually_small_product (C : ℕ) :
    ∀ᶠ n : ℕ in atTop, C * (smallPrimes n).length * (smallPrimes n).length ≤ n :=
  eventually_band_product smallPrimes_nodup smallPrimes_eq_band
    smallPrimes_nodup smallPrimes_eq_band (by norm_num) (by norm_num) (by norm_num) C

theorem eventually_rect_product (C : ℕ) :
    ∀ᶠ n : ℕ in atTop, C * (leftPrimes n).length * (rightPrimes n).length ≤ n :=
  eventually_band_product
    (fun n => (smallPrimes_nodup n).filter _) left_set_eq
    (fun n => (primes_nodup n).filter _) right_set_eq
    (by norm_num) (by norm_num) (by norm_num) C

theorem eventually_extra_rect_product (C : ℕ) :
    ∀ᶠ n : ℕ in atTop, C * (extraLeft n).length * (extraRight n).length ≤ n :=
  eventually_band_product
    (fun n => (smallPrimes_nodup n).filter _) extraLeft_eq
    (fun n => (primes_nodup n).filter _) extraRight_eq
    (by norm_num) (by norm_num) (by norm_num) C

#print axioms eventually_small_product
#print axioms eventually_rect_product
#print axioms eventually_extra_rect_product

end Erdos688.Bands
