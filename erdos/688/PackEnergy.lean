import PackScale

/-!
# Dispersión de la suma de cuadrados

El resultado en este módulo no exige una cobertura. Vale para todas
las clases elegidas y para conjuntos de posiciones elegidos a posteriori.
-/
open Filter Topology
namespace Erdos688.Pack
open Finset Energy Window PrimeBridge Bands Sync

theorem mass_algebra {n t z M P F ε : ℝ} (ht : 0 < t) (hz : z ≤ 2*t)
    (hn : 0 ≤ n) (he : 0 ≤ ε)
    (hP : P^2 ≤ ε*n) (hinit : t*M ≤ P^2*(t+4*F)) (hprod : P^2*F ≤ ε*n*z) :
    M ≤ 9*ε*n := by
  apply (mul_le_mul_iff_right₀ ht).mp
  have ha := mul_le_mul_of_nonneg_right hP ht.le
  have hb := mul_le_mul_of_nonneg_left hz (mul_nonneg he hn)
  linarith only [ha,hb,hinit,hprod]

theorem eventual_high {u v η τ ε : ℝ} (ho : RangeOK u v η τ) (he : 0 < ε) :
    ∀ᶠ n : ℕ in atTop, ∀ (S E : Finset ℕ) (a : ℕ → ℕ),
      S ⊆ band n u v → E ⊆ interval n → (∀ x ∈ E, (n:ℝ)^τ ≤ degree S a x) →
      ∑ x ∈ E, (degree S a x:ℝ)^2 ≤ ε*n := by
  let e := ε/18
  have he' : 0 < e := by unfold e;positivity
  have hf := (tendsto_rpow_atTop ho.tau).comp (tendsto_natCast_atTop_atTop (R:=ℝ))
  filter_upwards [eventually_gt_atTop (1:ℕ),hf.eventually (eventually_ge_atTop 4),
    eventual_walk_bound ho he',
    smaller_scale (C:=1) (show 2*v < 1 by linarith [ho.upper]) he']
    with n hn h4 hw hs' S E a hs hE hd
  let T := ⌈(n:ℝ)^τ⌉₊
  let F := e*(n:ℝ)^(1+τ-2*v)
  have hn' := Nat.cast_pos (α:=ℝ) |>.mpr (Nat.zero_lt_of_lt hn)
  change 4 ≤ (n:ℝ)^τ at h4
  have hT : (n:ℝ)^τ ≤ T := Nat.le_ceil _
  have ht4 : 4 ≤ T := by exact_mod_cast h4.trans hT
  have ht : 2 ≤ T := by omega
  have hd' (x) (hx : x ∈ E) : T ≤ degree S a x := Nat.ceil_le.mpr (hd x hx)
  have hF : 0 ≤ F := by unfold F;positivity
  have hp := band_admissible hn ho.lower (by linarith [ho.upper]) hs
  have h0 := walks_to_mass a hp hE hd' ht hF (fun x hx => hw S E a hs hE x (hd x hx))
  have hs2 : (S.card:ℝ)^2 ≤ (n:ℝ)^(2*v) := by
    refine (pow_le_pow_left₀ (Nat.cast_nonneg _) (band_card_power n hs) 2).trans ?_
    rw [← Real.rpow_mul_natCast hn'.le]
    push_cast
    rw [mul_comm v]
  rw [one_mul,Real.rpow_one] at hs'
  have h1 : (S.card:ℝ)^2 * F ≤ e*n*(n:ℝ)^τ := by
    refine (mul_le_mul_of_nonneg_right hs2 hF).trans (le_of_eq ?_)
    unfold F
    rw [mul_left_comm,← Real.rpow_add hn',show 2*v+(1+τ-2*v) = 1+τ by ring,
      Real.rpow_add hn',Real.rpow_one,mul_assoc]
  have h2 : (n:ℝ)^τ ≤ 2*((T-2:ℕ):ℝ) := hT.trans (by exact_mod_cast (show T ≤ 2*(T-2) by omega))
  have h3 : 0 < ((T-2:ℕ):ℝ) := Nat.cast_pos.mpr (by omega)
  have hA := mass_algebra h3 h2 hn'.le he'.le (hs2.trans hs'.le) h0 h1
  have hb : (∑ x ∈ E, (degree S a x:ℝ)^2) ≤ 2*(pairMass S E a:ℝ) := by
    exact_mod_cast square_on_high (S:=S) (a:=a) (fun x hx => ht.trans (hd' x hx))
  unfold e at hA
  linarith only [hA,hb]

theorem sparse_energy {u v η τ γ ε : ℝ} (ho : RangeOK u v η τ)
    (hg : γ+2*τ < 1) (he : 0 < ε) :
    ∀ᶠ n : ℕ in atTop, ∀ (S H : Finset ℕ) (a : ℕ → ℕ),
      S ⊆ band n u v → H ⊆ interval n → (H.card:ℝ) ≤ (n:ℝ)^γ →
      ∑ x ∈ H, (degree S a x:ℝ)^2 ≤ ε*n := by
  filter_upwards [eventually_gt_atTop (0:ℕ),eventual_high ho (half_pos he),
    smaller_scale (C:=1) hg (half_pos he)] with n hn hh hl S H a hs hH hsize
  let good (x : ℕ) := (n:ℝ)^τ ≤ degree S a x
  have hf := hh S (H.filter good) a hs ((filter_subset _ _).trans hH)
    (fun _ hx => (mem_filter.mp hx).2)
  have hn' : 0 < (n:ℝ) := Nat.cast_pos.mpr hn
  rw [one_mul,Real.rpow_one] at hl
  have hb : ∑ x ∈ H with ¬good x, (degree S a x:ℝ)^2 ≤ ε/2*n := by
    calc
      _ ≤ ∑ _x ∈ H with ¬good _x, ((n:ℝ)^τ)^2 :=
        sum_le_sum fun x hx => pow_le_pow_left₀ (Nat.cast_nonneg _) (le_of_not_ge (mem_filter.mp hx).2) 2
      _ ≤ (n:ℝ)^γ*((n:ℝ)^τ)^2 := by
        rw [sum_const,nsmul_eq_mul]
        exact mul_le_mul_of_nonneg_right
          ((Nat.cast_le.mpr (card_filter_le _ _)).trans hsize) (sq_nonneg _)
      _ = (n:ℝ)^(γ+2*τ) := by
        rw [← Real.rpow_mul_natCast hn'.le,← Real.rpow_add hn']
        push_cast
        rw [mul_comm τ]
      _ ≤ _ := hl.le
  rw [← sum_filter_add_sum_filter_not H good]
  linarith only [hb,hf]

#print axioms eventual_high
#print axioms sparse_energy
end Erdos688.Pack
