import Mathlib.Analysis.SpecialFunctions.Pow.Real

/-!
# Counting chains of three successive coincidences

The three-map instance of Katz and Tao, arXiv:math/9906097, Lemma 2.1.
Here repeated Cauchy–Schwarz on the middle fibers gives constant one directly.
-/
namespace Erdos688.AP
open Finset

variable {α β γ : Type*} [DecidableEq β]

def joined (L : Finset α) (R : Finset γ) (f : α → β) (g : γ → β) : Finset (α × γ) :=
  (L ×ˢ R).filter fun z => f z.1 = g z.2

theorem mem_joined {L : Finset α} {R : Finset γ} {f : α → β} {g : γ → β} {z : α × γ} :
    z ∈ joined L R f g ↔ (z.1 ∈ L ∧ z.2 ∈ R) ∧ f z.1 = g z.2 := by
  simp only [joined, mem_filter, mem_product]

private def block (X : Finset α) (f : α → β) (b : β) :=
  X.filter fun x => f x = b

private theorem sum_block {X : Finset α} {B : Finset β} {f : α → β}
    (hf : ∀ x ∈ X, f x ∈ B) :
    ∑ b ∈ B, (block X f b).card = X.card := by
  simpa [block] using sum_fiberwise_of_maps_to hf (fun _ => (1 : ℕ))

private theorem joined_card {L : Finset α} {B : Finset β} {f : α → β}
    (hf : ∀ x ∈ L, f x ∈ B) (R : Finset γ) (g : γ → β) :
    (joined L R f g).card = ∑ b ∈ B, (block L f b).card * (block R g b).card := by
  have hm : ∀ z ∈ joined L R f g, f z.1 ∈ B := fun z hz => hf _ (mem_joined.mp hz).1.1
  rw [← sum_block hm]
  refine sum_congr rfl fun b _ => ?_
  rw [← card_product]
  congr 1
  ext ⟨x,y⟩
  simp only [block, mem_filter, mem_joined, mem_product]
  grind

theorem joined_lower {X : Finset α} {B : Finset β} {f : α → β}
    (hf : ∀ x ∈ X, f x ∈ B) :
    X.card ^ 2 ≤ B.card * (joined X X f f).card := by
  rw [joined_card hf, ← sum_block hf]
  simpa [sq] using sum_mul_sq_le_sq_mul_sq B (fun _ => 1) (fun b => (block X f b).card)

private theorem row_card (X : Finset α) (f g : α → β) (b : β) :
    (block (joined X X f f) (fun z => g z.1) b).card =
      ∑ x ∈ block X g b, (block X f (f x)).card := by
  have he : block (joined X X f f) (fun z => g z.1) b = joined (block X g b) X f f := by
    ext z
    simp only [block, mem_filter, mem_joined]
    tauto
  rw [he, joined, card_filter, sum_product]
  refine sum_congr rfl fun x _ => ?_
  simp only [block, card_filter, eq_comm]

private theorem cs (S : Finset α) (f g h : α → ℝ)
    (hf : ∀ i ∈ S, 0 ≤ f i) (hg : ∀ i ∈ S, 0 ≤ g i) (hh : ∀ i ∈ S, 0 ≤ h i)
    (hle : ∀ i ∈ S, f i ^ 2 ≤ g i * h i) :
    (∑ i ∈ S, f i) ^ 2 ≤ (∑ i ∈ S, g i) * ∑ i ∈ S, h i := by
  have hsum : ∑ i ∈ S, f i ≤ ∑ i ∈ S, √(g i) * √(h i) := by
    refine sum_le_sum fun i hi => ?_
    rw [← Real.sqrt_mul (hg i hi), Real.le_sqrt (hf i hi) (mul_nonneg (hg i hi) (hh i hi))]
    exact hle i hi
  refine (pow_le_pow_left₀ (sum_nonneg hf) hsum 2).trans ?_
  convert sum_mul_sq_le_sq_mul_sq S (fun i => √(g i)) (fun i => √(h i)) using 1
  congr 1
  · exact sum_congr rfl fun i hi => (Real.sq_sqrt (hg i hi)).symm
  · exact sum_congr rfl fun i hi => (Real.sq_sqrt (hh i hi)).symm

private noncomputable def weight (X : Finset α) (f : α → β) (x : α) : ℝ :=
  ((block X f (f x)).card : ℝ)⁻¹

