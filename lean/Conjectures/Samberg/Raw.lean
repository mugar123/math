import Conjectures.Samberg.Grid
/-!
  An edge-by-edge verifier. The start is implicit. Inputs to valid are in
  chronological order. We show exactly the same lengths are attainable
  under this verifier as under the first-discovery model of Grid.lean.
-/
namespace Samberg.Raw

structure State where
  seen : List V
  pos : V
  owed : Bool

def inside (b : Nat) : Nat → V → Bool
  | 0, [] => true
  | k+1, i :: x => decide (i ≤ b) && inside b k x
  | _, _ => false

def up : V → V → Bool
  | i :: x, j :: y => (j == i + 1 && x == y) || (i == j && up x y)
  | _, _ => false

def edge (x y : V) := up x y || up y x

variable {b k i j s d : Nat} {x y z : V} {seen : List V}

theorem inside_iff : inside b k x = true ↔ Box b k x := by
  induction k generalizing x with
  | zero => cases x <;> simp [inside, Box]
  | succ k ih => cases x <;> simp [inside, Box, ih]

theorem up_iff : up x y = true ↔ Up x y := by
  constructor
  · induction x generalizing y with
    | nil => cases y <;> simp [up]
    | cons i x ih =>
      cases y with
      | nil => simp [up]
      | cons j y =>
        simp only [up, Bool.or_eq_true, Bool.and_eq_true, beq_iff_eq]
        rintro (⟨rfl,rfl⟩ | ⟨rfl,h⟩)
        · exact .first _ _
        · exact .later _ (ih h)
  · intro h
    induction h with
    | first i x => simp [up]
    | later i h ih => simp [up, ih]

theorem edge_iff : edge x y = true ↔ Adj x y := by
  simp [edge, up_iff, Adj]

/-- Every input vertex must be a neighbor in the grid. An old arrival
sets a flag that forces the following arrival to be new. -/
def move (b k : Nat) (a : State) (y : V) : Option State :=
  if edge a.pos y && inside b k y then
    if y ∈ a.seen then
      if a.owed then none else some ⟨a.seen, y, true⟩
    else some ⟨y :: a.seen, y, false⟩
  else none

/-- Process a list stored in reverse order, one edge per recursion. -/
def replay (b k : Nat) : List V → Option State
  | [] => some ⟨[List.replicate k 0], List.replicate k 0, false⟩
  | x :: xs => (replay b k xs).bind fun a => move b k a x

def valid (b k : Nat) (xs : List V) : Bool :=
  match replay b k xs.reverse with
  | some a => !a.owed
  | none => false

inductive Linked (b k : Nat) : State → Nat → Prop
  | done {l x s d} : Walk b k l x s d → Linked b k ⟨l,x,false⟩ s
  | pending {l x z s d} : Walk b k l x s d → z ∈ l → Adj x z →
      Linked b k ⟨l,z,true⟩ (s+1)

theorem advance {a c : State} (h : Linked b k a s) (hm : move b k a y = some c) :
    Linked b k c (s+1) := by
  unfold move at hm
  split at hm
  · rename_i ok
    simp only [Bool.and_eq_true] at ok
    obtain ⟨he,hb⟩ := ok
    have e := edge_iff.mp he
    have g := inside_iff.mp hb
    cases h with
    | done w =>
      split at hm
      · rename_i old
        cases hm
        exact .pending w old e
      · rename_i fresh
        cases hm
        exact .done (w.direct e g fresh)
    | pending w hz f =>
      split at hm
      · cases hm
      · rename_i fresh
        cases hm
        exact .done (w.via hz f e g fresh)
  · cases hm

theorem sound {l : List V} {a : State} (h : replay b k l = some a) :
    Linked b k a l.length := by
  induction l generalizing a with
  | nil =>
    simp [replay] at h
    subst a
    exact .done .start
  | cons y l ih =>
    rw [replay] at h
    cases hprev : replay b k l with
    | none => simp [hprev] at h
    | some c =>
      rw [hprev] at h
      exact advance (y:=y) (ih hprev) h

