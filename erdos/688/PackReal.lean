import PackWalk

/-!
# Un presupuesto para el cuarto momento

Se separan las tres condiciones de tamaño antes de introducir las
potencias reales y los redondeos.
-/
open Filter Topology
namespace Erdos688.Pack
open Finset Energy Window PrimeBridge

theorem walk_budget {m P U K D R : ℝ} (hm : 0 ≤ m)
    (hu : 0 < U) (hR : 0 ≤ R)
    (h : m^4 * U^2 ≤ 4096*P^4*D^4*U^2 + 2359296*P^4*K^2 + 576*P^3*U^3*K*D^8)
    (h1 : 4096*P^4 ≤ R^4/3*D^4) (h2 : 2359296*P^4*K^2 ≤ R^4/3*D^8*U^2)
    (h3 : 576*P^3*U*K ≤ R^4/3) : m ≤ R*D^2 := by
  have ha := mul_le_mul_of_nonneg_right h1 (by positivity : 0 ≤ D^4*U^2)
  have hc := mul_le_mul_of_nonneg_right h3 (by positivity : 0 ≤ D^8*U^2)
  have h4 : m^4 ≤ (R*D^2)^4 := by
    apply (mul_le_mul_iff_left₀ (sq_pos_of_pos hu)).mp
    linarith only [h,h2,ha,hc]
  exact (pow_le_pow_iff_left₀ hm (by positivity) (by decide : 4 ≠ 0)).mp h4

theorem walk_bound {n U K : ℕ} {S E : Finset ℕ} (a : ℕ → ℕ)
    (hn : 1 < n) (hp : ∀ p ∈ S, Admissible n p) (hE : E ⊆ interval n)
    (hu : 1 ≤ U) (hl : ∀ p ∈ S, U < p) (hk : 1 ≤ K)
    (hK : ∀ p ∈ S, ∀ q ∈ S, n ≤ K*(p*q)) (x : ℕ)
    {P t R A B : ℝ} (hP : (S.card:ℝ) ≤ P) (ht : 0 ≤ t) (hD : t ≤ degree S a x)
    (hR : 0 ≤ R) (hA : 0 ≤ A) (ha : A ≤ U) (ha' : (U:ℝ) ≤ 2*A) (hb : (K:ℝ) ≤ 2*B)
    (h1 : 4096*P^4 ≤ R^4/3*t^4) (h2 : 2359296*P^4*(2*B)^2 ≤ R^4/3*t^8*A^2)
    (h3 : 576*P^3*(2*A)*(2*B) ≤ R^4/3) :
    (walks S E a x:ℝ) ≤ R*(degree S a x:ℝ)^2 := by
  have hs : 0 ≤ P := (Nat.cast_nonneg _).trans hP
  have hU : 0 < (U:ℝ) := Nat.cast_pos.mpr hu
  have h := walks_fourth a hn hp hE hu hl hk hK x
  have hr := Nat.cast_le (α:=ℝ) |>.mpr h
  push_cast at hr
  apply walk_budget (Nat.cast_nonneg _) hU hR hr
  · exact le_trans (by gcongr) (h1.trans (by gcongr))
  · exact le_trans (by gcongr) (h2.trans (by gcongr))
  · exact le_trans (by gcongr) h3

theorem round_two {n u : ℝ} (hn : 1 ≤ n) (hu : 0 ≤ u) : (⌈n^u⌉₊:ℝ) ≤ 2*n^u := by
  have h := Real.one_le_rpow hn hu
  linarith [Nat.ceil_lt_add_one (zero_le_one.trans h)]

theorem smaller_scale {x y C ε : ℝ} (h : x < y) (he : 0 < ε) :
    ∀ᶠ n : ℕ in atTop, C*(n:ℝ)^x < ε*(n:ℝ)^y := by
  have hf := (tendsto_rpow_atTop (sub_pos.mpr h)).comp
    (tendsto_natCast_atTop_atTop (R:=ℝ))
  filter_upwards [hf.eventually (eventually_gt_atTop (C/ε)),eventually_gt_atTop (0:ℕ)]
    with n hi hn
  have hn' := Nat.cast_pos (α:=ℝ) |>.mpr hn
  change C/ε < (n:ℝ)^(y-x) at hi
  rw [Real.rpow_sub hn'] at hi
  rw [mul_comm ε]
  exact (div_lt_div_iff₀ he (Real.rpow_pos_of_pos hn' _)).mp hi

#print axioms walk_bound
#print axioms smaller_scale
end Erdos688.Pack
