module

public import Rainbow.ColorTower
public import Rainbow.LogStar

@[expose] public section
namespace Rainbow
open Finset
open scoped Classical
noncomputable section

/-! Explicit bounds in terms of the base-two iterated logarithm. -/
variable {C K J n : ℕ}

private lemma seed_linear (j : ℕ) : 6*j+15 ≤ tower (j+4) 1 := by
  induction j with
  | zero => norm_num [tower]
  | succ j ih =>
    rw [show j+1+4=j+4+1 by omega, tower_step]
    have h := twice_le_pow (tower (j+4) 1)
    omega

private lemma color_height (hC : 1 ≤ C) (hK : 1 ≤ K) (steps : roundLimit C K < (J:ℝ)^2) :
    logStar (colorThreshold C K J) ≤ 2*J+4 := by
  have ht := Real.log_nonneg (by simp : (1:ℝ) ≤ 1+8*(K:ℝ))
  have hl : (C:ℝ)*K < (J:ℝ)^2 := by
    refine lt_of_le_of_lt ?_ steps
    unfold roundLimit
    linarith only [mul_nonneg (by positivity : 0 ≤ (C:ℝ)*K) ht,
      show 0 ≤ (C:ℝ)*K by positivity]
  have hc : C*K < J^2 := by exact_mod_cast hl
  have hj : 0 < J := by
    by_contra! h
    have : J = 0 := by omega
    simp [this] at hc
  have hh : 6*J+9 ≤ tower (J+3) 1 := by
    obtain ⟨j,rfl⟩ := Nat.exists_eq_succ_of_ne_zero hj.ne'
    rw [show j.succ+3=j+4 by omega, show 6*j.succ+9=6*j+15 by omega]
    exact seed_linear j
  have hu : 512*C^2*K^3 ≤ tower (J+4) 1 := by
    calc
      _ ≤ 512*C^2*K^3*C := Nat.le_mul_of_pos_right _ hC
      _ = 512*(C*K)^3 := by ring
      _ ≤ 512*((2^J)^2)^3 := by
        have h1 := hc.le.trans (Nat.pow_le_pow_left (Nat.lt_two_pow_self (n := J)).le 2)
        gcongr
      _ = 2^(6*J+9) := by
        rw [show 6*J+9=9+J*2*3 by ring, pow_add, pow_mul, pow_mul]
        norm_num
      _ ≤ _ := Nat.pow_le_pow_right (by decide) hh
  apply logStar_le.mpr
  rw [show 2*J+4=J+4+J by omega]
  exact tower_shift hu J

lemma color_choice (hC : 1 ≤ C) (hK : 1 ≤ K)
    (bound : 25 * roundLimit C K < (logStar n:ℝ)^2) :
    ∃ J : ℕ, roundLimit C K < (J:ℝ)^2 ∧ colorThreshold C K J ≤ n := by
  let L := logStar n
  let J := L/4
  have h0 : (1:ℝ) ≤ (C:ℝ)*K := by exact_mod_cast (show 1 ≤ C*K from Nat.mul_pos hC hK)
  have ht := Real.log_nonneg (by simp : (1:ℝ) ≤ 1+8*(K:ℝ))
  have h1 : (400:ℝ) < (L:ℝ)^2 := by
    refine lt_trans ?_ bound
    unfold roundLimit
    linarith only [h0,mul_nonneg (by positivity : 0 ≤ (C:ℝ)*K) ht]
  have h2 : (20:ℝ) < L := by
    by_contra! h
    linarith only [h1,pow_le_pow_left₀ (by positivity : (0:ℝ) ≤ L) h 2]
  have hl : 20 < L := by exact_mod_cast h2
  have hs : roundLimit C K < (J:ℝ)^2 := by
    have hh : (L:ℝ) ≤ 5*J := by exact_mod_cast (by unfold J; omega : L ≤ 5*J)
    change 25*roundLimit C K < (L:ℝ)^2 at bound
    linarith only [bound,pow_le_pow_left₀ (by positivity) hh 2]
  refine ⟨J,hs,?_⟩
  have ha : logStar (colorThreshold C K J) < L :=
    (color_height hC hK hs).trans_lt (by unfold J; omega)
  by_contra! he
  exact ha.not_ge (logStar_le.mpr (he.le.trans (logStar_le.mp le_rfl)))

