import FixedScale

/-!
# De progresiones completas a una cota para la unión local

Un argumento de proyecciones para cualquier longitud fija k se aplica en
todos los bloques completos de 2 k Q enteros. Cada módulo de (Q, 2Q]
aporta su propio paso, cualquiera que sea el origen de la progresión.
-/

open Filter
namespace Erdos688.Local
open Finset Bands

/-- Se usa un conjunto de pasos, sin contar veces distintas de un mismo paso. -/
def Projection (k u v : ℕ) : Prop :=
  ∀ D A : Finset ℕ, (∀ d ∈ D, ∃ x : ℕ, ∀ j : ℕ, j < k → x+j*d ∈ A) →
    D.card ^ u ≤ A.card ^ v

def slice (V : Finset ℕ) (w i : ℕ) :=
  V.filter fun m => (m-1) / w = i

private theorem residue_in (r A q : ℕ) (hq : 0 < q) :
    ∃ x : ℕ, A ≤ x ∧ x < A+q ∧ r % q = x % q := by
  let y := (r+(q-1)*A)%q
  have hy : y < q := Nat.mod_lt _ hq
  refine ⟨y+A,by omega,by omega,?_⟩
  have he : r+(q-1)*A+A = r+q*A := by
    rw [add_assoc, ← Nat.succ_mul, show (q-1).succ = q by omega]
  unfold y
  rw [Nat.mod_add_mod,he,Nat.add_mul_mod_self_left]