theorem complete (w : Walk b k seen x s d) :
    ∃ l : List V, l.length = s ∧ replay b k l = some ⟨seen,x,false⟩ := by
  induction w with
  | start => exact ⟨[], rfl, rfl⟩
  | @direct seen x y s d _ e g fresh ih =>
    obtain ⟨l,len,h⟩ := ih
    refine ⟨y :: l, by simp [len], ?_⟩
    simp [replay, h, move, edge_iff.mpr e, inside_iff.mpr g, fresh]
  | @via seen x y z s d w hz e f g fresh ih =>
    obtain ⟨l,len,h⟩ := ih
    have gz := (w.inv.bounded z hz).1
    refine ⟨y :: z :: l, by simp [len], ?_⟩
    simp [replay, h, move, edge_iff.mpr e, inside_iff.mpr gz, hz,
      edge_iff.mpr f, inside_iff.mpr g, fresh]

theorem correspondence :
    Attains (b+1) k s ↔ ∃ xs : List V, xs.length = s ∧ valid b k xs = true := by
  constructor
  · rintro ⟨_,l,x,d,w⟩
    change Walk b k l x _ d at w
    obtain ⟨u,n,h⟩ := complete w
    exact ⟨u.reverse, by simp [n], by simp [valid, h]⟩
  · rintro ⟨xs,rfl,h⟩
    unfold valid at h
    cases t : replay b k xs.reverse with
    | none => simp [t] at h
    | some a =>
      rw [t] at h
      have linked := sound t
      rw [List.length_reverse] at linked
      generalize xs.length = len at linked ⊢
      cases linked with
      | done w => exact ⟨Nat.succ_pos _,_,_,_,w⟩
      | pending => contradiction

theorem raw_max (b k : Nat) :
    let t := 2*(b+1)^k - 2 - k*b
    (∃ xs : List V, xs.length = t ∧ valid b k xs = true) ∧
    ∀ xs : List V, valid b k xs = true → xs.length ≤ t := by
  have m := exact_max (b+1) k (Nat.succ_pos _)
  rw [Nat.succ_sub_one] at m
  exact ⟨correspondence.mp m.1,
    fun xs h => m.2 _ (correspondence.mpr ⟨xs,rfl,h⟩)⟩

/-- Certificate from bounds/walk-2-5.txt, excluding the implicit origin. -/
def binaryFive : List V :=
  [[1,0,0,0,0], [0,0,0,0,0], [0,1,0,0,0], [0,0,0,0,0], [0,0,1,0,0], [0,0,0,0,0],
   [0,0,0,1,0], [0,0,0,0,0], [0,0,0,0,1], [0,0,0,1,1], [0,0,0,1,0], [0,0,1,1,0],
   [0,0,1,0,0], [0,0,1,0,1], [0,0,1,0,0], [0,1,1,0,0], [0,1,0,0,0], [0,1,0,1,0],
   [0,1,0,0,0], [0,1,0,0,1], [0,1,0,0,0], [1,1,0,0,0], [1,0,0,0,0], [1,0,1,0,0],
   [1,0,0,0,0], [1,0,0,1,0], [1,0,0,0,0], [1,0,0,0,1], [1,0,0,1,1], [1,0,0,1,0],
   [1,0,1,1,0], [1,0,1,0,0], [1,0,1,0,1], [1,0,1,0,0], [1,1,1,0,0], [1,1,0,0,0],
   [1,1,0,1,0], [1,1,0,0,0], [1,1,0,0,1], [0,1,0,0,1], [0,1,0,1,1], [0,1,0,1,0],
   [0,1,1,1,0], [0,1,1,0,0], [0,1,1,0,1], [0,0,1,0,1], [0,0,1,1,1], [0,1,1,1,1],
   [0,1,0,1,1], [1,1,0,1,1], [1,1,0,1,0], [1,1,1,1,0], [1,1,1,0,0], [1,1,1,0,1],
   [1,0,1,0,1], [1,0,1,1,1], [1,1,1,1,1]]

set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
theorem binaryFiveLegal : valid 1 5 binaryFive = true ∧ binaryFive.length = 57 := by
  decide +kernel