/-- The factor beside the inverse square of log-star. -/
def logLoss (L : ℕ) : ℝ := 2+Real.log (1+8*(L:ℝ)^2)

lemma logLoss_ge (L : ℕ) : 2 ≤ logLoss L :=
  le_add_of_nonneg_right (Real.log_nonneg (le_add_of_nonneg_right (by positivity)))

lemma color_log_choice (hC : 1 ≤ C)
    (bound : 65536*C*logLoss (logStar n) ≤ (logStar n:ℝ)^2) :
    ∃ K J : ℕ, 1 ≤ K ∧ roundLimit C K < (J:ℝ)^2 ∧ colorThreshold C K J ≤ n ∧
      (logStar n:ℝ)^2 ≤ 131072*C*logLoss (logStar n)*K := by
  let L := logStar n
  let b := 65536*(C:ℝ)*logLoss L
  let K := ⌊(L:ℝ)^2/b⌋₊
  have hc : (1:ℝ) ≤ C := by exact_mod_cast hC
  have hl := logLoss_ge L
  have hp : (1:ℝ) ≤ b := by
    unfold b
    linarith only [mul_le_mul hc hl (by norm_num) (by positivity)]
  have hb : (0:ℝ) < b := by linarith
  have hr : 1 ≤ (L:ℝ)^2/b := (le_div_iff₀ hb).mpr (by rw [one_mul]; exact bound)
  have hk : 1 ≤ K := Nat.le_floor (by simpa using hr)
  have hf : (K:ℝ)*b ≤ (L:ℝ)^2 :=
    (le_div_iff₀ hb).mp (Nat.floor_le (by positivity))
  have hk' : (K:ℝ) ≤ (L:ℝ)^2 :=
    (le_mul_of_one_le_right (by positivity) hp).trans hf
  have hv : 2+Real.log (1+8*(K:ℝ)) ≤ logLoss L := by
    unfold logLoss
    exact add_le_add le_rfl (Real.log_le_log (by positivity) (by gcongr))
  have hs : 25*roundLimit C K < (logStar n:ℝ)^2 := by
    refine lt_of_lt_of_le ?_ hf
    unfold roundLimit b
    have hu := mul_le_mul_of_nonneg_left hv (by positivity : 0 ≤ (C:ℝ)*K)
    have ht := mul_pos (by positivity : (0:ℝ) < C*K)
      (show 0 < logLoss L by linarith)
    linarith only [hu,ht]
  obtain ⟨J,hj,hsize⟩ := color_choice hC hk hs
  refine ⟨K,J,hk,hj,hsize,?_⟩
  have hu : (L:ℝ)^2 < ((K:ℝ)+1)*b := (div_lt_iff₀ hb).mp (Nat.lt_floor_add_one _)
  have ha : (1:ℝ) ≤ K := by exact_mod_cast hk
  change (L:ℝ)^2 ≤ 131072*C*logLoss L*K
  convert hu.le.trans (mul_le_mul_of_nonneg_right (by linarith : (K:ℝ)+1 ≤ 2*K) hb.le) using 1
  unfold b
  ring

variable {X Z : Type} [Fintype X] [Fintype Z]

