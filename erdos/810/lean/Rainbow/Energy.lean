module

public import Rainbow.Weights

/-! Binary refinements, with the old weights held fixed throughout one round. -/
@[expose] public section
namespace Rainbow
open Finset
open scoped Classical
noncomputable section

variable {X Z : Type} [Fintype X] [Fintype Z] [Nonempty X]

omit [Fintype X] in
lemma Rows.k_pos (P : Rows X) : 0 < P.k :=
  Nat.zero_lt_of_lt (P.lab (Classical.arbitrary X)).isLt

namespace Table
variable (T : Table X Z) (P : Rows X) {C K : ℕ}

private lemma small_drift (hC : 1 ≤ C) (K : ℕ) (pal : Fintype.card Z ≤ C * Fintype.card X)
    (hp : 0 < energyGap T.A P) {Q : Rows X} (g : P.Finer Q)
    (small : energyGap T.A Q - energyGap T.A P < energyGap T.A P ^ 2 / (16*C)) :
    -(energyGap T.A P * (Fintype.card X : ℝ)^2 / 4) ≤
      dot (Q.avg T.A - P.avg T.A) (bundle (T.W P K)) := by
  let W := bundle (T.W P K)
  let n : ℝ := Fintype.card X
  let h := energyGap T.A P
  have hc : (0:ℝ) < C := by positivity
  have hn : 0 < n := by unfold n; positivity
  have hw : sq W ≤ C*n^2 := by
    have hm : (Fintype.card Z : ℝ) ≤ C*n := by unfold n; exact_mod_cast pal
    exact (T.bundle_norm P K).trans ((mul_le_mul_of_nonneg_left hm hn.le).trans_eq
      (by ring))
  have hs : dot (Q.avg T.A - P.avg T.A) W ^ 2 ≤ (h*n^2/4)^2 := by
    calc
      _ ≤ sq (Q.avg T.A - P.avg T.A) * (C*n^2) :=
        (dot_sq_le _ _).trans (mul_le_mul_of_nonneg_left hw (sq_nonneg _))
      _ = (energyGap T.A Q - h) * n^2 * (C*n^2) := by rw [← gap_sub T.A g]
      _ ≤ (h^2 / (16*C)) * n^2 * (C*n^2) := by gcongr
      _ = _ := by field_simp; ring
  change -(h*n^2/4) ≤ dot (Q.avg T.A - P.avg T.A) W
  have ha : 0 ≤ h*n^2/4 := div_nonneg (mul_nonneg hp.le (_root_.sq_nonneg n)) (by norm_num)
  exact (abs_le.mp (le_of_sq_le_sq (by rw [sq_abs]; exact hs) ha)).1

private lemma some_color (hC : 1 ≤ C) (hK : 1 ≤ K)
    (pal : Fintype.card Z ≤ C * Fintype.card X)
    (big : 16*C*P.k*K^2 ≤ Fintype.card X) (hh : 1/(K:ℝ) ≤ energyGap T.A P)
    {Q : Rows X}
    (hd : -(energyGap T.A P * (Fintype.card X : ℝ)^2 / 4) ≤
      dot (Q.avg T.A - P.avg T.A) (bundle (T.W P K))) :
    ∃ z, energyGap T.A P * (Fintype.card X : ℝ) ≤
      (4*C : ℝ) * dot (Q.avg T.A - T.A) (T.W P K z) := by
  let n : ℝ := Fintype.card X
  let h := energyGap T.A P
  have hp : 0 < h := lt_of_lt_of_le (by positivity) hh
  have hl := T.correlation P hC hK pal big hh
  have hb : h*n^2 / 4 ≤ dot (Q.avg T.A - T.A) (bundle (T.W P K)) := by
    rw [dot_sub] at hl hd ⊢
    unfold h n
    linarith only [hl, hd]
  rw [dot_bundle] at hb
  by_contra! hbad
  let _ : Nonempty Z := ⟨T.color (Classical.arbitrary X) (Classical.arbitrary X)⟩
  have hsum := sum_lt_sum_of_nonempty (univ_nonempty (α := Z)) (fun z _ => hbad z)
  rw [← mul_sum, sum_const, card_univ, nsmul_eq_mul] at hsum
  have hn : 0 < n := by unfold n; positivity
  have hm : (Fintype.card Z : ℝ) ≤ C*n := by unfold n; exact_mod_cast pal
  have htop := mul_le_mul_of_nonneg_right hm (mul_pos hp hn).le
  have hlow := mul_le_mul_of_nonneg_left hb (by positivity : (0:ℝ) ≤ 4*C)
  change 4*(C:ℝ) * _ < _ * (h*n) at hsum
  linarith only [hsum, htop, hlow]


