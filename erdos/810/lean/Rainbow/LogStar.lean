module

public import Rainbow.Graph
public import Mathlib.Algebra.Order.Archimedean.Real.Basic
public import Mathlib.Order.Filter.AtTopBot.Basic

/-! Log-star is defined by inverse towers, so no rounding of real logarithms is needed. -/
@[expose] public section
namespace Rainbow
open scoped Classical
noncomputable section

lemma tower_dominated (n : ℕ) : ∃ j : ℕ, n ≤ tower j 1 := by
  refine ⟨n, ?_⟩
  induction n with
  | zero => simp
  | succ n ih =>
    exact Nat.succ_le_of_lt (lt_of_le_of_lt ih Nat.lt_two_pow_self)

/-- Least j with n ≤ T_j(1). -/
def logStar (n : ℕ) : ℕ := Nat.find (tower_dominated n)

lemma logStar_le {n j : ℕ} : logStar n ≤ j ↔ n ≤ tower j 1 := by
  exact ⟨fun h => (Nat.find_spec (tower_dominated n)).trans (tower_mono 1 h),
    Nat.find_min' (tower_dominated n)⟩

lemma logStar_pos {n : ℕ} (h : 2 ≤ n) : 0 < logStar n := by
  rw [← not_le, logStar_le, tower_zero]
  omega

private lemma seed_bound (r : ℕ) : 2*r+7 ≤ tower (r+3) 1 := by
  induction r with
  | zero => norm_num [tower]
  | succ r ih =>
    rw [show r+1+3=r+3+1 by omega, tower_step]
    have h : 2*(2*r+7) ≤ 2^(2*r+7) := by
      have hh := Nat.lt_two_pow_self (n := 2*r+6)
      rw [show 2*r+7=2*r+6+1 by omega, pow_succ]
      omega
    exact (by omega : 2*(r+1)+7 ≤ 2*(2*r+7)).trans
      (h.trans (Nat.pow_le_pow_right (by decide) ih))

private lemma seed {m : ℕ} (h : 1 ≤ m) : 32*m^2 ≤ tower (m+3) 1 := by
  have he : 2*m+5 ≤ tower (m+2) 1 := by
    obtain ⟨r, hr⟩ := Nat.exists_eq_add_of_le h
    rw [hr, show 1+r+2=r+3 by omega, show 2*(1+r)+5=2*r+7 by omega]
    exact seed_bound r
  calc
    _ ≤ 32*(2^m)^2 := by gcongr; exact (Nat.lt_two_pow_self).le
    _ = 2^(2*m+5) := by rw [pow_add, mul_comm 2 m, pow_mul]; ring
    _ ≤ _ := Nat.pow_le_pow_right (by decide) he

private lemma tower_shift {n m : ℕ} (hn : n ≤ tower m 1) (j : ℕ) :
    tower j n ≤ tower (m+j) 1 := by
  induction j with
  | zero => exact hn
  | succ j ih => exact Nat.pow_le_pow_right (by decide) ih

lemma threshold_height {C K : ℕ} (hC : 1 ≤ C) (hK : 1 ≤ K) :
    logStar (threshold C K) ≤ 21*C*K := by
  apply logStar_le.mpr
  have h : 1 ≤ C*K := Nat.mul_pos hC hK
  have hi : 32*C*K^2 ≤ 32*(C*K)^2 := by
    rw [mul_pow, mul_assoc]
    have hc : C ≤ C^2 := by nlinarith
    gcongr
  refine (tower_shift (hi.trans (seed h)) (17*C*K)).trans (tower_mono 1 ?_)
  nlinarith

lemma threshold_choice {C n : ℕ} (hC : 1 ≤ C) (hl : 21*C < logStar n) :
    ∃ K : ℕ, 1 ≤ K ∧ threshold C K ≤ n ∧ logStar n ≤ 42*C*K := by
  let K := (logStar n - 1)/(21*C)
  have hc : 0 < 21*C := by positivity
  have hk : 1 ≤ K := (Nat.le_div_iff_mul_le hc).mpr (by omega)
  have hlo : 21*C*K ≤ logStar n - 1 := Nat.mul_div_le _ _
  have hhi : logStar n - 1 < 21*C*(K+1) := by
    rw [mul_comm]
    exact (Nat.div_lt_iff_lt_mul hc).mp (Nat.lt_succ_self _)
  have ht := threshold_height hC hk
  have ha : logStar (threshold C K) < logStar n := by omega
  have hh : threshold C K < n := by
    by_contra! h
    exact ha.not_ge (logStar_le.mpr (h.trans (logStar_le.mp le_rfl)))
  refine ⟨K,hk,hh.le, ?_⟩
  apply le_trans (b := 21*C*(K+1))
  · omega
  have hmul := Nat.mul_le_mul_left (21*C) (by omega : K+1 ≤ 2*K)
  exact hmul.trans_eq (by ring)