theorem Table.scaled_color_bound (T : Table X Z) (S U : Finset X) (hC : 1 ≤ C)
    (hn : 2 ≤ Fintype.card X) (pal : Fintype.card Z ≤ C * Fintype.card X) :
    (count T.has S U : ℝ) ≤ S.card*(U.card:ℝ)/2 +
      262144*C*logLoss (logStar (Fintype.card X))*(Fintype.card X:ℝ)^2 /
      (logStar (Fintype.card X):ℝ)^2 := by
  let L := logStar (Fintype.card X)
  let N := (Fintype.card X : ℝ)
  have hl : 0 < (L:ℝ) := by exact_mod_cast logStar_pos hn
  have hp := logLoss_ge L
  by_cases hb : 65536*C*logLoss L ≤ (L:ℝ)^2
  · obtain ⟨K,J,hk,hs,hsize,hb'⟩ := color_log_choice (n := Fintype.card X) hC hb
    apply (T.local_color_bound S U hC hk pal hs hsize).le.trans
    apply add_le_add le_rfl
    apply (div_le_div_iff₀ (by positivity) (by positivity)).mpr
    linarith only [mul_le_mul_of_nonneg_right hb' (_root_.sq_nonneg (Fintype.card X:ℝ))]
  have he : (count T.has S U : ℝ) ≤ N^2 := by unfold N; exact_mod_cast count_le T.has S U
  refine he.trans (le_add_of_nonneg_of_le (by positivity) ?_)
  apply (le_div_iff₀ (by positivity)).mpr
  change N^2*(L:ℝ)^2 ≤ 262144*C*logLoss L*N^2
  have hu : (L:ℝ)^2 ≤ 262144*C*logLoss L := by
    linarith only [lt_of_not_ge hb, _root_.sq_nonneg (L:ℝ)]
  linarith only [mul_le_mul_of_nonneg_right hu (_root_.sq_nonneg N)]

theorem Table.color_log_bound (T : Table X Z) (S U : Finset X) {c : ℝ} (hc : 1 ≤ c)
    (hn : 2 ≤ Fintype.card X) (pal : (Fintype.card Z:ℝ) ≤ c * Fintype.card X) :
    (count T.has S U : ℝ) ≤ S.card*(U.card:ℝ)/2 +
      524288*c*logLoss (logStar (Fintype.card X))*(Fintype.card X:ℝ)^2 /
      (logStar (Fintype.card X):ℝ)^2 := by
  have hm := Nat.le_ceil c
  have hi : 1 ≤ ⌈c⌉₊ := by exact_mod_cast hc.trans hm
  have hu : (⌈c⌉₊:ℝ) ≤ 2*c := by linarith [Nat.ceil_lt_add_one (by linarith : 0 ≤ c)]
  have hp := pal.trans (mul_le_mul_of_nonneg_right hm (by positivity))
  apply (T.scaled_color_bound S U hi hn (by exact_mod_cast hp)).trans
  have hh : 262144*(⌈c⌉₊:ℝ) ≤ 524288*c := by linarith
  have hl : 0 ≤ logLoss (logStar (Fintype.card X)) := le_trans (by norm_num) (logLoss_ge _)
  gcongr

theorem graph_color_log_bound (G : SimpleGraph X) {f : X → X → Z} (h : RainbowC4 G f)
    {c : ℝ} (hc : 1 ≤ c) (hn : 2 ≤ Fintype.card X)
    (pal : (Fintype.card Z:ℝ) ≤ c * Fintype.card X) :
    (∀ S U : Finset X, (count G.Adj S U : ℝ) ≤ S.card*(U.card:ℝ)/2 +
      524288*c*logLoss (logStar (Fintype.card X))*(Fintype.card X:ℝ)^2 /
      (logStar (Fintype.card X):ℝ)^2) ∧
    (G.edgeSet.ncard : ℝ) ≤ (1/4 + 262144*c*logLoss (logStar (Fintype.card X)) /
      (logStar (Fintype.card X):ℝ)^2)*(Fintype.card X:ℝ)^2 := by
  have hr := fun S U => (adjacency G h).color_log_bound S U hc hn pal
  refine ⟨hr, ?_⟩
  have ht := hr univ univ
  simp only [adjacency, all_pairs, card_univ, Nat.cast_mul, Nat.cast_ofNat,
    div_eq_mul_inv] at ht
  simp only [div_eq_mul_inv]
  linarith only [ht]

/-- The palette bound keeps the loss independent of the order for fixed excess. -/
def paletteLoss (K : ℕ) : ℝ := 25 * roundLimit 1 K

lemma paletteLoss_pos (hk : 1 ≤ K) : 0 < paletteLoss K := by
  have ht := Real.log_nonneg (by simp : (1:ℝ) ≤ 1+8*(K:ℝ))
  unfold paletteLoss roundLimit
  positivity

theorem finite_palette {m : ℕ} (H : SimpleGraph (Fin n)) {f : Fin n → Fin n → Fin m}
    (h : RainbowC4 H f) (hn : 2 ≤ n) (hk : 1 ≤ K)
    (hd : (1/4 + 1/(K:ℝ))*(n:ℝ)^2 ≤ H.edgeSet.ncard) :
    (n:ℝ)*(logStar n:ℝ)^2 ≤ paletteLoss K * ((m:ℝ)+n) := by
  let c := m/n+1
  have hc : 1 ≤ c := Nat.succ_pos _
  have hn' : 0 < n := by omega
  have hm : m ≤ c*n :=
    ((Nat.div_lt_iff_lt_mul hn').mp (show m/n < c from Nat.lt_succ_self _)).le
  have hu : (logStar n:ℝ)^2 ≤ paletteLoss K * c := by
    by_contra! hbig
    rw [show paletteLoss K * c = 25 * roundLimit c K by
          unfold paletteLoss roundLimit
          push_cast
          ring] at hbig
    obtain ⟨J,hj,hsize⟩ := color_choice hc hk hbig
    have hh := (graph_color_bound H hc hk (by simpa only [Fintype.card_fin])
      hj (by simpa only [Fintype.card_fin]) h).2
    simp only [Fintype.card_fin] at hh
    exact hd.not_gt hh
  have hv : c*n ≤ m+n := by
    unfold c
    rw [add_mul,one_mul]
    exact Nat.add_le_add_right (Nat.div_mul_le_self m n) _
  apply (mul_le_mul_of_nonneg_left hu (Nat.cast_nonneg n)).trans
  rw [← mul_assoc,mul_comm (n:ℝ),mul_assoc,mul_comm (n:ℝ)]
  exact mul_le_mul_of_nonneg_left (by exact_mod_cast hv) (paletteLoss_pos hk).le

open Filter

/-- A fixed excess over one quarter requires Ω(n (log* n)^2) colours. -/
theorem many_colors_squared {ε : ℝ} (he : 0 < ε) :
    ∃ c : ℝ, 0 < c ∧
    ∀ᶠ n : ℕ in atTop, ∀ (m : ℕ) (H : SimpleGraph (Fin n)) (f : Fin n → Fin n → Fin m),
      RainbowC4 H f → (1/4 + ε)*(n:ℝ)^2 ≤ H.edgeSet.ncard →
      c*n*(logStar n:ℝ)^2 ≤ (m:ℝ) := by
  let k := ⌈1/ε⌉₊ + 1
  have hk : 1 ≤ k := Nat.succ_pos _
  have hk' : 1/ε ≤ (k:ℝ) := (Nat.le_ceil _).trans (by unfold k; push_cast; linarith)
  have he' : 1/(k:ℝ) ≤ ε := by
    simpa using one_div_le_one_div_of_le (by positivity) hk'
  have hb := paletteLoss_pos hk
  refine ⟨1/(2*paletteLoss k),by positivity,?_⟩
  filter_upwards [eventually_ge_atTop (2:ℕ), logStar_grows (2*paletteLoss k+1)] with n hn hl
  intro m H f hf hd
  have hh := finite_palette H hf hn hk ((mul_le_mul_of_nonneg_right
    (add_le_add le_rfl he') (_root_.sq_nonneg _)).trans hd)
  have hl' : 2*paletteLoss k ≤ (logStar n:ℝ)^2 := by
    linarith only [hl,_root_.sq_nonneg ((logStar n:ℝ)-1/2)]
  have hu : (n:ℝ)*(logStar n:ℝ)^2 ≤ 2*paletteLoss k*m := by
    linarith only [hh,mul_le_mul_of_nonneg_left hl' (Nat.cast_nonneg n : (0:ℝ) ≤ n)]
  rw [mul_assoc,one_div, inv_mul_le_iff₀ (by positivity)]
  exact hu

end
end Rainbow

end
