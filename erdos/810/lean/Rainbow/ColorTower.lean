module

public import Rainbow.ColorRounds
public import Rainbow.Graph

@[expose] public section
namespace Rainbow
open Finset
open scoped Classical
noncomputable section

/-! The improved tower threshold from the two potentials. -/

def colorThreshold (C K J : ℕ) : ℕ := tower J (512*C^2*K^3)

def roundLimit (C K : ℕ) : ℝ := 2048*C*K*(2+Real.log (1+8*(K:ℝ)))

lemma colorThreshold_pos {C K J : ℕ} (hC : 1 ≤ C) (hK : 1 ≤ K) :
    0 < colorThreshold C K J :=
  lt_of_lt_of_le (by simpa using (by positivity : 0 < 512*C^2*K^3))
    (tower_mono (512*C^2*K^3) (Nat.zero_le J))

private lemma new_size {C k K k' : ℕ} (hk : k' ≤ k*2^(128*C^2*k*K^3)) :
    256*C^2*k'*K^3 ≤ 2^(256*C^2*k*K^3) := by
  let r := 128*C^2*k*K^3
  calc
    _ ≤ 256*C^2*(k*2^(128*C^2*k*K^3))*K^3 := by gcongr
    _ = 2*r*2^r := by unfold r; ring
    _ ≤ 2^r*2^r := Nat.mul_le_mul_right _ (twice_le_pow r)
    _ = _ := by rw [← pow_add]; congr 1; unfold r; ring

variable {X Z : Type} [Fintype X] [Fintype Z] {C K J : ℕ}

namespace Table
variable (T : Table X Z) [Nonempty X]

private def balance (P : Rows X) (C K J : ℕ) : ℝ :=
  (J:ℝ)^2*(1/energyGap T.A P) +
    2048*K^2*(1-energyGap T.A P+T.colorPotential P K C)

private lemma color_stages (hC : 1 ≤ C) (hK : 1 ≤ K)
    (pal : Fintype.card Z ≤ C * Fintype.card X)
    (large : colorThreshold C K J ≤ Fintype.card X)
    (P : Rows X) (hk : P.k ≤ 2) (hh : 1/(K:ℝ) ≤ energyGap T.A P)
    (j : ℕ) (hj : j ≤ J) :
    ∃ Q : Rows X, 256*C^2*Q.k*K^3 ≤ tower j (512*C^2*K^3) ∧
        1/(K:ℝ) ≤ energyGap T.A Q ∧
        T.balance Q C K J + 2*j*(J:ℝ)*K ≤ J^2*(K:ℝ) + roundLimit C K * K := by
  induction j with
  | zero =>
    refine ⟨P, ?_, hh, ?_⟩
    · calc
        _ ≤ 256*C^2*2*K^3 := by gcongr
        _ = _ := by rw [tower_zero]; ring
    have hu := (T.potential_bounds P K hC hK pal).2
    have hp : 0 ≤ energyGap T.A P := (by positivity : (0:ℝ) ≤ 1/K).trans hh
    have hc : (1:ℝ) ≤ C := by exact_mod_cast hC
    have ht : 1-energyGap T.A P+T.colorPotential P K C ≤ C*(2+Real.log (1+8*K)) := by
      linarith only [hu,hp,hc]
    have hr : 1/energyGap T.A P ≤ K := by
      simpa using (one_div_le_one_div_of_le (by positivity) hh)
    unfold balance roundLimit
    rw [Nat.cast_zero]
    linarith only [mul_le_mul_of_nonneg_left hr (by positivity : 0 ≤ (J:ℝ)^2),
      mul_le_mul_of_nonneg_left ht (by positivity : 0 ≤ (K:ℝ)^2)]
  | succ j ih =>
    obtain ⟨Q,hq,hl,hr⟩ := ih (by omega)
    have h0 : 16*C*Q.k*K^2 ≤ 256*C^2*Q.k*K^3 := by
      calc
        _ ≤ 16*C*Q.k*K^2 * (16*C*K) := Nat.le_mul_of_pos_right _ (by positivity)
        _ = _ := by ring
    have big := h0.trans (hq.trans ((tower_mono (512*C^2*K^3) (by omega : j ≤ J)).trans large))
    obtain ⟨S, g, hs, hi⟩ := T.color_increment Q hC hK pal big hl
    have hp : 0 < energyGap T.A Q := lt_of_lt_of_le (by positivity) hl
    have ge := gap_mono T.A g
    have hb := pay_round hp ge (sub_nonneg.mpr (T.potential_mono Q K hC hK g)) hi J K
    refine ⟨S, (new_size hs).trans (Nat.pow_le_pow_right (by decide) hq),hl.trans ge,?_⟩
    unfold balance at hr ⊢
    rw [Nat.cast_succ]
    linarith only [hr,hb]