variable {X Z : Type} [Fintype X] [Fintype Z]
open Finset

private lemma scaled_local (T : Table X Z) (S U : Finset X) {C : ℕ} (hC : 1 ≤ C)
    (hn : 2 ≤ Fintype.card X) (pal : Fintype.card Z ≤ C * Fintype.card X) :
    (count T.has S U : ℝ) ≤ S.card*(U.card:ℝ)/2 +
      84*C*(Fintype.card X:ℝ)^2/logStar (Fintype.card X) := by
  let L : ℝ := logStar (Fintype.card X)
  let n : ℝ := Fintype.card X
  have hp : 0 < L := by unfold L; exact_mod_cast logStar_pos hn
  by_cases h : 21*C < logStar (Fintype.card X)
  · obtain ⟨K,hK,large,hb⟩ := threshold_choice hC h
    apply (T.local_bound S U hC hK pal large).le.trans
    apply add_le_add le_rfl
    have hl : L ≤ 42*C*(K:ℝ) := by unfold L; exact_mod_cast hb
    apply (div_le_div_iff₀ (by positivity) hp).mpr
    change 2*n^2*L ≤ 84*(C:ℝ)*n^2*K
    linarith only [mul_le_mul_of_nonneg_left hl (_root_.sq_nonneg n)]
  have he : (count T.has S U : ℝ) ≤ n^2 := by unfold n; exact_mod_cast count_le T.has S U
  have hl : L ≤ 84*(C:ℝ) := by unfold L; exact_mod_cast (by omega :
      logStar (Fintype.card X) ≤ 84*C)
  apply he.trans
  apply le_add_of_nonneg_of_le (by positivity)
  apply (le_div_iff₀ hp).mpr
  change n^2 * L ≤ 84*(C:ℝ)*n^2
  linarith only [mul_le_mul_of_nonneg_left hl (_root_.sq_nonneg n)]

/-- Corollary 2 with an absolute constant, including the range of small orders. -/
theorem Table.log_bound (T : Table X Z) (S U : Finset X) {C : ℝ} (hC : 1 ≤ C)
    (hn : 2 ≤ Fintype.card X) (pal : (Fintype.card Z:ℝ) ≤ C * Fintype.card X) :
    (count T.has S U : ℝ) ≤ S.card*(U.card:ℝ)/2 +
      168*C*(Fintype.card X:ℝ)^2/logStar (Fintype.card X) := by
  have hm := Nat.le_ceil C
  have hc : 1 ≤ ⌈C⌉₊ := by exact_mod_cast hC.trans hm
  have hu : (⌈C⌉₊:ℝ) ≤ 2*C := by linarith [Nat.ceil_lt_add_one (by linarith : 0 ≤ C)]
  have hp := pal.trans (mul_le_mul_of_nonneg_right hm (by positivity))
  apply (scaled_local T S U hc hn (by exact_mod_cast hp)).trans
  have hh : 84*(⌈C⌉₊:ℝ) ≤ 168*C := by linarith
  gcongr

theorem graph_log_bound (G : SimpleGraph X) {f : X → X → Z} (h : RainbowC4 G f)
    {C : ℝ} (hC : 1 ≤ C) (hn : 2 ≤ Fintype.card X)
    (pal : (Fintype.card Z:ℝ) ≤ C * Fintype.card X) :
    (∀ S U : Finset X, (count G.Adj S U : ℝ) ≤ S.card*(U.card:ℝ)/2 +
      168*C*(Fintype.card X:ℝ)^2/logStar (Fintype.card X)) ∧
    (G.edgeSet.ncard : ℝ) ≤ (1/4 + 84*C/logStar (Fintype.card X)) *
      (Fintype.card X:ℝ)^2 := by
  have hr := fun S U => (adjacency G h).log_bound S U hC hn pal
  refine ⟨hr, ?_⟩
  have ht := hr univ univ
  simp only [adjacency, all_pairs, card_univ, Nat.cast_mul, Nat.cast_ofNat,
    div_eq_mul_inv] at ht
  simp only [div_eq_mul_inv]
  linarith only [ht]


