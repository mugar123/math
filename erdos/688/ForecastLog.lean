import ProposalFirst

/-!
# Control logarítmico de un precio multiplicativo

El signo se mantiene fijo durante todos los pasos considerados. Solo hace
falta controlar la suma de las segundas entradas, que vendrán de partes
disjuntas de las filas reales.
-/
namespace Erdos688.Forecast
open Finset Proposal

theorem log_lower {u : ℝ} (hu : -(1/2) ≤ u) :
    u - u^2 ≤ Real.log (1 + u) := by
  let f (x : ℝ) := Real.log (1+x) - x + x^2
  let g (x : ℝ) := x*(1+2*x)/(1+x)
  have hd : ∀ x : ℝ, -(1/2) ≤ x → HasDerivAt f (g x) x := by
    intro x hx
    have hz : 1 + x ≠ 0 := by linarith
    have h := hasDerivAt_id' x
    have he := ((((h.const_add 1).log hz).sub h).add (h.pow 2))
    have hg : g x = 1/(1+x)-1+(↑(2:ℕ):ℝ)*x^(2-1:ℕ)*1 := by
      dsimp [g]
      norm_num
      field_simp
      ring
    rw [hg]
    exact he
  have h0 : f 0 = 0 := by simp [f]
  have hresult : 0 ≤ f u := by
    rw [← h0]
    rcases le_total u 0 with hn|hn
    · have hanti : AntitoneOn f (Set.Icc u 0) := by
        apply antitoneOn_of_hasDerivWithinAt_nonpos (f' := g) (convex_Icc u 0)
        · exact fun x hx => (hd x (hu.trans hx.1)).continuousAt.continuousWithinAt
        · exact fun x hx => (hd x (hu.trans (interior_subset hx).1)).hasDerivWithinAt
        · intro x hx
          obtain ⟨hl,hr⟩ := Set.mem_Icc.mp (interior_subset hx)
          exact div_nonpos_of_nonpos_of_nonneg
            (mul_nonpos_of_nonpos_of_nonneg hr (by linarith)) (by linarith)
      exact hanti ⟨le_rfl, hn⟩ ⟨hn, le_rfl⟩ hn
    · have hmono : MonotoneOn f (Set.Icc 0 u) := by
        have hp : ∀ x ∈ Set.Icc (0:ℝ) u, -(1/2) ≤ x :=
          fun x hx => le_trans (by norm_num) hx.1
        apply monotoneOn_of_hasDerivWithinAt_nonneg (f' := g) (convex_Icc 0 u)
        · exact fun x hx => (hd x (hp x hx)).continuousAt.continuousWithinAt
        · exact fun x hx => (hd x (hp x (interior_subset hx))).hasDerivWithinAt
        · intro x hx
          have hp : 0 ≤ x := (interior_subset hx).1
          dsimp [g]
          positivity
      exact hmono ⟨le_rfl, hn⟩ ⟨hn, le_rfl⟩ hn
  dsimp [f] at hresult
  linarith only [hresult]

noncomputable def fee (δ C m t : ℝ) := (C*m/δ + 2*δ*t)/(1-δ)

variable {a b d δ m t C : ℝ}

theorem signed_lower (ha : 0 ≤ a) (hb : b ≤ m) (ha' : a ≤ m) (hb' : 0 ≤ b)
    (hs : d = a-b ∨ d = b-a) : -m ≤ d := by
  rcases hs with h|h <;> linarith

theorem signed_quadratic (ha : 0 ≤ a) (hb : 0 ≤ b) (ha' : a ≤ m) (hb' : b ≤ m)
    (hs : d = a-b ∨ d = b-a) : d^2 ≤ m*(a+b) := by
  rcases hs with h|h <;>
    nlinarith only [congrArg (fun w : ℝ => w^2) h, mul_nonneg ha hb,
      mul_le_mul_of_nonneg_right ha' ha, mul_le_mul_of_nonneg_right hb' hb]

theorem factor_lower (hm : 0 < m) (hd : -m ≤ d) (hp : 0 < δ) (hq : δ ≤ 1/2) :
    -(1/2) ≤ δ*d/m := by
  apply (le_div_iff₀ hm).mpr
  linarith only [mul_le_mul_of_nonneg_left hd hp.le, mul_le_mul_of_nonneg_right hq hm.le]

theorem gain_log (hm : 0 < m) (hp : 0 < δ) (hq : δ ≤ 1/2)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (ha' : a ≤ m) (hb' : b ≤ m)
    (hs : d = a-b ∨ d = b-a) :
    δ*d-δ^2*(a+b) ≤ m*Real.log (1+δ*d/m) := by
  have hz := factor_lower hm (signed_lower ha hb' ha' hb hs) hp hq
  refine le_trans ?_ (mul_le_mul_of_nonneg_left (log_lower hz) hm.le)
  have he := mul_le_mul_of_nonneg_left (signed_quadratic ha hb ha' hb' hs) hp.le
  field_simp
  linarith only [he]


theorem finish_fee {a b d : ℝ} (hm : 0 < m) (hp : 0 < δ) (hq : δ ≤ 1/2)
    (ht : 0 ≤ t) (hC : 0 ≤ C) (hbt : b ≤ t) (hs : d = a-b ∨ d = b-a)
    (hl : δ*d-δ^2*(a+b) ≤ m*C) : d ≤ fee δ C m t := by
  have hz : 0 < 1-δ := by linarith
  by_cases hd : d ≤ 0
  · exact hd.trans (by unfold fee; positivity)
  have he : a+b ≤ 2*t+d := by rcases hs with h|h <;> linarith
  rw [fee, le_div_iff₀ hz, ← sub_le_iff_le_add, le_div_iff₀ hp]
  linarith only [hl, mul_le_mul_of_nonneg_left he (sq_nonneg δ)]

theorem net_fee {a b d F : Weight} {l : ℕ} (hm : 0 < m) (hp : 0 < δ) (hq : δ ≤ 1/2)
    (ht : 0 ≤ t) (hC : 0 ≤ C)
    (ha : ∀ i < l, a i ∈ Set.Icc (0:ℝ) m)
    (hb : ∀ i < l, b i ∈ Set.Icc (0:ℝ) m)
    (hs : (∀ i < l, d i = a i-b i) ∨ (∀ i < l, d i = b i-a i))
    (hbt : ∑ i ∈ range l, b i ≤ t)
    (hf : ∀ i < l, 0 < F i)
    (hu : ∀ i < l, F (i+1) = F i * (1+δ*d i/m))
    (hl : Real.log (F l) - Real.log (F 0) ≤ C) :
    ∑ i ∈ range l, d i ≤ fee δ C m t := by
  have hi (i : ℕ) (hi : i ∈ range l) :
      δ*d i-δ^2*(a i+b i) ≤ m*(Real.log (F (i+1))-Real.log (F i)) := by
    have hg := mem_range.mp hi
    have h : d i = a i-b i ∨ d i = b i-a i :=
      hs.imp (fun h => h i hg) (fun h => h i hg)
    obtain ⟨ha,ha'⟩ := ha i hg
    obtain ⟨hb,hb'⟩ := hb i hg
    have hpos : 0 < 1+δ*d i/m := by
      linarith only [factor_lower hm (signed_lower ha hb' ha' hb h) hp hq]
    rw [hu i hg, Real.log_mul (hf i hg).ne' hpos.ne', add_sub_cancel_left]
    exact gain_log hm hp hq ha hb ha' hb' h
  have he := sum_le_sum hi
  rw [sum_sub_distrib,←mul_sum,←mul_sum,←mul_sum,sum_add_distrib,
      sum_range_sub (fun i => Real.log (F i))] at he
  refine finish_fee (a := ∑ i ∈ range l, a i) hm hp hq ht hC hbt ?_
    (he.trans (mul_le_mul_of_nonneg_left hl hm.le))
  simp only [← sum_sub_distrib]
  exact hs.imp (fun h => sum_congr rfl fun i hi => h i (mem_range.mp hi))
    (fun h => sum_congr rfl fun i hi => h i (mem_range.mp hi))

#print axioms log_lower
#print axioms net_fee
end Erdos688.Forecast
