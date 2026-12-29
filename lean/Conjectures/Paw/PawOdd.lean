import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Paw

/-- Eight times the count for the best split at the two fixed totals. -/
def score (s t : ℤ) : ℤ :=
  (s^2 - s%2)*(s-2)*t + (t^2 - t%2)*(t-2)*s

def oddV (h x : ℤ) := score (h-x) (h+x+1)
def evenV (h x : ℤ) := score (h-x) (h+x)

def Opt (f : ℤ → ℤ) (h x : ℤ) : Prop :=
  0 ≤ x ∧ x ≤ h ∧ ∀ y, 0 ≤ y → y ≤ h → f y ≤ f x

def Two (f : ℤ → ℤ) (h : ℤ) : Prop :=
  ∃ x y, Opt f h x ∧ Opt f h y ∧ x < y

lemma paritySq (x : ℤ) : x^2%2 = x%2 := by
  rw [sq, Int.mul_emod]
  rcases (show x%2 = 0 ∨ x%2 = 1 by omega) with h|h <;> rw [h] <;> rfl

lemma incSq {x y : ℤ} (h : 0 ≤ x) (e : x < y) : x^2 + 2*x + 1 ≤ y^2 := by
  nlinarith [mul_nonneg (show 0 ≤ y-(x+1) by omega) (show 0 ≤ y+(x+1) by omega)]

lemma odd_step (h x : ℤ) :
    oddV h x - oddV h (x-1) = 8*x*(h+(h-x)%2-x^2) := by
  unfold oddV score
  rw [show (h+(x-1)+1)%2 = (h-x)%2 by omega,
      show (h-(x-1))%2 = 1-(h-x)%2 by omega,
      show (h+x+1)%2 = 1-(h-x)%2 by omega]
  ring

lemma odd_zero {h x : ℤ} (px : 0 < x) :
    oddV h x = oddV h (x-1) ↔ x^2 = h ∨ x^2 = h+1 := by
  have hz : 8*x ≠ 0 := by omega
  rw [← sub_eq_zero, odd_step, mul_eq_zero, or_iff_right hz]
  have := paritySq x
  omega

lemma odd_up {h x : ℤ} (px : 0 < x) (u : x^2 < h) :
    oddV h (x-1) < oddV h x := by
  rw [← sub_pos, odd_step]
  exact mul_pos (by omega) (by omega)

lemma odd_down {h x : ℤ} (px : 0 < x) (u : h+1 < x^2) :
    oddV h x < oddV h (x-1) := by
  rw [← sub_neg, odd_step]
  exact mul_neg_of_pos_of_neg (by omega) (by omega)

lemma climb (f : ℤ → ℤ) {a b : ℤ} (le : a ≤ b)
    (step : ∀ k, a < k → k ≤ b → f (k-1) ≤ f k) : f a ≤ f b := by
  obtain ⟨n, hn⟩ : ∃ n : ℕ, b = a + n := ⟨(b-a).toNat, by omega⟩
  subst b
  clear le
  induction n with
  | zero => simp
  | succ n ih =>
    have ht := step (a+↑(n+1)) (by omega) (by omega)
    rw [show a+↑(n+1)-1 = a+(n : ℤ) by omega] at ht
    exact (ih fun k e l => step k e (by omega)).trans ht

theorem odd_tie {h : ℤ} (hh : 5 ≤ h) :
    Two (oddV h) h ↔ ∃ m : ℤ, 3 ≤ m ∧ (m^2 = h ∨ m^2 = h+1) := by
  constructor
  · rintro ⟨x, y, ⟨hx, _, ox⟩, ⟨hy, hy', oy⟩, lt⟩
    have up := ox (x+1) (by omega) (by omega)
    have dn := oy (y-1) (by omega) (by omega)
    have a : h ≤ (x+1)^2 := by
      by_contra! h'
      have b := odd_up (by omega : 0 < x+1) h'
      rw [show x+1-1=x by omega] at b
      omega
    have b : y^2 ≤ h+1 := by
      by_contra! h'
      exact (odd_down (by omega : 0 < y) h').not_ge dn
    have e : x+1=y := by
      by_contra z
      have := incSq (by omega : 0 ≤ x+1) (by omega : x+1 < y)
      omega
    rw [e] at a
    have p : 3 ≤ y := by
      by_contra z
      have := incSq hy (show y < 3 by omega)
      nlinarith
    exact ⟨y, p, by omega⟩
  · rintro ⟨m, pm, e⟩
    have u : m ≤ h := by rcases e with e | e <;> nlinarith
    have tie := (odd_zero (by omega : 0 < m) (h := h)).mpr e
    have mx : ∀ y : ℤ, 0 ≤ y → oddV h y ≤ oddV h m := by
      intro y hy
      by_cases lt : y < m
      · rw [tie]
        refine climb _ (by omega : y ≤ m-1) ?_
        intro k hk l
        have := incSq (show 0 ≤ k by omega) (show k < m by omega)
        exact (odd_up (by omega) (by omega)).le
      · have r := climb (fun z => -oddV h z) (by omega : m ≤ y) (by
          intro k hk _
          have := incSq (show 0 ≤ m by omega) hk
          exact neg_le_neg (odd_down (by omega) (by omega)).le)
        exact neg_le_neg_iff.mp r
    exact ⟨m-1, m, ⟨by omega, by omega, fun y hy _ => (mx y hy).trans tie.le⟩,
      ⟨by omega, u, fun y hy _ => mx y hy⟩, by omega⟩
end Paw
