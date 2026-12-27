import PackReal

/-!
# Condiciones de escala para los caminos

u y v son los extremos de los primos en escala logarítmica.
τ fija el grado mínimo y η el número de coeficientes admitidos.
-/
open Filter Topology
namespace Erdos688.Pack
open Finset Energy Window PrimeBridge Bands Sync

structure RangeOK (u v η τ : ℝ) : Prop where
  lower : 9/25 ≤ u
  upper : v < 1/2
  ordered : u ≤ v
  eta : 0 ≤ η
  small : η < u
  tau : 0 < τ
  first : 3*v - 2*τ < 1
  second : 3*v - 3*τ + (1-2*u-η)/2 < 1
  third : 3*v - τ + (η+(1-2*u)-v)/4 < 1

theorem scale_budget {v b η τ w ε : ℝ} (he : 0 < ε)
    (h1 : 4*v < 4*w+4*τ) (h2 : 4*v+2*b < 4*w+8*τ+2*η) (h3 : 3*v+η+b < 4*w) :
    ∀ᶠ n : ℕ in atTop,
      4096*((n:ℝ)^v)^4 ≤ (ε*(n:ℝ)^w)^4/3*((n:ℝ)^τ)^4 ∧
      2359296*((n:ℝ)^v)^4*(2*(n:ℝ)^b)^2 ≤ (ε*(n:ℝ)^w)^4/3*((n:ℝ)^τ)^8*((n:ℝ)^η)^2 ∧
      576*((n:ℝ)^v)^3*(2*(n:ℝ)^η)*(2*(n:ℝ)^b) ≤ (ε*(n:ℝ)^w)^4/3 := by
  have he' : 0 < ε^4/3 := by positivity
  filter_upwards [eventually_gt_atTop (0:ℕ),
    smaller_scale (C:=4096) h1 he',smaller_scale (C:=2359296*4) h2 he',
    smaller_scale (C:=576*4) h3 he'] with n hn ha hb hc
  have hn' := Nat.cast_pos (α:=ℝ) |>.mpr hn
  have pow (r : ℝ) (k : ℕ) : ((n:ℝ)^r)^k = (n:ℝ)^((k:ℝ)*r) := by
    rw [mul_comm (k:ℝ),Real.rpow_mul_natCast hn'.le]
  rw [Real.rpow_add hn'] at ha
  rw [Real.rpow_add hn',Real.rpow_add hn',Real.rpow_add hn'] at hb
  rw [Real.rpow_add hn',Real.rpow_add hn'] at hc
  simp only [mul_pow,pow,Nat.cast_ofNat]
  exact ⟨by linarith only [ha],by linarith only [hb],by linarith only [hc]⟩

theorem band_admissible {n : ℕ} {u v : ℝ} {S : Finset ℕ}
    (hn : 1 < n) (hu : 9/25 ≤ u) (hv : v ≤ 1) (hs : S ⊆ band n u v) :
    ∀ p ∈ S, Admissible n p := by
  intro p h
  have H := band_inside hn.le hu hv (hs h)
  rw [← primes_eq_band n hn] at H
  exact (mem_primes n p).mp (List.mem_toFinset.mp H)

theorem step_ceiling {n : ℕ} {u v : ℝ} {S : Finset ℕ} (hn : 1 < n)
    (hs : S ⊆ band n u v) :
    ∀ p ∈ S, ∀ q ∈ S, n ≤ ⌈(n:ℝ)^(1-2*u)⌉₊*(p*q) := by
  intro p hp q hq
  have hn' : 0 < (n:ℝ) := Nat.cast_pos.mpr (by omega)
  apply Nat.cast_le (α:=ℝ) |>.mp
  push_cast
  calc
    _ = (n:ℝ)^(1-2*u)*((n:ℝ)^u*(n:ℝ)^u) := by
      rw [← Real.rpow_add hn',← Real.rpow_add hn',show 1-2*u+(u+u)=1 by ring,Real.rpow_one]
    _ ≤ _ := mul_le_mul (Nat.le_ceil _) (mul_le_mul ((mem_band ..).mp (hs hp)).1.1.le
      ((mem_band ..).mp (hs hq)).1.1.le (by positivity) (by positivity)) (by positivity) (by positivity)

theorem eventual_walk_bound {u v η τ ε : ℝ} (ho : RangeOK u v η τ) (he : 0 < ε) :
    ∀ᶠ n : ℕ in atTop, ∀ (S E : Finset ℕ) (a : ℕ → ℕ),
      S ⊆ band n u v → E ⊆ interval n → ∀ x : ℕ, (n:ℝ)^τ ≤ degree S a x →
      (walks S E a x : ℝ) ≤ ε*(n:ℝ)^(1+τ-2*v)*(degree S a x:ℝ)^2 := by
  have hb : 0 ≤ 1-2*u := by linarith [ho.upper,ho.ordered]
  have hu := ho.eta
  have hf := scale_budget (b:=1-2*u) (v:=v) (τ:=τ) (η:=η) (w:=1+τ-2*v) he
    (by linarith [ho.first]) (by linarith [ho.second]) (by linarith [ho.third])
  filter_upwards [eventually_gt_atTop (1:ℕ),hf,
    smaller_scale (C:=2) ho.small (show (0:ℝ)<1 by norm_num)] with n hn h hU S E a hs hE x hx
  have hn' : 1 ≤ (n:ℝ) := by exact_mod_cast hn.le
  let U := ⌈(n:ℝ)^η⌉₊
  let K := ⌈(n:ℝ)^(1-2*u)⌉₊
  have hU1 : 1 ≤ U := Nat.ceil_pos.mpr (by positivity)
  have hK1 : 1 ≤ K := Nat.ceil_pos.mpr (by positivity)
  have hl (p) (hp : p ∈ S) : U < p := by
    rw [one_mul] at hU
    exact Nat.cast_lt.mp (((round_two hn' hu).trans_lt hU).trans ((mem_band ..).mp (hs hp)).1.1)
  exact walk_bound a hn (band_admissible hn ho.lower (by linarith [ho.upper]) hs) hE
    hU1 hl hK1 (step_ceiling hn hs) x (band_card_power n hs) (by positivity) hx (by positivity)
    (by positivity) (Nat.le_ceil _) (round_two hn' hu) (round_two hn' hb) h.1 h.2.1 h.2.2

#print axioms scale_budget
#print axioms step_ceiling
#print axioms eventual_walk_bound
end Erdos688.Pack
