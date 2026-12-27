module

public import Rainbow.Block

/-! The sum of the normalized blocks and its correlation with the residual. -/
@[expose] public section
namespace Rainbow
open Finset
open scoped Classical
noncomputable section

variable {X Z : Type} [Fintype X]

def bundle [Fintype Z] (W : Z → Mat X X) : Mat X X :=
  fun x y => ∑ z, W z x y

lemma dot_bundle [Fintype Z] (W : Z → Mat X X) (A : Mat X X) :
    dot A (bundle W) = ∑ z, dot A (W z) := by
  simp only [dot, bundle, mul_sum]
  rw [sum_comm (s := (univ : Finset Z))]
  exact sum_congr rfl fun _ _ => sum_comm

def energyGap (A : Mat X X) (P : Rows X) : ℝ :=
  (sq (P.avg A) - sq A / 2) / (Fintype.card X : ℝ)^2

lemma gap_mul [Nonempty X] (A : Mat X X) (P : Rows X) :
    energyGap A P * (Fintype.card X : ℝ)^2 = sq (P.avg A) - sq A / 2 := by
  unfold energyGap
  have hn := Fintype.card_pos (α := X)
  exact div_mul_cancel₀ _ (by positivity)

lemma gap_sub [Nonempty X] (A : Mat X X) {P Q : Rows X} (g : P.Finer Q) :
    (energyGap A Q - energyGap A P) * (Fintype.card X : ℝ)^2 =
      sq (Q.avg A - P.avg A) := by
  rw [sub_mul, gap_mul, gap_mul, Rows.increment A g]
  ring

namespace Table
variable (T : Table X Z) (P : Rows X) (K : ℕ)

lemma gap_le_one [Nonempty X] : energyGap T.A P ≤ 1 := by
  apply (div_le_iff₀ (by positivity : 0 < (Fintype.card X : ℝ)^2)).mpr
  linarith [P.sq_avg_le T.A, T.sq_A_le, sq_nonneg T.A]

def W (z : Z) : Mat X X :=
  fun x y => T.atom (P.part (P.lab x)) K z x y

def test (z : Z) (x : X) : Bool := decide (x ∈ T.sites (P.part (P.lab x)) K z)

lemma W_flat (z : Z) {Q : Rows X} (g : P.Finer Q) :
    (Q.split (T.test P K z)).Flat (T.W P K z) := by
  intro x u he y
  obtain ⟨hl,ht⟩ := Q.split_eq (T.test P K z) he
  have h := g hl
  simp only [test, h, decide_eq_decide] at ht
  simp only [W, atom, factor, h, ht]

lemma W_norm (z : Z) : sq (T.W P K z) ≤ P.k * (4*(K:ℝ)) := by
  simp only [sq, dot, ← pow_two]
  rw [← P.sum_parts]
  calc
    _ ≤ ∑ _i : Fin P.k, 4*(K:ℝ) := by
      refine sum_le_sum fun i _ => ?_
      apply le_trans _ (T.atom_norm (P.part i) K z)
      refine le_of_eq (sum_congr rfl fun x hx => ?_)
      simp only [W, P.mem_part.mp hx]
    _ = _ := by simp

variable [Fintype Z]

lemma bundle_norm : sq (bundle (T.W P K)) ≤
    (Fintype.card X : ℝ) * (Fintype.card Z : ℝ) := by
  simp only [sq, dot, ← pow_two]
  rw [← P.sum_parts]
  calc
    _ ≤ ∑ i, ((P.part i).card : ℝ) * (Fintype.card Z : ℝ) := by
      refine sum_le_sum fun i _ => ?_
      apply le_trans _ (T.palette_norm (P.part i) K)
      refine le_of_eq (sum_congr rfl fun x hx => ?_)
      simp only [bundle, W, P.mem_part.mp hx]
    _ = _ := by rw [← sum_mul, P.sum_cards]