private lemma palette_algebra {n m L ε e : ℝ} (hn : 0 < n) (hl : 0 < L)
    (strong : 84 < ε*L) (dense : (1/4 + ε)*n^2 ≤ e)
    (upper : e ≤ (1/4 + 84*max 1 (m/n)/L)*n^2) :
    ε/84*n*L ≤ m := by
  have hh := le_of_mul_le_mul_right (dense.trans upper) (by positivity)
  have hc : ε*L ≤ 84*(max 1 (m/n)) :=
    (le_div_iff₀ hl).mp (by linarith only [hh])
  rw [max_eq_right (by
    by_contra! h
    rw [max_eq_left h.le] at hc
    linarith only [hc,strong] : 1 ≤ m/n)] at hc
  have he : ε*L/84 ≤ m/n := (div_le_iff₀ (by norm_num : (0:ℝ) < 84)).mpr
    (by linarith only [hc])
  linarith only [(le_div_iff₀ hn).mp he]

open Filter

lemma logStar_grows (t : ℝ) : ∀ᶠ n : ℕ in atTop, t < (logStar n:ℝ) := by
  refine eventually_atTop.mpr ⟨tower ⌈t⌉₊ 1 + 1, fun n hn => ?_⟩
  have he : ⌈t⌉₊ < logStar n := by
    rw [← not_le, logStar_le]
    omega
  exact lt_of_le_of_lt (Nat.le_ceil _) (by exact_mod_cast he)

/-- A fixed excess above one quarter forces at least (ε/84)n log* n colours. -/
theorem many_colors {ε : ℝ} (he : 0 < ε) :
    ∀ᶠ n : ℕ in atTop, ∀ (m : ℕ) (H : SimpleGraph (Fin n)) (f : Fin n → Fin n → Fin m),
      RainbowC4 H f → (1/4 + ε)*(n:ℝ)^2 ≤ H.edgeSet.ncard →
      ε/84*n*logStar n ≤ (m:ℝ) := by
  filter_upwards [eventually_ge_atTop (2:ℕ), logStar_grows (84/ε)] with n hn hl
  intro m H f hf hd
  have hn' : 0 < (n:ℝ) := by positivity
  have hl' : 0 < (logStar n : ℝ) := by exact_mod_cast logStar_pos hn
  have hs : 84 < ε * logStar n := by rw [mul_comm]; exact (div_lt_iff₀ he).mp hl
  have hp := (div_le_iff₀ hn').mp (le_max_right (1:ℝ) ((m:ℝ)/n))
  refine palette_algebra hn' hl' hs hd ?_
  simpa only [Fintype.card_fin] using
    (graph_log_bound H hf (le_max_left 1 ((m:ℝ)/n))
      (by simpa only [Fintype.card_fin]) (by simpa only [Fintype.card_fin])).2

/-- Upper bound on the density parameter in the quantifier pattern of Erdős 810. -/
theorem erdos810_density {ε : ℝ}
    (hex : ∀ᶠ n : ℕ in atTop, ∃ G : SimpleGraph (Fin n), ∃ f : Fin n → Fin n → Fin n,
      ε * (n:ℝ)^2 ≤ G.edgeSet.ncard ∧ RainbowC4 G f) :
    ε ≤ 1/4 := by
  by_contra! he
  let δ := ε - 1/4
  have hd : 0 < δ := by dsimp [δ]; linarith
  obtain ⟨n, ⟨H, f, hn, hf⟩, hmany, hg, hp⟩ :=
    (hex.and ((many_colors hd).and ((logStar_grows (84/δ)).and
      (eventually_ge_atTop (1:ℕ))))).exists
  have hi := hmany n H f hf (by convert hn using 2; unfold δ; ring)
  have hpos : 0 < (n:ℝ) := by positivity
  have hl := (div_lt_iff₀ hd).mp hg
  linarith only [hi, mul_lt_mul_of_pos_right hl hpos]

end
end Rainbow

end
