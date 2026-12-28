import Mathlib.Analysis.SpecialFunctions.Trigonometric.DerivHyp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Erdős 688. Stability on a binary tree of interval averages.
    The two nonnegative coordinates at a leaf are f and the increment g.
    Each child has half the mass of its parent. -/

namespace Erdos688.HalfEnergy
noncomputable section
open Real

inductive Tree where
  | leaf (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
  | fork (l r : Tree)

def avg (u : ℝ → ℝ → ℝ) : Tree → ℝ
  | .leaf x y _ _ => u x y
  | .fork l r => (avg u l + avg u r) / 2

def f (T : Tree) := avg (fun x _ => x) T
def g (T : Tree) := avg (fun _ y => y) T

def bill (k : Tree → Tree → ℝ) : Tree → ℝ
  | .leaf _ _ _ _ => 0
  | .fork l r => k l r + (bill k l + bill k r) / 2

def coef (m h : ℝ) := exp (-m / 2) * h

def item (u : Tree → ℝ) (l r : Tree) :=
  coef ((u l + u r) / 2) ((u l - u r) / 2)

def diff (l r : Tree) :=
  (item (fun T => f T + g T) l r - item f l r) ^ 2

def charge (u : Tree → ℝ) (l r : Tree) := item u l r ^ 2

theorem avg_nonneg (u : ℝ → ℝ → ℝ) (hu : ∀ x y, 0 ≤ x → 0 ≤ y → 0 ≤ u x y)
    (T : Tree) : 0 ≤ avg u T := by
  induction T with
  | leaf x y h k => exact hu x y h k
  | fork l r hl hr => rw [avg]; exact div_nonneg (add_nonneg hl hr) (by norm_num)

theorem g_nonneg (T : Tree) : 0 ≤ g T :=
  avg_nonneg _ (fun _ _ _ hy => hy) T

theorem exp_split (m h : ℝ) :
    (coef m h)^2 ≤ exp (-(m + h)) + exp (-(m - h)) - 2*exp (-m) := by
  have hh : (h/2)^2 ≤ sinh (h/2)^2 := by
    rcases le_total 0 (h/2) with hx | hx
    · exact pow_le_pow_left₀ hx (self_le_sinh_iff.mpr hx) 2
    · have hle := sinh_le_self_iff.mpr hx
      nlinarith only [mul_nonneg (sub_nonneg.mpr hle) (by linarith : 0 ≤ -(h/2 + sinh (h/2)))]
  have he : h^2 ≤ exp h + exp (-h) - 2 := by
    have hc := cosh_two_mul (h/2)
    rw [show 2*(h/2)=h by ring, cosh_eq h, cosh_sq (h/2)] at hc
    linarith only [hh,hc]
  unfold coef
  rw [mul_pow, sq, ← exp_add, show -m / 2 + -m / 2 = -m by ring,
      show -(m+h) = -m + -h by ring, show -(m-h) = -m+h by ring,
      exp_add, exp_add]
  linarith only [mul_le_mul_of_nonneg_left he (exp_pos (-m)).le]

theorem local_energy (u : ℝ → ℝ → ℝ) (hu : ∀ x y, 0 ≤ x → 0 ≤ y → 0 ≤ u x y)
    (T : Tree) : bill (charge (avg u)) T ≤ 2*(1-exp (-avg u T)) := by
  induction T with
  | leaf x y h k =>
    rw [bill, avg]
    have he := exp_le_one_iff.mpr (neg_nonpos.mpr (hu x y h k))
    linarith
  | fork l r hl hr =>
    rw [bill, avg]
    have h := exp_split ((avg u l + avg u r)/2) ((avg u l - avg u r)/2)
    rw [show (avg u l + avg u r)/2 + (avg u l - avg u r)/2 = avg u l by ring,
        show (avg u l + avg u r)/2 - (avg u l - avg u r)/2 = avg u r by ring] at h
    unfold charge item
    unfold charge item at hl hr
    linarith only [hl,hr,h]

theorem energy_f (T : Tree) : bill (charge f) T ≤ 2 := by
  have he : bill (charge f) T ≤ 2*(1-exp (-f T)) :=
    local_energy (fun x _ => x) (fun _ _ h _ => h) T
  linarith only [he,exp_pos (-f T)]

theorem energy_g (T : Tree) : bill (charge g) T ≤ 2*g T := by
  have he : bill (charge g) T ≤ 2*(1-exp (-g T)) :=
    local_energy (fun _ y => y) (fun _ _ _ h => h) T
  linarith only [he,add_one_le_exp (-g T)]

theorem move (m n h k c : ℝ) (hm : 0 ≤ m) (hn : 0 ≤ n)
    (hc : min 1 (n/2) ≤ c) :
    (coef (m+n) (h+k) - coef m h)^2 ≤ 2*(coef n k)^2 + 2*c^2*(coef m h)^2 := by
  have ha : exp (-m/2) ≤ 1 := exp_le_one_iff.mpr (by linarith)
  have hb : exp (-n/2) ≤ 1 := exp_le_one_iff.mpr (by linarith)
  have hd : 1 - exp (-n/2) ≤ c := le_trans (le_min
    (by linarith only [exp_pos (-n/2)]) (by linarith only [add_one_le_exp (-n/2)])) hc
  have ht := mul_le_mul_of_nonneg_right
    (pow_le_pow_left₀ (exp_pos _).le ha 2) (sq_nonneg (coef n k))
  have hu := mul_le_mul_of_nonneg_right
    (pow_le_pow_left₀ (sub_nonneg.mpr hb) hd 2) (sq_nonneg (coef m h))
  have hv : coef (m+n) (h+k) - coef m h =
      exp (-m/2)*coef n k - (1-exp (-n/2))*coef m h := by
    unfold coef
    rw [show -(m+n)/2 = -m/2 + -n/2 by ring, exp_add]
    ring
  rw [hv]
  linarith only [ht,hu,sq_nonneg (exp (-m/2)*coef n k + (1-exp (-n/2))*coef m h)]

theorem fork_move (l r : Tree) (c : ℝ) (hc : min 1 (g (.fork l r)/2) ≤ c) :
    diff l r ≤ 2 * charge g l r + 2*c^2*charge f l r := by
  let m := (f l + f r)/2
  let n := (g l + g r)/2
  let h := (f l - f r)/2
  let k := (g l - g r)/2
  have hm : 0 ≤ m := avg_nonneg (fun x _ => x) (fun _ _ hx _ => hx) (.fork l r)
  have hn : 0 ≤ n := g_nonneg (.fork l r)
  have he : item (fun T => f T + g T) l r = coef (m+n) (h+k) := by
    unfold item m n h k
    congr 1 <;> ring
  unfold diff
  rw [he]
  exact move m n h k c hm hn hc

theorem lower_level (b M S : ℝ) (hb : 0 ≤ b) (hS : S ≤ 2) :
    let c := max b (min 1 (M/2))
    2*c^2*S + 4*(1-c)*M ≤ 2*b^2*S + 4*(1-b)*M := by
  dsimp only
  rcases le_total (min 1 (M/2)) b with h | h
  · rw [max_eq_left h]
  rw [max_eq_right h]
  let c := min 1 (M/2)
  have hc : c ≤ M/2 := min_le_right _ _
  have hbc : 0 ≤ c^2-b^2 := sub_nonneg.mpr (pow_le_pow_left₀ hb h 2)
  have hsum : 0 ≤ M - (b+c) := by change b ≤ c at h; linarith
  change 2*c^2*S + 4*(1-c)*M ≤ _
  linarith only [mul_nonneg hbc (sub_nonneg.mpr hS), mul_nonneg (sub_nonneg.mpr h) hsum]

theorem budget (T : Tree) (b : ℝ) (hb : 0 ≤ b) (hb' : b ≤ 1) :
    bill diff T ≤ 2*bill (charge g) T + 2*b^2*bill (charge f) T + 4*(1-b)*g T := by
  induction T generalizing b with
  | leaf x y h k =>
    rw [bill,bill,bill]
    have hg := mul_nonneg (sub_nonneg.mpr hb') (g_nonneg (.leaf x y h k))
    linarith
  | fork l r hl hr =>
    let T := Tree.fork l r
    let c := max b (min 1 (g T/2))
    have hc : 0 ≤ c := le_trans hb (le_max_left _ _)
    have hc' : c ≤ 1 := max_le hb' (min_le_left _ _)
    have hv := fork_move l r c (le_max_right _ _)
    have he : bill diff T ≤
        2*bill (charge g) T + 2*c^2*bill (charge f) T + 4*(1-c)*g T := by
      unfold T
      rw [bill,bill,bill]
      rw [show g (.fork l r) = (g l+g r)/2 from rfl]
      linarith only [hv,hl c hc hc',hr c hc hc']
    linarith only [he,show 2*c^2*bill (charge f) T + 4*(1-c)*g T ≤
      2*b^2*bill (charge f) T + 4*(1-b)*g T from
        lower_level b (g T) (bill (charge f) T) hb (energy_f T)]

theorem stability (T : Tree) : bill diff T ≤ 8*g T := by
  linarith only [budget T 0 le_rfl zero_le_one,energy_g T]

end
end Erdos688.HalfEnergy