/-- Todas las clases de la franja diádica dan k términos en cada bloque. -/
theorem full_in_slice {L Q i k : ℕ} (b : ℕ → ℕ) (hk : 0 < k)
    (hi : i < L / (2*k*Q))
    (hs : mods (2*Q) Q ⊆ band L (3/4) (99/100)) :
    ∀ q ∈ mods (2*Q) Q, ∃ x : ℕ, ∀ j : ℕ, j < k →
      x+j*q ∈ slice (target L b) (2*k*Q) i := by
  intro q hq
  have hp := (mem_filter.mp hq).2.pos
  have hq' := (mem_Ioc.mp (mem_filter.mp hq).1).2
  let w := 2*k*Q
  have hQ : 0 < Q := by omega
  have hw : 0 < w := by unfold w; positivity
  have hlast : (i+1)*w ≤ L := (Nat.le_div_iff_mul_le hw).mp hi
  obtain ⟨x,hl,hu,he⟩ := residue_in (b q) (i*w+1) q hp
  refine ⟨x,?_⟩
  intro j hj
  have hend : (j+1)*q ≤ w := (Nat.mul_le_mul hj hq').trans (le_of_eq (by unfold w; ring))
  rw [Nat.succ_mul] at hend hlast
  have hlo : i*w+1 ≤ x+j*q := by omega
  have hhi : x+j*q ≤ i*w+w := by omega
  refine mem_filter.mpr ⟨?_,?_⟩
  · unfold target
    simp only [mem_filter]
    refine ⟨mem_Icc.mpr ⟨by omega,by omega⟩,q,hs hq,?_⟩
    rwa [Nat.add_mul_mod_self_right]
  change (x+j*q-1)/w = i
  exact le_antisymm (Nat.le_of_lt_succ ((Nat.div_lt_iff_lt_mul hw).mpr
    (by rw [Nat.succ_mul]; omega))) ((Nat.le_div_iff_mul_le hw).mpr (by omega))

theorem union_of_projection {k u v L Q : ℕ} (hk : 0 < k) (hv : 0 < v)
    (hproj : Projection k u v) (b : ℕ → ℕ)
    (hs : mods (2*Q) Q ⊆ band L (3/4) (99/100)) :
    ((L/(2*k*Q):ℕ):ℝ) * ((mods (2*Q) Q).card:ℝ)^((u:ℝ)/v) ≤
      ((target L b).card:ℝ) := by
  let w := 2*k*Q
  let N := L/w
  let s := (mods (2*Q) Q).card
  have each (i : ℕ) (hi : i ∈ range N) :
      (s:ℝ)^((u:ℝ)/v) ≤ ((slice (target L b) w i).card:ℝ) := by
    have hc : s^u ≤ (slice (target L b) w i).card^v :=
      hproj _ _ (full_in_slice b hk (mem_range.mp hi) hs)
    apply le_of_pow_le_pow_left₀ (n := v) hv.ne' (by positivity)
    rw [← Real.rpow_mul_natCast (Nat.cast_nonneg s),
      div_mul_cancel₀ _ (by positivity : (v:ℝ) ≠ 0), Real.rpow_natCast]
    exact_mod_cast hc
  have hsum : (∑ i ∈ range N, (slice (target L b) w i).card) ≤ (target L b).card := by
    unfold slice
    rw [sum_card_fiberwise_eq_card_filter _ (range N) (fun m => (m-1)/w)]
    exact card_filter_le _ _
  calc
    _ = ∑ _i ∈ range N, (s:ℝ)^((u:ℝ)/v) := by rw [sum_const, nsmul_eq_mul,card_range]
    _ ≤ ∑ i ∈ range N, ((slice (target L b) w i).card:ℝ) := sum_le_sum each
    _ ≤ _ := by exact_mod_cast hsum

private theorem large {a : ℝ} (ha : 0 < a) (c : ℝ) :
    ∀ᶠ L : ℕ in atTop, c ≤ (L:ℝ)^a := by
  have hn : Tendsto (fun n : ℕ => (n : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  exact ((tendsto_rpow_atTop ha).comp hn).eventually (eventually_ge_atTop c)

theorem eventually_slices {k : ℕ} (hk : 0 < k) :
    ∀ᶠ L : ℕ in atTop, (L:ℝ)^((1:ℝ)/4) / (4*k) ≤ ((L/(2*k*scale L):ℕ):ℝ) := by
  filter_upwards [large (by norm_num : (0:ℝ) < 1/4) (4*k),eventually_gt_atTop (1:ℕ)]
    with L hh hL
  let N := L/(2*k*scale L)
  have hL' : 1 < (L:ℝ) := by exact_mod_cast hL
  have h0 := zero_lt_one.trans hL'
  have hs : 0 < scale L := Nat.floor_pos.mpr (Real.one_le_rpow hL'.le (by norm_num))
  have hd : L < (N+1)*(2*k*scale L) := by
    rw [Nat.succ_mul]
    exact Nat.lt_div_mul_add (by positivity)
  have hd' : (L:ℝ) < ((N:ℝ)+1)*(2*k*(scale L:ℝ)) := by exact_mod_cast hd
  have h : (L:ℝ)^((1:ℝ)/4) < ((N:ℝ)+1)*(2*k) := by
    apply lt_of_mul_lt_mul_right _ (Real.rpow_nonneg h0.le ((3:ℝ)/4))
    rw [← Real.rpow_add h0, show (1:ℝ)/4+3/4 = 1 by norm_num, Real.rpow_one,mul_assoc]
    exact hd'.trans_le (mul_le_mul_of_nonneg_left
      (mul_le_mul_of_nonneg_left (scale_le L) (by positivity)) (by positivity))
  change (L:ℝ)^((1:ℝ)/4) / (4*k) ≤ (N:ℝ)
  rw [div_le_iff₀ (by positivity)]
  linarith only [h,hh]

theorem projected_explicit {k u v : ℕ} (hk : 0 < k) (hv : 0 < v)
    (hproj : Projection k u v) :
    ∀ᶠ L : ℕ in atTop, ∀ b : ℕ → ℕ,
      (L:ℝ)^((1:ℝ)/4 + (3/4)*(u/v)) / (4*k * (2 * Real.log L)^((u:ℝ)/v)) ≤
        ((target L b).card:ℝ) := by
  filter_upwards [eventually_gt_atTop (1:ℕ), eventually_slices hk, eventually_scale_real,
    eventually_scale_subset] with L hL hn hs hm b
  have hp : 1 < (L:ℝ) := by exact_mod_cast hL
  have h0 := zero_lt_one.trans hp
  have hl := Real.log_pos hp
  refine le_trans ?_ (union_of_projection hk hv hproj b hm)
  refine le_trans (le_of_eq ?_) (mul_le_mul hn
    (Real.rpow_le_rpow (by positivity) hs (by positivity : (0:ℝ) ≤ u/v))
      (by positivity) (by positivity))
  conv =>
    rhs
    rw [Real.div_rpow (by positivity) (by positivity), ← Real.rpow_mul h0.le,
      div_mul_div_comm, ← Real.rpow_add h0]

theorem projected_power {k u v : ℕ} (hk : 0 < k) (hu : 0 < u) (hv : 0 < v)
    (hproj : Projection k u v) {a : ℝ} (ha : a < 1/4 + (3/4)*((u:ℝ)/v)) :
    ∀ᶠ L : ℕ in atTop, ∀ b : ℕ → ℕ, (L:ℝ)^a ≤ ((target L b).card:ℝ) := by
  let r := (u:ℝ)/v
  have hr : 0 < r := by unfold r; positivity
  have hlt : (a-1/4)/r < 3/4 := (div_lt_iff₀ hr).mpr (by unfold r; linarith)
  obtain ⟨β,hβ,hβ'⟩ := exists_between hlt
  have hγ : 0 < 1/4 + β*r - a := by linarith [(div_lt_iff₀ hr).mp hβ]
  filter_upwards [eventually_gt_atTop (0:ℕ), eventually_slices hk, eventually_scale_lower hβ',
    eventually_scale_subset, large hγ (4*k)] with L hL hn hs hm he b
  have h0 : (0:ℝ) < L := Nat.cast_pos.mpr hL
  refine le_trans ?_ (union_of_projection hk hv hproj b hm)
  refine le_trans ?_ (mul_le_mul hn
    (Real.rpow_le_rpow (by positivity) hs hr.le) (by positivity) (by positivity))
  rw [← Real.rpow_mul h0.le,div_mul_eq_mul_div, ← Real.rpow_add h0]
  apply (le_div_iff₀ (by positivity : (0:ℝ) < 4*k)).mpr
  rw [Real.rpow_sub h0] at he
  rw [mul_comm]
  exact (le_div_iff₀ (by positivity)).mp he

#print axioms full_in_slice
#print axioms union_of_projection
#print axioms projected_explicit
#print axioms projected_power
end Erdos688.Local
