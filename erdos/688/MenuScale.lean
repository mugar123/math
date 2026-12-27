import SieveConclusion

/-!
# El margen de las listas a escala unitaria

Escribimos s para la masa de los primos, a para la densidad ideal y
a*r para la densidad inferior. Usamos t=H/n, y=N²/(n a³),
d=diagonal/a² y z=Q²/H. No dividimos por N ni por s.
-/
namespace Erdos688.MenuBound
open Finset Anchor
open scoped Real

noncomputable def factor : ℝ := 2+2*(2*π)^2

noncomputable def left (a s y d z k : ℝ) : ℝ :=
  (k+y) + (1/2)*40^2*factor*d +
    Real.sqrt ((s^2/2+a^3*y/2)*y*factor*(1+z))

noncomputable def right (a s y d z t r w : ℝ) : ℝ :=
  ((s^2-a^2*d)/2 - t*s^2/2 - 3*a^3*y/2 - w) * ((r^2-z)*r)

theorem scale_root {n H a : ℝ} (hn : 0 < n) (hH : 0 < H) (ha : 0 < a)
    (s y z : ℝ) :
    Real.sqrt ((n*s^2/2+n*a^3*y/2) * (n*a^3*y * (factor*H*a*(H*a^2+a^2*(H*z))))) =
      H*n*a^3 * Real.sqrt ((s^2/2+a^3*y/2)*y*factor*(1+z)) := by
  rw [← Real.sqrt_sq (show 0 ≤ H*n*a^3 by positivity), ← Real.sqrt_mul (sq_nonneg _)]
  congr 1
  ring

/-- Se recupera el criterio finito de B-177 con D de B-181. -/
theorem scale_margin {n H : ℕ} (P : Finset ℕ) {a y d z t Q k r w : ℝ}
    (hn : 0 < (n:ℝ)) (hH : 0 < (H:ℝ)) (ha : 0 < a)
    (hy : (P.card : ℝ)^2 = n*a^3*y) (hd : Sync.diag P = a^2*d)
    (hz : Q^2 = H*z) (ht : (H:ℝ) = n*t)
    (h : left a (Sync.weight P) y d z k < right a (Sync.weight P) y d z t r w) :
    Margin n H P (n*w) (Sieve.constant H * a) 40 (n*a^3*k) (a*r) a (a*Q) := by
  have he : Sieve.constant H = factor*H := rfl
  have hm := mul_lt_mul_of_pos_left h (show 0 < (H:ℝ)*n*a^3 by positivity)
  rw [Margin, upperCount, lowerCount, he, hd, hy, mul_pow a Q, hz,
    scale_root hn hH ha]
  unfold left right at hm
  rw [ht] at hm ⊢
  convert hm using 1 <;> ring

#print axioms scale_root
#print axioms scale_margin

end Erdos688.MenuBound
