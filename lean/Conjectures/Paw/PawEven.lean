import Conjectures.Paw.PawOdd
namespace Paw

def loss (h x : ℤ) := (x^2-h)^2 + (h-x)%2 * (h^2-x^2-2*h)

lemma even_formula (h x : ℤ) :
    evenV h x = 2*h^2*(h-1)^2 - 2*loss h x := by
  unfold evenV score loss
  rw [show (h+x)%2 = (h-x)%2 by omega]
  ring

lemma good_loss {h x : ℤ} (e : (h-x)%2 = 0) : loss h x = (x^2-h)^2 := by
  unfold loss
  rw [e, zero_mul, add_zero]

lemma better {h x : ℤ} (hh : 6 ≤ h) (hx : 0 ≤ x) (b : (h-x)%2 ≠ 0) :
    ∃ y, 0 ≤ y ∧ y ≤ h ∧ (h-y)%2 = 0 ∧ loss h y < loss h x := by
  have h1 : (h-x)%2 = 1 := by omega
  have neq : x^2 ≠ h := by have := paritySq x; omega
  have hx2 : x ≤ x^2 := by
    by_cases e : x = 0
    · simp [e]
    · nlinarith
  rcases lt_or_gt_of_ne neq with left|right
  · refine ⟨x+1, by omega, by omega, by omega, ?_⟩
    rw [good_loss (by omega : (h-(x+1))%2 = 0)]
    unfold loss
    rw [h1]
    have h2 : 0 < h^2-2*h-5*x^2+1 := by
      by_cases e : h = 6
      · have h3 : x ≤ 2 := by
          by_contra z
          nlinarith
        nlinarith
      · nlinarith [show (h-1)*(h-6)>0 from mul_pos (by omega) (by omega)]
    linarith only [h2, mul_nonneg (by omega : 0 ≤ h-x^2-1) (by omega : 0 ≤ 4*x+2)]
  · have hx3 : 3 ≤ x := by
      by_contra z
      nlinarith [incSq hx (show x < 3 by omega)]
    -- A feasible index is enough. A very large x is treated with the boundary h.
    by_cases hhx : x ≤ h+1
    · refine ⟨x-1, by omega, by omega, by omega, ?_⟩
      rw [good_loss (by omega : (h-(x-1))%2 = 0)]
      unfold loss
      rw [h1]
      have h2 : 0 < h^2-7*h+4*x-1 := by nlinarith
      linarith only [h2, mul_nonneg (by omega : 0 ≤ x^2-h) (by omega : 0 ≤ 4*x-7)]
    · refine ⟨h, by omega, by omega, by omega, ?_⟩
      rw [good_loss (by omega : (h-h)%2 = 0)]
      unfold loss
      rw [h1]
      have hs : h^2+2*h+1 ≤ x^2 := incSq (by omega) (by omega)
      linarith only [mul_nonneg (by omega : 0 ≤ x^2-h^2-1)
        (show 0 ≤ x^2+h^2-2*h-1 by nlinarith), hs, hh,
        (show 5 ≤ h^2-4*h by nlinarith)]

lemma good_max {h x : ℤ} (hh : 6 ≤ h) (o : Opt (evenV h) h x) :
    (h-x)%2 = 0 := by
  by_contra b
  obtain ⟨y, hy, uy, _, l⟩ := better hh o.1 b
  have cmp := o.2.2 y hy uy
  rw [even_formula, even_formula] at cmp
  omega

lemma even_from_equal {h x y : ℤ} (hh : 6 ≤ h) (ox : Opt (evenV h) h x)
    (oy : Opt (evenV h) h y) (lt : x < y) : y = x+2 ∧ h = (x+1)^2+1 := by
  have hx := good_max hh ox
  have hy := good_max hh oy
  have eq := le_antisymm (ox.2.2 y oy.1 oy.2.1) (oy.2.2 x ox.1 ox.2.1)
  rw [even_formula, even_formula, good_loss hy, good_loss hx] at eq
  have h0 := incSq ox.1 lt
  have gt : 0 < y^2-x^2 := by have := ox.1; omega
  have e : (y^2-x^2)*(y^2+x^2-2*h) = 0 := by linarith only [eq]
  have sum := (mul_eq_zero.mp e).resolve_left gt.ne'
  have adj : y = x+2 := by
    by_contra z
    have u := oy.2.1
    have v := ox.1
    have cmp := ox.2.2 (x+2) (by omega) (by omega)
    rw [even_formula, even_formula, good_loss hx, good_loss (by omega : (h-(x+2))%2=0)] at cmp
    have h1 := incSq (by omega : 0 ≤ x+2) (by omega : x+2 < y)
    have p := mul_pos (show 0 < y^2-(x+2)^2 by omega)
      (show 0 < (x+2)^2-x^2 by nlinarith)
    have t : 0 < (2*h-x^2-(x+2)^2)*((x+2)^2-x^2) := by
      rw [show 2*h-x^2 = y^2 by omega]
      exact p
    linarith only [cmp,t]
  rw [adj] at sum
  exact ⟨adj, by linarith only [sum]⟩

theorem even_tie {h : ℤ} (hh : 6 ≤ h) :
    Two (evenV h) h ↔ ∃ m : ℤ, 3 ≤ m ∧ h = m^2+1 := by
  constructor
  · rintro ⟨x,y,ox,oy,lt⟩
    have ⟨_,eq⟩ := even_from_equal hh ox oy lt
    refine ⟨x+1, ?_, eq⟩
    have := ox.1
    by_contra z
    nlinarith [incSq (by omega : 0 ≤ x+1) (by omega : x+1 < 3)]
  · rintro ⟨m,pm,hm⟩
    have par := paritySq m
    have tie : evenV h (m-1) = evenV h (m+1) := by
      rw [even_formula, even_formula, good_loss (by omega : (h-(m-1))%2=0),
        good_loss (by omega : (h-(m+1))%2=0), hm]
      ring
    have best : ∀ z : ℤ, 0 ≤ z → (h-z)%2=0 → loss h (m-1) ≤ loss h z := by
      intro z hz p
      rw [good_loss (by omega : (h-(m-1))%2=0), good_loss p, hm]
      have ne : z ≠ m := by omega
      have d : (m-1)^2-(m^2+1) = -(2*m) := by ring
      rw [d]
      rcases lt_or_gt_of_ne ne with l|l
      · have lt : 2*m ≤ (m^2+1)-z^2 := by nlinarith
        nlinarith [mul_nonneg (by omega : 0 ≤ m^2+1-z^2-2*m)
          (by omega : 0 ≤ m^2+1-z^2+2*m)]
      · have lt : 2*m ≤ z^2-(m^2+1) := by nlinarith
        nlinarith [mul_nonneg (by omega : 0 ≤ z^2-(m^2+1)-2*m)
          (by omega : 0 ≤ z^2-(m^2+1)+2*m)]
    have mx : ∀ y, 0 ≤ y → y ≤ h → evenV h y ≤ evenV h (m-1) := by
      intro y hy _
      have hl : loss h (m-1) ≤ loss h y := by
        by_cases p : (h-y)%2 = 0
        · exact best y hy p
        obtain ⟨z,hz,_,pz,l⟩ := better hh hy p
        exact (best z hz pz).trans l.le
      rw [even_formula, even_formula]
      omega
    exact ⟨m-1,m+1,⟨by omega,by nlinarith,mx⟩,
      ⟨by omega,by nlinarith,fun y hy u => (mx y hy u).trans tie.le⟩, by omega⟩
end Paw
