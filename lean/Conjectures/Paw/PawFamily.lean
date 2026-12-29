import Conjectures.Paw.PawEven
namespace Paw

def splitV (n s : ℤ) := score s (n-s)
def multiple (n : ℤ) : Prop := Two (splitV n) (n/2)

lemma reflect_opt (f : ℤ → ℤ) {h x : ℤ} :
    Opt f h x ↔ Opt (fun y => f (h-y)) h (h-x) := by
  constructor
  · rintro ⟨l,u,m⟩
    refine ⟨by omega, by omega, fun z hz uz => ?_⟩
    change f (h-z) ≤ f (h-(h-x))
    rw [show h-(h-x)=x by omega]
    exact m _ (by omega) (by omega)
  · rintro ⟨l,u,m⟩
    refine ⟨by omega, by omega, fun z hz uz => ?_⟩
    have mm := m (h-z) (by omega) (by omega)
    change f (h-(h-z)) ≤ f (h-(h-x)) at mm
    rwa [show h-(h-z)=z by omega,show h-(h-x)=x by omega] at mm

lemma reflect_two (f : ℤ → ℤ) (h : ℤ) :
    Two f h ↔ Two (fun y => f (h-y)) h := by
  constructor
  · rintro ⟨x,y,a,b,c⟩
    exact ⟨h-y,h-x,(reflect_opt _).mp b,(reflect_opt _).mp a,by omega⟩
  · rintro ⟨x,y,a,b,c⟩
    have t : ∀ z, Opt (fun y => f (h-y)) h z → Opt f h (h-z) := by
      intro z p
      apply (reflect_opt _).mpr
      rwa [show h-(h-z)=z by omega]
    exact ⟨h-y,h-x,t y b,t x a,by omega⟩

lemma odd_change {n h : ℤ} (e : n = 2*h+1) :
    (fun y => splitV n (h-y)) = oddV h := by
  funext y
  unfold splitV oddV
  rw [show n-(h-y) = h+y+1 by omega]

lemma even_change {n h : ℤ} (e : n = 2*h) :
    (fun y => splitV n (h-y)) = evenV h := by
  funext y
  unfold splitV evenV
  rw [show n-(h-y) = h+y by omega]

def predicted (n : ℤ) : Prop :=
  ∃ m : ℤ, 3 ≤ m ∧ (n = 2*m^2-1 ∨ n = 2*m^2+1 ∨ n = 2*m^2+2)

theorem split_tie {n : ℤ} (hn : 10 < n) : multiple n ↔ predicted n := by
  unfold multiple predicted
  rw [reflect_two]
  rcases (show n=2*(n/2)+1 ∨ n=2*(n/2) by omega) with e|e
  · rw [odd_change e, odd_tie (by omega)]
    exact exists_congr fun m => by omega
  · rw [even_change e, even_tie (by omega)]
    exact exists_congr fun m => by omega

lemma interior {n s : ℤ} (hn : 10 < n) (o : Opt (splitV n) (n/2) s) : 3 ≤ s := by
  by_contra! sm
  have h := (reflect_opt _).mp o
  have lo := o.1
  rcases (show n=2*(n/2)+1 ∨ n=2*(n/2) by omega) with e|e
  · rw [odd_change e] at h
    have big : n/2+1 < (n/2-s)^2 := by
      have := show 3 ≤ n/2-s by omega
      nlinarith [show 0 ≤ (n/2-s-3)*(n/2-s+2) from mul_nonneg (by omega) (by omega)]
    exact (odd_down (by omega) big).not_ge (h.2.2 _ (by omega) (by omega))
  · rw [even_change e] at h
    have p := good_max (by omega) h
    let x := n/2-s
    have hh : n/2 ≤ x+2 := by unfold x; omega
    have hx : 4 ≤ x := by unfold x; omega
    have q : (n/2-(x-2))%2 = 0 := by unfold x; omega
    have cmp : evenV (n/2) (x-2) ≤ evenV (n/2) x :=
      h.2.2 _ (by omega) (by omega)
    rw [even_formula, even_formula, good_loss q, good_loss p] at cmp
    have lt := mul_pos (show 0 < x^2-(x-2)^2 by nlinarith)
      (show 0 < x^2+(x-2)^2-2*(n/2) by nlinarith)
    unfold x at *
    linarith only [cmp,lt]
end Paw