private theorem weight_sum {X : Finset α} {B : Finset β} {f : α → β}
    (hf : ∀ x ∈ X, f x ∈ B) : ∑ x ∈ X, weight X f x ≤ (B.card : ℝ) := by
  unfold weight
  rw [← sum_fiberwise_of_maps_to' hf (fun b => ((block X f b).card : ℝ)⁻¹)]
  calc
    _ ≤ ∑ _ ∈ B, (1 : ℝ) := by
      refine sum_le_sum fun b _ => ?_
      rw [sum_const, nsmul_eq_mul]
      change ((block X f b).card : ℝ) * ((block X f b).card : ℝ)⁻¹ ≤ 1
      by_cases hz : ((block X f b).card : ℝ) = 0
      · simp [hz]
      · exact (mul_inv_cancel₀ hz).le
    _ = _ := by simp

private theorem row_lower (X : Finset α) (f g : α → β) (b : β) :
    ((block X g b).card : ℝ) ^ 2 ≤
      ((block (joined X X f f) (fun z => g z.1) b).card : ℝ) *
      ∑ x ∈ block X g b, weight X f x := by
  rw [row_card, Nat.cast_sum]
  have hl : ∀ x ∈ block X g b, (1 : ℝ) ^ 2 ≤
      ((block X f (f x)).card : ℝ) * weight X f x := by
    intro x hx
    have hp : 0 < (block X f (f x)).card :=
      card_pos.mpr ⟨x, mem_filter.mpr ⟨(mem_filter.mp hx).1,rfl⟩⟩
    rw [weight, mul_inv_cancel₀ (by positivity)]
    simp
  simpa using cs (block X g b) (fun _ => 1) (fun x => ((block X f (f x)).card : ℝ))
    (weight X f) (by intros; norm_num) (by intros; positivity)
    (by intros; unfold weight; positivity) hl

private theorem cs_four (S : Finset α) (n A B Q R : α → ℝ)
    (hn : ∀ i, 0 ≤ n i) (ha : ∀ i, 0 ≤ A i) (hb : ∀ i, 0 ≤ B i)
    (hq : ∀ i, 0 ≤ Q i) (hr : ∀ i, 0 ≤ R i)
    (h₁ : ∀ i, n i ^ 2 ≤ A i * Q i) (h₂ : ∀ i, n i ^ 2 ≤ B i * R i) :
    (∑ i ∈ S, n i) ^ 4 ≤ ((S.card : ℝ) * ∑ i ∈ S, A i * B i) *
      ((∑ i ∈ S, Q i) * ∑ i ∈ S, R i) := by
  have h₃ : ∀ i ∈ S, n i ^ 2 ≤ √(A i * B i) * √(Q i * R i) := by
    intro i _
    rw [← Real.sqrt_mul (mul_nonneg (ha i) (hb i)), Real.le_sqrt (sq_nonneg _)
      (mul_nonneg (mul_nonneg (ha i) (hb i)) (mul_nonneg (hq i) (hr i))), sq (n i ^ 2)]
    exact (mul_le_mul (h₁ i) (h₂ i) (sq_nonneg _) (mul_nonneg (ha i) (hq i))).trans
      (by ring_nf; exact le_rfl)
  have hc := cs S n (fun i => √(A i * B i)) (fun i => √(Q i * R i))
    (fun i _ => hn i) (fun _ _ => Real.sqrt_nonneg _) (fun _ _ => Real.sqrt_nonneg _) h₃
  rw [show 4 = 2 * 2 by rfl, pow_mul]
  refine (pow_le_pow_left₀ (sq_nonneg _) hc 2).trans ?_
  rw [mul_pow]
  refine mul_le_mul ?_ ?_ (sq_nonneg _)
    (mul_nonneg (by positivity) (sum_nonneg fun i _ => mul_nonneg (ha i) (hb i)))
  · have h := cs S (fun i => √(A i * B i)) (fun _ => 1) (fun i => A i * B i)
      (fun _ _ => Real.sqrt_nonneg _) (fun _ _ => zero_le_one)
      (fun i _ => mul_nonneg (ha i) (hb i)) (fun i _ => by
        rw [Real.sq_sqrt (mul_nonneg (ha i) (hb i)), one_mul])
    simpa using h
  · exact cs S _ Q R (fun _ _ => Real.sqrt_nonneg _) (fun i _ => hq i) (fun i _ => hr i)
      (fun i _ => (Real.sq_sqrt (mul_nonneg (hq i) (hr i))).le)

/-- A chain is stored in the order ((x₁,x₀),(x₂,x₃)). -/
def chains (X : Finset α) (f g h : α → β) :=
  joined (joined X X f f) (joined X X h h) (fun z => g z.1) (fun z => g z.1)

theorem chain_lower {X : Finset α} {F G H : Finset β} {f g h : α → β}
    (hf : ∀ x ∈ X, f x ∈ F) (hg : ∀ x ∈ X, g x ∈ G) (hh : ∀ x ∈ X, h x ∈ H) :
    X.card ^ 4 ≤ (G.card * (chains X f g h).card) * (F.card * H.card) := by
  let a := fun (l : α → β) (i : β) =>
    ((block (joined X X l l) (fun z => g z.1) i).card : ℝ)
  let q := fun (l : α → β) (i : β) => ∑ x ∈ block X g i, weight X l x
  have ha (l : α → β) (i : β) : 0 ≤ a l i := by unfold a; positivity
  have hq (l : α → β) (i : β) : 0 ≤ q l i := by
    exact sum_nonneg fun x _ => by unfold weight; positivity
  have hsum (l : α → β) : ∑ i ∈ G, q l i = ∑ x ∈ X, weight X l x :=
    sum_fiberwise_of_maps_to hg (weight X l)
  have hem : ∀ z ∈ joined X X f f, g z.1 ∈ G :=
    fun z hz => hg _ (mem_joined.mp hz).1.1
  have hcard : ∑ i ∈ G, a f i * a h i = ((chains X f g h).card : ℝ) := by
    rw [chains, joined_card hem, Nat.cast_sum]
    simp only [a, Nat.cast_mul]
  have hc := cs_four G (fun i => ((block X g i).card : ℝ)) (a f) (a h) (q f) (q h)
    (fun _ => by positivity) (ha f) (ha h) (hq f) (hq h) (row_lower X f g) (row_lower X h g)
  rw [← Nat.cast_sum, sum_block hg, hcard] at hc
  have hprod := mul_le_mul ((hsum f).le.trans (weight_sum hf)) ((hsum h).le.trans (weight_sum hh))
    (sum_nonneg fun i _ => hq h i) (by positivity)
  have hfinal := hc.trans (mul_le_mul_of_nonneg_left hprod (by positivity))
  exact_mod_cast hfinal

#print axioms chain_lower
end Erdos688.AP
