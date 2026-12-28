module

public import Rainbow.ColorDrift

@[expose] public section
namespace Rainbow
open Finset
open scoped Classical
noncomputable section

/-! One round with the additional potential, and its reciprocal cost. -/

variable {X Z : Type} [Fintype X] [Fintype Z] [Nonempty X]

lemma gap_mono (A : Mat X X) {P Q : Rows X} (g : P.Finer Q) :
    energyGap A P ≤ energyGap A Q := by
  apply sub_nonneg.mp
  apply nonneg_of_mul_nonneg_left _ (by positivity : 0 < (Fintype.card X:ℝ)^2)
  rw [gap_sub A g]
  exact sq_nonneg _

namespace Table
variable (T : Table X Z) (P : Rows X) {C K : ℕ}

private lemma color_splits (hC : 1 ≤ C) (hK : 1 ≤ K)
    (pal : Fintype.card Z ≤ C * Fintype.card X)
    (big : 16*C*P.k*K^2 ≤ Fintype.card X) (hh : 1/(K:ℝ) ≤ energyGap T.A P)
    (t : ℕ) :
    ∃ Q : Rows X, P.Finer Q ∧ Q.k ≤ P.k * 2^t ∧
      (energyGap T.A P ^ 2 / 1024 ≤ (energyGap T.A Q-energyGap T.A P) *
        (T.colorPotential P K C-T.colorPotential Q K C) ∨
       t * energyGap T.A P ^ 2 ≤ 64*(C:ℝ)^2*P.k*K * (energyGap T.A Q - energyGap T.A P)) := by
  induction t with
  | zero => exact ⟨P, P.finer_refl, by simp, Or.inr (by simp)⟩
  | succ t ih =>
    obtain ⟨Q, g, hk, hq⟩ := ih
    rw [pow_succ, ← mul_assoc]
    by_cases h : energyGap T.A P ^ 2 / 1024 ≤ (energyGap T.A Q-energyGap T.A P) *
        (T.colorPotential P K C-T.colorPotential Q K C)
    · exact ⟨Q,g,by omega,Or.inl h⟩
    have hd := T.color_drift P K hC hK pal hh g (lt_of_not_ge h)
    obtain ⟨S, gf, he, hs⟩ := T.split_of_drift P hC hK pal big hh g hd
    refine ⟨S, Rows.finer_trans g gf, by omega, Or.inr ?_⟩
    rw [Nat.cast_succ]
    linarith only [hs,hq.resolve_left h]

theorem color_increment (hC : 1 ≤ C) (hK : 1 ≤ K)
    (pal : Fintype.card Z ≤ C * Fintype.card X)
    (big : 16*C*P.k*K^2 ≤ Fintype.card X) (hh : 1/(K:ℝ) ≤ energyGap T.A P) :
    ∃ Q : Rows X, P.Finer Q ∧ Q.k ≤ P.k * 2^(128*C^2*P.k*K^3) ∧
      energyGap T.A P ^ 2 / 1024 ≤ (energyGap T.A Q-energyGap T.A P) *
        (T.colorPotential P K C-T.colorPotential Q K C) := by
  obtain ⟨Q,g,hk,hq⟩ := T.color_splits P hC hK pal big hh (128*C^2*P.k*K^3)
  refine ⟨Q,g,hk, ?_⟩
  rcases hq with h | h
  · exact h
  push_cast at h
  have hpk := P.k_pos
  have ha := pow_le_pow_left₀ (by positivity) hh 2
  have hb : (128:ℝ)*C^2*P.k*K^3*(1/(K:ℝ))^2 = 128*C^2*P.k*K := by field_simp
  have hc := (mul_le_mul_of_nonneg_left ha (by positivity :
    (0:ℝ) ≤ 128*C^2*P.k*K^3)).trans h
  rw [hb] at hc
  have hd : energyGap T.A Q-energyGap T.A P ≤ 1 :=
    (sub_le_self _ (le_trans (by positivity) hh)).trans (T.gap_le_one _)
  have he := mul_le_mul_of_nonneg_left hd (by positivity :
    (0:ℝ) ≤ 64*C^2*P.k*K)
  linarith only [hc,he,show (0:ℝ) < C^2*P.k*K by positivity]

end Table

private lemma round_charge {h u v : ℝ} (hh : 0 < h) (hu : h ≤ u) (hv : 0 ≤ v)
    (hcost : h^2/1024 ≤ (u-h)*v) : 1/2048 ≤ (1/h-1/u)*(u-h+v) := by
  have hp := hh.trans_le hu
  rw [show (1/h-1/u)*(u-h+v) = ((u-h)*(u-h+v))/(h*u) by field_simp]
  apply (le_div_iff₀ (by positivity)).mpr
  rcases le_total u (2*h) with he|he
  · nlinarith only [hcost, mul_le_mul_of_nonneg_left he hh.le, _root_.sq_nonneg (u-h)]
  · have hm := mul_le_mul_of_nonneg_left hv (sub_nonneg.mpr hu)
    have h1 := mul_le_mul_of_nonneg_left he hh.le
    have h2 := mul_le_mul_of_nonneg_left he hp.le
    nlinarith only [hm,h1,h2, _root_.sq_nonneg h]

lemma pay_round {h u v : ℝ} (hh : 0 < h) (hu : h ≤ u) (hv : 0 ≤ v)
    (hcost : h^2/1024 ≤ (u-h)*v) (J K : ℕ) :
    2*(J:ℝ)*K ≤ (J:ℝ)^2*(1/h-1/u)+2048*K^2*(u-h+v) := by
  have hc := round_charge hh hu hv hcost
  let a := (J:ℝ)^2*(1/h-1/u)
  let b := 2048*(K:ℝ)^2*(u-h+v)
  have ha : 0 ≤ a := mul_nonneg (_root_.sq_nonneg _) (sub_nonneg.mpr
    (one_div_le_one_div_of_le hh hu))
  have hb : 0 ≤ b := mul_nonneg (by positivity) (add_nonneg (sub_nonneg.mpr hu) hv)
  have he : (2*(J:ℝ)*K)^2 ≤ (a+b)^2 := by
    have hd := mul_le_mul_of_nonneg_left hc (by positivity : (0:ℝ) ≤ 8192*J^2*K^2)
    have hn := _root_.sq_nonneg (a-b)
    unfold a b at hn ⊢
    linarith only [hd,hn]
  exact le_of_sq_le_sq he (add_nonneg ha hb)

end
end Rainbow

end