theorem color_gap_bound (hC : 1 ≤ C) (hK : 1 ≤ K)
    (pal : Fintype.card Z ≤ C * Fintype.card X)
    (steps : roundLimit C K < (J:ℝ)^2)
    (large : colorThreshold C K J ≤ Fintype.card X)
    (P : Rows X) (hk : P.k ≤ 2) : energyGap T.A P < 1/(K:ℝ) := by
  by_contra! hh
  obtain ⟨Q,-,hl,hr⟩ := T.color_stages hC hK pal large P hk hh J le_rfl
  have hp : 0 < energyGap T.A Q := lt_of_lt_of_le (by positivity) hl
  have ht := add_nonneg (sub_nonneg.mpr (T.gap_le_one Q))
    (T.potential_bounds Q K hC hK pal).1
  have hv : 0 ≤ T.balance Q C K J :=
    add_nonneg (by positivity) (mul_nonneg (by positivity) ht)
  linarith only [hv,hr,mul_lt_mul_of_pos_right steps (by positivity : (0:ℝ) < K)]

end Table

/-- The two-potential bound on an arbitrary subrectangle of a square array. -/
theorem Table.local_color_bound (T : Table X Z) (S U : Finset X)
    (hC : 1 ≤ C) (hK : 1 ≤ K) (pal : Fintype.card Z ≤ C * Fintype.card X)
    (steps : roundLimit C K < (J:ℝ)^2) (large : colorThreshold C K J ≤ Fintype.card X) :
    (count T.has S U : ℝ) < S.card * (U.card : ℝ) / 2 + 2 * (Fintype.card X : ℝ)^2/K := by
  let _ : Nonempty X := Fintype.card_pos_iff.mp ((colorThreshold_pos hC hK).trans_le large)
  exact T.local_of_gap S U ((T.restrict S U).color_gap_bound hC hK pal steps large)

/-- The improved threshold applies to graphs, allowing repeated colours at a vertex. -/
theorem graph_color_bound (G : SimpleGraph X) {f : X → X → Z}
    (hC : 1 ≤ C) (hK : 1 ≤ K) (pal : Fintype.card Z ≤ C * Fintype.card X)
    (steps : roundLimit C K < (J:ℝ)^2)
    (large : colorThreshold C K J ≤ Fintype.card X) (h : RainbowC4 G f) :
    (∀ S U : Finset X, (count G.Adj S U : ℝ) <
        S.card * (U.card : ℝ) / 2 + 2 * (Fintype.card X : ℝ)^2/K) ∧
    (G.edgeSet.ncard : ℝ) < (1/4 + 1/(K:ℝ)) * (Fintype.card X : ℝ)^2 := by
  have hc := fun S U => (adjacency G h).local_color_bound S U hC hK pal steps large
  refine ⟨hc, ?_⟩
  have hn := hc univ univ
  simp only [adjacency, all_pairs, card_univ, Nat.cast_mul, Nat.cast_ofNat,
    div_eq_mul_inv] at hn
  simp only [div_eq_mul_inv]
  linarith only [hn]

theorem erdos810_color_upper {n : ℕ} (hK : 1 ≤ K) (steps : roundLimit 1 K < (J:ℝ)^2)
    (hn : colorThreshold 1 K J ≤ n)
    (H : SimpleGraph (Fin n)) (col : Fin n → Fin n → Fin n) (h : RainbowC4 H col) :
    (H.edgeSet.ncard : ℝ) < (1/4 + 1/(K:ℝ)) * (n:ℝ)^2 := by
  simpa only [Fintype.card_fin] using
    (graph_color_bound H (C := 1) le_rfl hK (by simp) steps (by simpa) h).2

end
end Rainbow

end