omit [Fintype Z] in
lemma color_gain (z : Z) :
    (∑ x, ∑ y ∈ T.kept K x z, (P.avg T.A x y - 1/2)) ≤
      dot (P.avg T.A - T.A) (T.W P K z) + P.k * (2*(K:ℝ)) := by
  have he (i : Fin P.k) :
      ∑ x ∈ P.part i, ∑ y ∈ T.kept K x z, (P.avg T.A x y - 1/2) ≤
        (∑ x ∈ P.part i, ∑ y, (P.avg T.A - T.A) x y * T.W P K z x y) + 2*K := by
    have hf : ∀ x ∈ P.part i, ∀ u ∈ P.part i, ∀ y, P.avg T.A x y = P.avg T.A u y :=
      fun x hx u hu => P.flat_avg T.A ((P.mem_part.mp hx).trans (P.mem_part.mp hu).symm)
    refine (T.atom_gain (P.part i) K z _ hf).trans ?_
    refine add_le_add ?_ le_rfl
    exact le_of_eq (sum_congr rfl fun x hx => by simp only [W, P.mem_part.mp hx])
  have hs := sum_le_sum (s := univ) (fun i _ => he i)
  rw [P.sum_parts, sum_add_distrib, P.sum_parts, sum_const, card_univ, Fintype.card_fin,
    nsmul_eq_mul] at hs
  exact hs

lemma raw_gain (hK : 0 < K) :
    sq (P.avg T.A) - sq T.A / 2 ≤
      dot (P.avg T.A - T.A) (bundle (T.W P K)) +
      (Fintype.card Z : ℝ) * (P.k * (2*K)) +
      P.k * (Fintype.card X : ℝ) + (Fintype.card X : ℝ)^2 / (4*K) := by
  have h := sum_le_sum (s := univ) (fun z _ => T.color_gain P K z)
  rw [sum_add_distrib, ← dot_bundle, sum_const, card_univ, nsmul_eq_mul] at h
  exact (T.loss P hK).trans (add_le_add (add_le_add h le_rfl) le_rfl)

end Table

private lemma cost {n h k C K m : ℝ} (hn : 0 ≤ n) (hk : 0 ≤ k)
    (hC : 1 ≤ C) (hK : 1 ≤ K) (hm : m ≤ C*n)
    (big : 16*C*k*K^2 ≤ n) (hh : 1/K ≤ h) :
    m * (k * (2*K)) + k*n + n^2/(4*K) ≤ h*n^2/2 := by
  have hkn : 0 ≤ k*n*K := by positivity
  have hck : 1 ≤ C*K := one_le_mul_of_one_le_of_one_le hC hK
  have ha := mul_le_mul_of_nonneg_right hm (by positivity : 0 ≤ k * (2*K) * (4*K))
  have hb := mul_le_mul_of_nonneg_right hck hkn
  have hc := mul_le_mul_of_nonneg_right big hn
  have hd : 0 ≤ C*k*K^2*n := by positivity
  have he : m * (k * (2*K)) + k*n ≤ n^2/(4*K) := by
    apply (le_div_iff₀ (by positivity : 0 < 4*K)).mpr
    linarith only [ha,hb,hc,hd]
  have hf := mul_le_mul_of_nonneg_right hh (_root_.sq_nonneg n)
  apply (add_le_add he le_rfl).trans
  apply le_trans _ (div_le_div_of_nonneg_right hf (by norm_num : (0:ℝ) ≤ 2))
  apply le_of_eq
  have hkpos : 0 < K := by linarith
  field_simp
  ring

namespace Table
variable [Fintype Z] [Nonempty X] (T : Table X Z) (P : Rows X)

lemma correlation {C K : ℕ} (hC : 1 ≤ C) (hK : 1 ≤ K)
    (pal : Fintype.card Z ≤ C * Fintype.card X)
    (big : 16*C*P.k*K^2 ≤ Fintype.card X)
    (hh : 1/(K:ℝ) ≤ energyGap T.A P) :
    energyGap T.A P * (Fintype.card X : ℝ)^2 / 2 ≤
      dot (P.avg T.A - T.A) (bundle (T.W P K)) := by
  have hc := cost (n := (Fintype.card X : ℝ)) (k := (P.k : ℝ)) (m := Fintype.card Z)
    (C := C) (K := K) (by positivity) (by positivity) (by exact_mod_cast hC)
    (by exact_mod_cast hK) (by exact_mod_cast pal) (by exact_mod_cast big) hh
  have hw := T.raw_gain P K hK
  rw [← gap_mul] at hw
  linarith only [hc,hw]

end Table
end
end Rainbow

end
