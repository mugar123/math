import Conjectures.Paw.PawFamily

namespace Paw

/-- The four parts are (a,s−a,c,n−s−c), smaller component first. -/
structure Parts where
  s : ℤ
  a : ℤ
  c : ℤ

def adm (n : ℤ) (p : Parts) : Prop :=
  0 ≤ p.s ∧ p.s ≤ n/2 ∧ 0 ≤ p.a ∧ 2*p.a ≤ p.s ∧ 0 ≤ p.c ∧ 2*p.c ≤ n-p.s

def balanced (n s : ℤ) : Parts := ⟨s,s/2,(n-s)/2⟩

def contribution (s a : ℤ) := 4*a*(s-a)*(s-2)

/-- Eight times the family count, with no balance assumption. -/
def count (n : ℤ) (p : Parts) : ℤ :=
  contribution p.s p.a * (n-p.s) + contribution (n-p.s) p.c * p.s

def wins (n : ℤ) (p : Parts) : Prop :=
  adm n p ∧ ∀ q, adm n q → count n q ≤ count n p

def FamilyTies (n : ℤ) : Prop := ∃ p q : Parts, wins n p ∧ wins n q ∧ p ≠ q

lemma bal_count (s : ℤ) : 4*(s/2)*(s-s/2) = s^2-s%2 := by
  have a : (s-2*(s/2))^2 = s%2 := by
    rcases (show s%2 = 0 ∨ s%2 = 1 by omega) with e|e
    · rw [show s-2*(s/2) = 0 by omega, e]; rfl
    · rw [show s-2*(s/2) = 1 by omega, e]; rfl
  linarith only [a]

lemma bal_score (n s : ℤ) : count n (balanced n s) = splitV n s := by
  unfold count balanced splitV score contribution
  dsimp only
  rw [bal_count, bal_count]

lemma bal_adm {n s : ℤ} (l : 0 ≤ s) (u : s ≤ n/2) : adm n (balanced n s) := by
  unfold adm balanced
  dsimp only
  omega

lemma bal_prod {a s : ℤ} (l : 0 ≤ a) (u : 2*a ≤ s) :
    contribution s a ≤ contribution s (s/2) ∧
      (3 ≤ s → contribution s a = contribution s (s/2) → a = s/2) := by
  by_cases e : a = s/2
  · rw [e]; exact ⟨le_rfl, fun _ _ => rfl⟩
  have b : 2 ≤ s := by omega
  have p : 0 < 4*(s/2)*(s-s/2)-4*a*(s-a) := by
    have r := mul_pos (show 0 < s/2-a by omega) (show 0 < s-s/2-a by omega)
    linarith only [r]
  unfold contribution
  exact ⟨mul_le_mul_of_nonneg_right (by omega) (by omega), fun h h' =>
    False.elim ((mul_lt_mul_of_pos_right (by omega : 4*a*(s-a) < 4*(s/2)*(s-s/2))
      (by omega : 0 < s-2)).ne h')⟩

lemma bal_bound {n : ℤ} {p : Parts} (o : adm n p) :
    count n p ≤ splitV n p.s ∧
      (3 ≤ p.s → count n p = splitV n p.s → p = balanced n p.s) := by
  obtain ⟨s,a,c⟩ := p
  unfold adm at o
  dsimp only at *
  rw [← bal_score]
  unfold count balanced
  dsimp only
  obtain ⟨pl,pu,al,au,cl,cu⟩ := o
  obtain ⟨ap,ae⟩ := bal_prod al au
  obtain ⟨cp,ce⟩ := bal_prod cl cu
  have wa := mul_le_mul_of_nonneg_right ap (by omega : 0 ≤ n-s)
  have wc := mul_le_mul_of_nonneg_right cp pl
  refine ⟨add_le_add wa wc, fun h eq => ?_⟩
  have aa := ae h (mul_right_cancel₀ (by omega : n-s ≠ 0) (by omega))
  have cc := ce (by omega) (mul_right_cancel₀ (by omega : s ≠ 0) (by omega))
  rw [aa,cc]

theorem wins_iff {n : ℤ} (hn : 10 < n) (p : Parts) :
    wins n p ↔ Opt (splitV n) (n/2) p.s ∧ p = balanced n p.s := by
  constructor
  · rintro ⟨h, mx⟩
    obtain ⟨b,e⟩ := bal_bound h
    have m : Opt (splitV n) (n/2) p.s := by
      refine ⟨h.1, h.2.1, fun y hy uy => ?_⟩
      rw [← bal_score]
      exact (mx _ (bal_adm hy uy)).trans b
    refine ⟨m, e (interior hn m) (le_antisymm b ?_)⟩
    rw [← bal_score]
    exact mx _ (bal_adm h.1 h.2.1)
  · rintro ⟨h,e⟩
    rw [e]
    refine ⟨bal_adm h.1 h.2.1, fun q hq => ?_⟩
    rw [bal_score]
    exact (bal_bound hq).1.trans (h.2.2 _ hq.1 hq.2.1)

theorem family_iff {n : ℤ} (hn : 10 < n) :
    FamilyTies n ↔ predicted n := by
  rw [← split_tie hn]
  constructor
  · rintro ⟨p,q,hp,hq,ne⟩
    obtain ⟨op,ep⟩ := (wins_iff hn _).mp hp
    obtain ⟨oq,eq⟩ := (wins_iff hn _).mp hq
    rcases lt_trichotomy p.s q.s with lt|same|gt
    · exact ⟨_,_,op,oq,lt⟩
    · exact False.elim (ne (ep.trans ((congrArg (balanced n) same).trans eq.symm)))
    · exact ⟨_,_,oq,op,gt⟩
  · rintro ⟨x,y,a,b,c⟩
    refine ⟨balanced n x, balanced n y, (wins_iff hn _).mpr ⟨a,rfl⟩,
      (wins_iff hn _).mpr ⟨b,rfl⟩, fun e => ?_⟩
    exact c.ne (congrArg Parts.s e)
end Paw
