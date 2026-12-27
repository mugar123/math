import ShiftMargin

/-!
# Consecuencias asintóticas bajo recuentos explícitos

Las estimaciones para los cambios pueden restringirse a asignaciones
con a lo sumo 1/N huecos. Las demás satisfacen el déficit directamente.
-/
namespace Erdos688.Center.Shift
open Filter Side

structure Regime (z D : ℕ → ℕ) (y N t e U R : ℕ → ℝ) (C : ℝ) : Prop where
  positive : ∀ᶠ n in atTop, 0 < t n
  shrink : Tendsto t atTop (nhds 0)
  mesh : Tendsto (fun n => N n / t n) atTop (nhds 0)
  error : Tendsto (fun n => e n / t n) atTop (nhds 0)
  fine : Tendsto U atTop atTop
  coarse : Tendsto R atTop atTop
  scale : ∀ᶠ n in atTop, 0 ≤ N n
  short : ∀ᶠ n in atTop, ⌊y n⌋₊ ≤ n/4
  original : ∀ᶠ n in atTop, Estimates n (y n) (N n) 1 (t n) (e n)
  changes : ∀ᶠ n in atTop, ∀ b ≤ n, ∀ a : ℕ → ℕ,
    N n*(uncovered n b (z n) (y n) a).card ≤ 1 →
    Counts n b (z n) (D n) (y n) a (N n) (e n) (U n) C (R n)

variable {z D : ℕ → ℕ} {y N t e U R : ℕ → ℝ} {C : ℝ}

theorem small_error (h : Regime z D y N t e U R C) :
    ∀ᶠ n in atTop, 2*N n + 19*e n ≤ t n/10 := by
  have hc := ((h.mesh.const_mul 2).add (h.error.const_mul 19)).eventually_lt_const
    (by norm_num : (2:ℝ)*0 + 19*0 < 1/10)
  filter_upwards [h.positive,hc] with n hn hm
  change 2*(N n / t n) + 19*(e n / t n) < 1/10 at hm
  rw [←mul_div_assoc,←mul_div_assoc,←add_div,div_lt_iff₀ hn] at hm
  linarith only [hm]

theorem critical_balance (h : Regime z D y N t e U R C) :
    ∀ᶠ n in atTop, ∀ b ≤ n, ∀ a : ℕ → ℕ,
      let w := N n*(uncovered n b (z n) (y n) a).card
      t n/20 < w ∧ (w ≤ 1 → t n/20 + U n*mass n b (z n) (y n) a / 32 < w) := by
  have ht := h.shrink.eventually_lt_const (by norm_num : (0:ℝ) < 1/2)
  filter_upwards [eventually_ge_atTop 8,h.positive,ht,h.scale,h.short,h.original,h.changes,
    h.fine.eventually (eventually_ge_atTop 0),
    h.fine.eventually (eventually_ge_atTop (32*C)),
    h.coarse.eventually (eventually_ge_atTop 140),small_error h]
    with n hn hp ht hN hy hs hc hu hv hr he
  intro b hb a
  dsimp only
  by_cases hh : N n*(uncovered n b (z n) (y n) a).card ≤ 1
  · have hm := critical_net hn hb hy hN hp ht.le hs (hc b hb a hh) hh hr he hu hv
    have hz := mul_nonneg hu (mass_pos (n:=n) (b:=b) (z:=z n) (y:=y n) (a:=a))
    exact ⟨by linarith only [hz,hm],fun _ => hm⟩
  exact ⟨by linarith only [ht,hh],fun h => False.elim (hh h)⟩

theorem critical_obstruction (h : Regime z D y N t e U R C) :
    ∀ᶠ n in atTop, ∀ b ≤ n, ¬Possible n b (z n) (y n) := by
  filter_upwards [h.positive,critical_balance h] with n hn hc
  intro b hb h
  obtain ⟨a,ha⟩ := cover_iff.mp h
  have hx := (hc b hb a).1
  rw [ha,Nat.cast_zero,mul_zero] at hx
  linarith only [hx,hn]

theorem mass_limit (h : Regime z D y N t e U R C) (A : ℝ) :
    ∀ᶠ n in atTop, ∀ b ≤ n, ∀ a : ℕ → ℕ,
      N n*(uncovered n b (z n) (y n) a).card ≤ A*t n →
      U n*mass n b (z n) (y n) a < 32*A*t n := by
  have ha := (h.shrink.const_mul A).eventually_lt_const (by simp : A*0 < (1:ℝ))
  filter_upwards [h.positive,critical_balance h,ha] with n hn hc ht
  intro b hb a hu
  have hm := (hc b hb a).2 (hu.trans ht.le)
  linarith only [hm,hu,hn]

#print axioms critical_balance
#print axioms critical_obstruction
#print axioms mass_limit
end Erdos688.Center.Shift