/-- Certificate from bounds/walk-4-3.txt, excluding the implicit origin. -/
def sideFour : List V :=
  [[1,0,0], [0,0,0], [0,1,0], [0,0,0], [0,0,1], [0,0,2],
   [0,0,1], [0,1,1], [0,1,0], [0,2,0], [0,1,0], [1,1,0],
   [1,0,0], [1,0,1], [1,0,0], [2,0,0], [3,0,0], [2,0,0],
   [2,1,0], [2,0,0], [2,0,1], [1,0,1], [1,0,2], [1,0,1],
   [1,1,1], [1,1,0], [1,2,0], [0,2,0], [0,3,0], [0,2,0],
   [0,2,1], [0,1,1], [0,1,2], [0,0,2], [0,0,3], [0,1,3],
   [0,1,2], [0,2,2], [0,2,1], [0,3,1], [0,3,0], [1,3,0],
   [1,2,0], [1,2,1], [1,1,1], [1,1,2], [1,0,2], [1,0,3],
   [1,0,2], [2,0,2], [2,0,1], [2,1,1], [2,1,0], [2,2,0],
   [2,1,0], [3,1,0], [3,0,0], [3,0,1], [3,0,2], [3,0,1],
   [3,1,1], [3,1,0], [3,2,0], [2,2,0], [2,3,0], [2,2,0],
   [2,2,1], [2,1,1], [2,1,2], [2,0,2], [2,0,3], [1,0,3],
   [1,1,3], [1,1,2], [1,2,2], [1,2,1], [1,3,1], [0,3,1],
   [0,3,2], [0,2,2], [0,2,3], [0,3,3], [0,3,2], [1,3,2],
   [1,2,2], [1,2,3], [1,1,3], [2,1,3], [2,1,2], [2,2,2],
   [2,2,1], [2,3,1], [2,3,0], [3,3,0], [3,2,0], [3,2,1],
   [3,1,1], [3,1,2], [3,0,2], [3,0,3], [3,1,3], [3,1,2],
   [3,2,2], [3,2,1], [3,3,1], [2,3,1], [2,3,2], [2,2,2],
   [2,2,3], [1,2,3], [1,3,3], [2,3,3], [2,3,2], [3,3,2],
   [3,2,2], [3,2,3], [3,3,3]]

set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
theorem sideFourLegal : valid 3 3 sideFour = true ∧ sideFour.length = 117 := by
  decide +kernel

/-- Certificate from searcher/walk.txt, excluding the implicit origin. -/
def alternate : List V :=
  [[0,0,0,0,1], [0,0,0,0,0], [0,0,0,1,0], [0,0,0,0,0], [0,0,1,0,0], [0,0,0,0,0],
   [0,1,0,0,0], [0,0,0,0,0], [1,0,0,0,0], [1,0,0,0,1], [0,0,0,0,1], [0,0,0,1,1],
   [0,0,0,0,1], [0,0,1,0,1], [0,0,0,0,1], [0,1,0,0,1], [0,1,0,0,0], [0,1,0,1,0],
   [0,0,0,1,0], [0,0,1,1,0], [0,0,1,0,0], [0,1,1,0,0], [0,0,1,0,0], [1,0,1,0,0],
   [1,0,0,0,0], [1,0,0,1,0], [1,0,0,0,0], [1,1,0,0,0], [1,1,0,0,1], [0,1,0,0,1],
   [0,1,0,1,1], [0,1,0,0,1], [0,1,1,0,1], [0,0,1,0,1], [0,0,1,1,1], [0,0,1,1,0],
   [0,1,1,1,0], [0,1,0,1,0], [1,1,0,1,0], [1,0,0,1,0], [1,0,0,1,1], [1,0,0,0,1],
   [1,0,1,0,1], [1,0,1,0,0], [1,0,1,1,0], [1,0,1,0,0], [1,1,1,0,0], [1,1,1,0,1],
   [0,1,1,0,1], [0,1,1,1,1], [0,0,1,1,1], [1,0,1,1,1], [1,0,0,1,1], [1,1,0,1,1],
   [1,1,0,1,0], [1,1,1,1,0], [1,1,1,1,1]]

set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
theorem alternateLegal : valid 1 5 alternate = true ∧ alternate.length = 57 := by
  decide +kernel

#print axioms raw_max
#print axioms binaryFiveLegal
#print axioms sideFourLegal
#print axioms alternateLegal

end Samberg.Raw
