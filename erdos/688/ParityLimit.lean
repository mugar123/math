import ParityMargin

/-!
# Consecuencia asintótica en el valor frontera

Si el recuento de primos y las dos evaluaciones de la función de lisos
satisfacen las estimaciones indicadas, quedan huecos para todo centro
en el intervalo. Las estimaciones analíticas no se postulan como axiomas.
-/

namespace Erdos688.Center.Side
open Filter

variable {N t e y : ℕ → ℝ}

theorem eventually_small (ht : ∀ᶠ n in atTop, 0 < t n)
    (hN : Tendsto (fun n => N n / t n) atTop (nhds 0))
    (he : Tendsto (fun n => e n / t n) atTop (nhds 0)) :
    ∀ᶠ n in atTop, 2*N n + 16*e n ≤ t n / 10 := by
  have hc := ((hN.const_mul 2).add (he.const_mul 16)).eventually_lt_const
    (by norm_num : (2:ℝ)*0 + 16*0 < 1/10)
  filter_upwards [ht,hc] with n hn hm
  change 2*(N n / t n) + 16*(e n / t n) < 1/10 at hm
  rw [←mul_div_assoc,←mul_div_assoc,←add_div,div_lt_iff₀ hn] at hm
  linarith only [hm]

/-- En la aplicación N = log(n)/n, t = D/log(n), e = O(1/log(n)).
La conclusión es simultánea en todos los centros y elecciones libres. -/
theorem critical_holes (ht : ∀ᶠ n in atTop, 0 < t n)
    (ht₀ : Tendsto t atTop (nhds 0))
    (hN : Tendsto (fun n => N n / t n) atTop (nhds 0))
    (he : Tendsto (fun n => e n / t n) atTop (nhds 0))
    (hp : ∀ᶠ n in atTop, 0 ≤ N n) (hy : ∀ᶠ n in atTop, ⌊y n⌋₊ ≤ n/4)
    (hs : ∀ᶠ n in atTop, Estimates n (y n) (N n) 1 (t n) (e n)) :
    ∀ᶠ n in atTop, ∀ b ≤ n, ∀ a : ℕ → ℕ,
      t n / 20 < N n * (holes n b (y n) a).card := by
  have hu := ht₀.eventually_lt_const (by norm_num : (0:ℝ) < 1/2)
  filter_upwards [eventually_ge_atTop 8,ht,hu,hp,hy,hs,eventually_small ht hN he]
    with n hn ht' hu' hp' hy' hs' hsmall
  exact fun _ hb => endpoint_gap hn hb hy' hp' ht' hu'.le hs' hsmall

theorem critical_obstruction (ht : ∀ᶠ n in atTop, 0 < t n)
    (ht₀ : Tendsto t atTop (nhds 0))
    (hN : Tendsto (fun n => N n / t n) atTop (nhds 0))
    (he : Tendsto (fun n => e n / t n) atTop (nhds 0))
    (hp : ∀ᶠ n in atTop, 0 ≤ N n) (hy : ∀ᶠ n in atTop, ⌊y n⌋₊ ≤ n/4)
    (hs : ∀ᶠ n in atTop, Estimates n (y n) (N n) 1 (t n) (e n)) :
    ∀ᶠ n in atTop, ∀ b ≤ n, ¬FixedThrough n b ⌊y n⌋₊ (n/4) := by
  filter_upwards [ht,critical_holes ht ht₀ hN he hp hy hs] with n hn hc
  intro b hb h
  obtain ⟨a,ha⟩ := cover_iff.mp h
  have hx := hc b hb a
  rw [ha,Nat.cast_zero,mul_zero] at hx
  linarith only [hn,hx]

#print axioms eventually_small
#print axioms critical_holes
#print axioms critical_obstruction
end Erdos688.Center.Side

