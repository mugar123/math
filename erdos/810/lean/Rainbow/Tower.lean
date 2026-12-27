module

public import Rainbow.Energy

/-! An explicit bound on the number of refinement rounds. -/
@[expose] public section
namespace Rainbow
open scoped Classical
noncomputable section

def tower : ℕ → ℕ → ℕ
  | 0, t => t
  | j+1, t => 2^(tower j t)

@[simp] lemma tower_zero (t : ℕ) : tower 0 t = t := rfl
@[simp] lemma tower_step (j t : ℕ) : tower (j+1) t = 2^tower j t := rfl

def threshold (C K : ℕ) : ℕ := tower (17*C*K) (32*C*K^2)

lemma tower_mono (a : ℕ) : Monotone (fun j => tower j a) := by
  apply monotone_nat_of_le_succ
  intro j
  exact (Nat.lt_two_pow_self (n := tower j a)).le

lemma threshold_pos (C K : ℕ) (hC : 1 ≤ C) (hK : 1 ≤ K) : 0 < threshold C K :=
  lt_of_lt_of_le (by simpa using (by positivity : 0 < 32*C*K^2))
    (tower_mono (32*C*K^2) (Nat.zero_le (17*C*K)))

private lemma twice_le_pow (r : ℕ) : 2*r ≤ 2^r := by
  induction r with
  | zero => simp
  | succ r ih =>
    rw [pow_succ]
    cases r with
    | zero => norm_num
    | succ r => omega

private lemma next_size {C k K k' : ℕ} (hK : 1 ≤ K)
    (hk : k' ≤ k * 2^(4*C*k*K)) :
    16*C*k'*K^2 ≤ 2^(16*C*k*K^2) := by
  let r := 8*C*k*K^2
  have he : 16*C*k*K^2 = 2*r := by unfold r; ring
  have ht : 4*C*k*K ≤ r := by
    have := Nat.mul_le_mul_left (4*C*k*K) hK
    unfold r
    nlinarith only [this, Nat.zero_le (4*C*k*K*K)]
  calc
    _ ≤ 16*C*(k*2^(4*C*k*K))*K^2 := by gcongr
    _ = 2*r*2^(4*C*k*K) := by unfold r; ring
    _ ≤ 2^r*2^(4*C*k*K) := Nat.mul_le_mul_right _ (twice_le_pow r)
    _ = 2^(r+4*C*k*K) := (pow_add _ _ _).symm
    _ ≤ _ := Nat.pow_le_pow_right (by decide) (by omega)

private lemma reciprocal {h t c : ℝ} (hc : 1 ≤ c) (hp : 0 < h) (hu : h ≤ 1)
    (ht : h + h^2/(16*c) ≤ t) :
    17*c*(1/t) + 1 ≤ 17*c*(1/h) := by
  have hcp : 0 < c := by linarith
  have hm := one_div_le_one_div_of_le (by positivity) ht
  have hf : 1/h - 1/(h+h^2/(16*c)) = 1/(16*c+h) := by
    field_simp
    ring
  have hl := one_div_le_one_div_of_le (by positivity : 0 < 16*c+h)
    (by linarith : 16*c+h ≤ 17*c)
  have he : 1/(17*c) ≤ 1/h - 1/t := by linarith only [hm,hf,hl]
  rw [div_le_iff₀ (by positivity)] at he
  linarith only [he]


namespace Table
variable {X Z : Type} [Fintype X] [Fintype Z] [Nonempty X] (T : Table X Z)
    {C K : ℕ}

private lemma stages (hC : 1 ≤ C) (hK : 1 ≤ K)
    (pal : Fintype.card Z ≤ C * Fintype.card X)
    (large : threshold C K ≤ Fintype.card X)
    (P : Rows X) (hk : P.k ≤ 2) (hh : 1/(K:ℝ) ≤ energyGap T.A P)
    (j : ℕ) (hj : j ≤ 17*C*K) :
    ∃ Q : Rows X, 16*C*Q.k*K^2 ≤ tower j (32*C*K^2) ∧
        1/(K:ℝ) ≤ energyGap T.A Q ∧
        17*(C:ℝ)*(1/energyGap T.A Q) + j ≤ 17*(C:ℝ)*K := by
  induction j with
  | zero =>
    refine ⟨P, ?_, hh, ?_⟩
    · calc
        _ ≤ 16*C*2*K^2 := by gcongr
        _ = _ := by rw [tower_zero]; ring
    · rw [Nat.cast_zero, add_zero]
      apply mul_le_mul_of_nonneg_left _ (by positivity)
      have := one_div_le_one_div_of_le (by positivity) hh
      simpa using this
  | succ j ih =>
    obtain ⟨Q, hq, hl, hr⟩ := ih (by omega)
    have big := hq.trans ((tower_mono (32*C*K^2) (by omega : j ≤ 17*C*K)).trans large)
    obtain ⟨S, -, hs, hi⟩ := T.increment Q hC hK pal big hl
    have hp : 0 < energyGap T.A Q := lt_of_lt_of_le (by positivity) hl
    have hm := reciprocal (by exact_mod_cast hC) hp (T.gap_le_one Q) hi
    refine ⟨S, (next_size hK hs).trans (Nat.pow_le_pow_right (by decide) hq),
      hl.trans ((le_add_of_nonneg_right (by positivity)).trans hi), ?_⟩
    rw [Nat.cast_succ]
    linarith only [hm, hr]

theorem gap_bound (hC : 1 ≤ C) (hK : 1 ≤ K)
    (pal : Fintype.card Z ≤ C * Fintype.card X)
    (large : threshold C K ≤ Fintype.card X)
    (P : Rows X) (hk : P.k ≤ 2) : energyGap T.A P < 1/(K:ℝ) := by
  by_contra! hh
  obtain ⟨Q, -, hl, hr⟩ := T.stages hC hK pal large P hk hh (17*C*K) le_rfl
  have hp : 0 < energyGap T.A Q := lt_of_lt_of_le (by positivity) hl
  have hw : 0 < 17*(C:ℝ)*(1/energyGap T.A Q) := by positivity
  push_cast at hr
  linarith only [hw,hr]

end Table
end
end Rainbow

end