lemma split_of_drift (hC : 1 ≤ C) (hK : 1 ≤ K)
    (pal : Fintype.card Z ≤ C * Fintype.card X)
    (big : 16*C*P.k*K^2 ≤ Fintype.card X) (hh : 1/(K:ℝ) ≤ energyGap T.A P)
    {Q : Rows X} (g : P.Finer Q)
    (hd : -(energyGap T.A P * (Fintype.card X : ℝ)^2 / 4) ≤
      dot (Q.avg T.A - P.avg T.A) (bundle (T.W P K))) :
    ∃ S : Rows X, Q.Finer S ∧ S.k = Q.k * 2 ∧
      energyGap T.A P ^ 2 ≤ 64*(C:ℝ)^2*P.k*K * (energyGap T.A S - energyGap T.A Q) := by
  obtain ⟨z, hz⟩ := T.some_color P hC hK pal big hh hd
  let S := Q.split (T.test P K z)
  let W := T.W P K z
  have gf : Q.Finer S := Q.finer_split _
  refine ⟨S, gf, rfl, ?_⟩
  have hf : S.Flat W := T.W_flat P K z g
  have hm : dot (Q.avg T.A - T.A) W = -dot (S.avg T.A - Q.avg T.A) W := by
    rw [dot_sub, dot_sub, Rows.dot_avg T.A hf]
    ring
  rw [hm] at hz
  have hn : 0 < (Fintype.card X : ℝ)^2 := by positivity
  have hp : 0 < energyGap T.A P := lt_of_lt_of_le (by positivity) hh
  apply le_of_mul_le_mul_right _ hn
  calc
    _ = (energyGap T.A P * (Fintype.card X : ℝ)) ^ 2 := by ring
    _ ≤ (4*(C:ℝ) * -dot (S.avg T.A - Q.avg T.A) W) ^ 2 :=
      pow_le_pow_left₀ (by positivity) hz 2
    _ = (4*(C:ℝ))^2 * dot (S.avg T.A - Q.avg T.A) W ^ 2 := by ring
    _ ≤ (4*(C:ℝ))^2 * (sq (S.avg T.A - Q.avg T.A) * (P.k * (4*(K:ℝ)))) := by
      exact mul_le_mul_of_nonneg_left ((dot_sq_le _ W).trans
        (mul_le_mul_of_nonneg_left (T.W_norm P K z) (sq_nonneg _))) (by positivity)
    _ = _ := by rw [← gap_sub T.A gf]; ring

private lemma many_splits (hC : 1 ≤ C) (hK : 1 ≤ K)
    (pal : Fintype.card Z ≤ C * Fintype.card X)
    (big : 16*C*P.k*K^2 ≤ Fintype.card X) (hh : 1/(K:ℝ) ≤ energyGap T.A P)
    (t : ℕ) :
    ∃ Q : Rows X, P.Finer Q ∧ Q.k ≤ P.k * 2^t ∧
      (energyGap T.A P ^ 2 / (16*C) ≤ energyGap T.A Q - energyGap T.A P ∨
       t * energyGap T.A P ^ 2 ≤ 64*(C:ℝ)^2*P.k*K * (energyGap T.A Q - energyGap T.A P)) := by
  induction t with
  | zero => exact ⟨P, P.finer_refl, by simp, Or.inr (by simp)⟩
  | succ t ih =>
    obtain ⟨Q, g, hk, hq⟩ := ih
    rw [pow_succ, ← mul_assoc]
    by_cases h : energyGap T.A P ^ 2 / (16*C) ≤ energyGap T.A Q - energyGap T.A P
    · exact ⟨Q, g, by omega, Or.inl h⟩
    have hp : 0 < energyGap T.A P := lt_of_lt_of_le (by positivity) hh
    have hd := T.small_drift P hC K pal hp g (lt_of_not_ge h)
    obtain ⟨S, gf, he, hs⟩ := T.split_of_drift P hC hK pal big hh g hd
    refine ⟨S, Rows.finer_trans g gf, by omega, Or.inr ?_⟩
    rw [Nat.cast_succ]
    linarith only [hs,hq.resolve_left h]

theorem increment (hC : 1 ≤ C) (hK : 1 ≤ K)
    (pal : Fintype.card Z ≤ C * Fintype.card X)
    (big : 16*C*P.k*K^2 ≤ Fintype.card X) (hh : 1/(K:ℝ) ≤ energyGap T.A P) :
    ∃ Q : Rows X, P.Finer Q ∧ Q.k ≤ P.k * 2^(4*C*P.k*K) ∧
      energyGap T.A P + energyGap T.A P ^ 2 / (16*C) ≤ energyGap T.A Q := by
  obtain ⟨Q,g,hk,hq⟩ := T.many_splits P hC hK pal big hh (4*C*P.k*K)
  refine ⟨Q,g,hk, ?_⟩
  rw [add_comm, ← le_sub_iff_add_le]
  rcases hq with h | h
  · exact h
  push_cast at h
  have hpk := P.k_pos
  apply (div_le_iff₀ (by positivity : 0 < (16:ℝ)*C)).mpr
  apply le_of_mul_le_mul_left _ (by positivity : 0 < (4:ℝ)*C*P.k*K)
  linarith only [h]

end Table
end
end Rainbow

end
