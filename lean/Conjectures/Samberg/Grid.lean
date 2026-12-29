import Std
/-!
  Exact maximum length for the walk of OEIS A387494.
  A side has b + 1 cells. Dimension k and all coordinates are natural numbers.
  This file uses only Lean's standard library.
-/
namespace Samberg
abbrev V := List Nat

def Box (b : Nat) : Nat → V → Prop
  | 0, [] => True
  | k+1, i :: x => i ≤ b ∧ Box b k x
  | _, _ => False

inductive Up : V → V → Prop
  | first (i : Nat) (x : V) : Up (i :: x) ((i+1) :: x)
  | later (i : Nat) {x y : V} : Up x y → Up (i :: x) (i :: y)

def Adj (x y : V) := Up x y ∨ Up y x
def Layer (b k r : Nat) (x : V) := Box b k x ∧ x.sum = r

variable {b k r i j : Nat} {x y z : V}

theorem Up.rank (u : Up x y) : y.sum = x.sum + 1 := by
  induction u <;> simp only [List.sum_cons] <;> omega

theorem Adj.rank (u : Adj x y) : y.sum = x.sum + 1 ∨ x.sum = y.sum + 1 :=
  u.imp Up.rank Up.rank

theorem Box.cap (h : Box b k x) : x.sum ≤ k*b := by
  induction k generalizing x with
  | zero => cases x <;> simp_all [Box]
  | succ k ih =>
    cases x with
    | nil => cases h
    | cons i x =>
      obtain ⟨hi,hx⟩ := h
      have := ih hx
      rw [List.sum_cons, Nat.succ_mul]
      omega

theorem Box.bottom (h : Box b k x) (s : x.sum = 0) : x = List.replicate k 0 := by
  induction k generalizing x with
  | zero => cases x <;> simp_all [Box]
  | succ k ih =>
    cases x with
    | nil => cases h
    | cons i x =>
      rw [List.sum_cons] at s
      rw [List.replicate_succ, ih h.2 (by omega), show i = 0 by omega]

theorem Box.top (h : Box b k x) (s : x.sum = k*b) : x = List.replicate k b := by
  induction k generalizing x with
  | zero => cases x <;> simp_all [Box]
  | succ k ih =>
    cases x with
    | nil => cases h
    | cons i x =>
      obtain ⟨hi,hx⟩ := h
      have := hx.cap
      rw [List.sum_cons, Nat.succ_mul] at s
      rw [List.replicate_succ, ih hx (by omega), show i = b by omega]

theorem Up.down (u : Up x y) (h : Box b k y) : Box b k x := by
  induction u generalizing k with
  | first i x =>
    cases k with
    | zero => cases h
    | succ k => exact ⟨Nat.le_of_succ_le h.1, h.2⟩
  | later i u ih =>
    cases k with
    | zero => cases h
    | succ k => exact ⟨h.1, ih h.2⟩

/-- All grid vertices, once each. -/
def vertices (b : Nat) : Nat → List V
  | 0 => [[]]
  | k+1 => (List.range (b+1)).flatMap fun i => (vertices b k).map (i :: ·)

theorem mem_vertices : x ∈ vertices b k ↔ Box b k x := by
  induction k generalizing x with
  | zero => cases x <;> simp [vertices, Box]
  | succ k ih =>
    cases x <;> simp [vertices, List.mem_flatMap, Box, ih, Nat.lt_succ_iff]

theorem size_vertices : (vertices b k).length = (b+1)^k := by
  induction k with
  | zero => simp [vertices]
  | succ k ih =>
    simp [vertices, List.length_flatMap, ih, List.map_const',
      List.sum_replicate_nat, Nat.pow_succ']

theorem nodup_vertices : (vertices b k).Nodup := by
  induction k with
  | zero => simp [vertices]
  | succ k ih =>
    rw [vertices]
    suffices ∀ l : List Nat, l.Nodup →
        (l.flatMap fun i => (vertices b k).map (i :: ·)).Nodup from
      this _ List.nodup_range
    intro l
    induction l with
    | nil => simp
    | cons i l step =>
      intro h
      obtain ⟨hn,hl⟩ := List.nodup_cons.mp h
      rw [List.flatMap_cons, List.nodup_append]
      refine ⟨?_, step hl, ?_⟩
      · unfold List.Nodup
        rw [List.pairwise_map]
        exact List.Pairwise.imp (fun ne eq => ne (List.cons.inj eq).2) ih
      · intro a ha c hc eq
        obtain ⟨p,_,rfl⟩ := List.mem_map.mp ha
        obtain ⟨j,hj,hc⟩ := List.mem_flatMap.mp hc
        obtain ⟨q,_,rfl⟩ := List.mem_map.mp hc
        exact hn ((List.cons.inj eq).1.symm ▸ hj)

/-- Walk b k seen last steps direct. The list stores all discoveries in reverse.
A legal walk ends at a fresh vertex. Factor it at its fresh vertices. Each block
is exactly one edge or two edges with an already discovered middle vertex. -/
inductive Walk (b k : Nat) : List V → V → Nat → Nat → Prop
  | start : Walk b k [List.replicate k 0] (List.replicate k 0) 0 0
  | direct {seen x y s d} : Walk b k seen x s d → Adj x y → Box b k y → y ∉ seen →
      Walk b k (y :: seen) y (s+1) (d+1)
  | via {seen x y z s d} : Walk b k seen x s d → z ∈ seen → Adj x z → Adj z y →
      Box b k y → y ∉ seen → Walk b k (y :: seen) y (s+2) d

variable {seen : List V} {s d : Nat}

theorem zero_box : Box b k (List.replicate k 0) := by
  induction k with
  | zero => trivial
  | succ k ih => rw [List.replicate_succ]; exact ⟨Nat.zero_le _, ih⟩

structure Invariant (b k : Nat) (seen : List V) (x : V) (s d : Nat) : Prop where
  balance : s + 2 + d = 2 * seen.length
  nodup : seen.Nodup
  last : x ∈ seen
  parity : x.sum % 2 = d % 2
  bounded : ∀ v ∈ seen, Box b k v ∧ v.sum ≤ d

theorem Walk.inv (w : Walk b k seen x s d) : Invariant b k seen x s d := by
  induction w with
  | start =>
    refine ⟨rfl, by simp, by simp, by simp [List.sum_replicate_nat], ?_⟩
    intro v hv
    have := List.mem_singleton.mp hv
    subst v
    exact ⟨zero_box, by simp [List.sum_replicate_nat]⟩
  | @direct seen x y s d _ edge hy fresh ih =>
    have h := (ih.bounded x ih.last).2
    have p := ih.parity
    have t := edge.rank
    refine ⟨by have := ih.balance; rw [List.length_cons]; omega,
      List.nodup_cons.mpr ⟨fresh, ih.nodup⟩, .head _, by omega, ?_⟩
    intro v hv
    rcases List.mem_cons.mp hv with rfl | hv
    · exact ⟨hy, by omega⟩
    · exact ⟨(ih.bounded v hv).1, Nat.le_succ_of_le (ih.bounded v hv).2⟩
  | @via seen x y z s d _ hz e f hy fresh ih =>
    have p := ih.parity
    have h := (ih.bounded z hz).2
    have he := e.rank
    have hf := f.rank
    have less : z.sum < d := by omega
    refine ⟨by have := ih.balance; rw [List.length_cons]; omega,
      List.nodup_cons.mpr ⟨fresh, ih.nodup⟩, .head _, by omega, ?_⟩
    intro v hv
    rcases List.mem_cons.mp hv with rfl | hv
    · exact ⟨hy, by omega⟩
    · exact ih.bounded v hv

/-- A transfer from x to y can be routed through a common lower neighbor. -/
def Link (x y : V) := ∃ z, Up z x ∧ Up z y

/-- A nonempty path listing exactly the vertices satisfying P, without duplicates.
Its endpoints are explicit. A join concatenates two disjoint paths. -/
inductive Path : (V → Prop) → V → V → Prop
  | point (x : V) : Path (fun v => v = x) x x
  | join {P Q : V → Prop} {a c e f : V} :
      Path P a c → Path Q e f → Link c e → (∀ v, P v → Q v → False) →
      Path (fun v => P v ∨ Q v) a f

variable {P Q : V → Prop}

theorem Path.change (p : Path P x y) (h : ∀ v, P v ↔ Q v) : Path Q x y :=
  (funext fun v => propext (h v)) ▸ p

theorem Path.ends (p : Path P x y) : P x ∧ P y := by
  induction p with
  | point => exact ⟨rfl,rfl⟩
  | join _ _ _ _ ih jh => exact ⟨.inl ih.1, .inr jh.2⟩

theorem Path.rev (p : Path P x y) : Path P y x := by
  induction p with
  | point x => exact .point x
  | join _ _ edge dis ih jh =>
    obtain ⟨z,u,v⟩ := edge
    exact (jh.join ih ⟨z,v,u⟩ (fun w h g => dis w g h)).change (fun _ => or_comm)

def Slice (i : Nat) (P : V → Prop) : V → Prop
  | [] => False
  | j :: t => j = i ∧ P t

theorem Path.lift (p : Path P x y) (i : Nat) :
    Path (Slice i P) (i :: x) (i :: y) := by
  induction p with
  | point x =>
    apply (Path.point (i :: x)).change
    intro w
    cases w <;> simp [Slice]
  | join _ _ edge dis ih jh =>
    obtain ⟨z,u,v⟩ := edge
    apply (ih.join jh ⟨i :: z, .later i u, .later i v⟩ ?_).change
    · intro w
      cases w <;> simp [Slice, and_or_left]
    · intro w h g
      cases w with
      | nil => cases h
      | cons j w => exact dis w h.2 g.2

def orient (i : Nat) (x y : V) := if i % 2 = 0 then x else y

theorem Path.flip (p : Path P x y) (i : Nat) :
    Path P (orient i x y) (orient i y x) := by
  unfold orient
  split
  · exact p
  · exact p.rev

theorem orient_next (i : Nat) (x y : V) :
    orient (i+1) x y = orient i y x := by
  unfold orient
  split <;> split <;> first | rfl | omega

theorem orient_up (i : Nat) {a c e f : V} (u : Up a e) (v : Up c f) :
    Up (orient i a c) (orient i e f) := by
  unfold orient
  split <;> assumption

/-- Endpoints of the paths in consecutive ranks rise one step on each side. -/
structure Family (b k : Nat) (F G : Nat → V) : Prop where
  path : ∀ r, r ≤ k*b → Path (Layer b k r) (F r) (G r)
  left : ∀ r, r < k*b → Up (F r) (F (r+1))
  right : ∀ r, r < k*b → Up (G r) (G (r+1))

variable {F G : Nat → V}

/-- Part of a layer with first coordinate in [i,j]. -/
def Band (b k r i j : Nat) : V → Prop
  | [] => False
  | c :: v => i ≤ c ∧ c ≤ j ∧ Layer b k (r-c) v

def enter (F G : Nat → V) (r i : Nat) := i :: orient i (F (r-i)) (G (r-i))
def leave (F G : Nat → V) (r i : Nat) := i :: orient i (G (r-i)) (F (r-i))

theorem Family.band (h : Family b k F G) (r i j : Nat)
    (lo : r - k*b ≤ i) (hi : j ≤ min b r) (ij : i ≤ j) :
    Path (Band b k r i j) (enter F G r i) (leave F G r j) := by
  induction ij with
  | refl =>
    apply (((h.path (r-i) (by omega)).flip i).lift i).change
    intro w
    cases w <;> simp [Slice, Band] <;> grind
  | @step j ij ih =>
    change i ≤ j at ij
    have prev := ih (by omega)
    have last := ((h.path (r-(j+1)) (by omega)).flip (j+1)).lift (j+1)
    have link : Link (leave F G r j) (enter F G r (j+1)) := by
      unfold enter leave
      rw [orient_next]
      have ht : r-(j+1) < k*b := by omega
      refine ⟨j :: orient j (G (r-(j+1))) (F (r-(j+1))), .later _ ?_, .first _ _⟩
      have u := orient_up j (h.right _ ht) (h.left _ ht)
      rwa [show r-(j+1)+1 = r-j by omega] at u
    apply (prev.join last link ?_).change
    · intro w
      cases w <;> simp [Slice, Band] <;> grind
    · intro w p q
      cases w <;> simp [Slice, Band] at * <;> omega

theorem Family.full (h : Family b k F G) (r : Nat) (hr : r ≤ (k+1)*b) :
    Path (Layer b (k+1) r) (enter F G r (r-k*b)) (leave F G r (min b r)) := by
  rw [Nat.succ_mul] at hr
  apply (h.band r (r-k*b) (min b r) (by omega) (by omega) (by omega)).change
  intro w
  cases w with
  | nil => simp [Band, Layer, Box]
  | cons c v =>
    simp only [Band, Layer, Box, List.sum_cons]
    constructor
    · rintro ⟨h₁,h₂,hv,hs⟩
      exact ⟨⟨by omega,hv⟩,by omega⟩
    · rintro ⟨⟨hc,hv⟩,hs⟩
      have := hv.cap
      exact ⟨by omega,by omega,hv,by omega⟩

theorem Family.leftStep (h : Family b k F G) (r : Nat) (_hr : r < (k+1)*b) :
    Up (enter F G r (r-k*b)) (enter F G (r+1) (r+1-k*b)) := by
  by_cases lt : r < k*b
  · unfold enter
    rw [show r-k*b = 0 by omega, show r+1-k*b = 0 by omega]
    exact .later 0 (h.left r lt)
  · have top := (h.path (k*b) (by omega)).ends
    have a := top.1.1.top top.1.2
    have c := top.2.1.top top.2.2
    unfold enter
    rw [show r-(r-k*b) = k*b by omega, show r+1-(r+1-k*b) = k*b by omega, a, c,
        show r+1-k*b = r-k*b+1 by omega]
    simp only [orient, ite_self]
    exact .first _ _

theorem Family.rightStep (h : Family b k F G) (r : Nat) (hr : r < (k+1)*b) :
    Up (leave F G r (min b r)) (leave F G (r+1) (min b (r+1))) := by
  rw [Nat.succ_mul] at hr
  by_cases lt : r < b
  · have bot := (h.path 0 (by omega)).ends
    have a := bot.1.1.bottom bot.1.2
    have c := bot.2.1.bottom bot.2.2
    unfold leave
    rw [show min b r = r by omega, show min b (r+1) = r+1 by omega,
        Nat.sub_self, Nat.sub_self, a, c]
    simp only [orient, ite_self]
    exact .first _ _
  · unfold leave
    rw [show min b r = b by omega, show min b (r+1) = b by omega,
        show r+1-b = r-b+1 by omega]
    exact .later _ (orient_up _ (h.right (r-b) (by omega)) (h.left (r-b) (by omega)))

theorem family (b k : Nat) : ∃ F G, Family b k F G := by
  induction k with
  | zero =>
    refine ⟨fun _ => [], fun _ => [], ?_, ?_, ?_⟩
    · intro r hr
      have : r = 0 := by simpa using hr
      subst r
      apply (Path.point []).change
      intro v
      cases v <;> simp [Layer, Box]
    · simp
    · simp
  | succ k ih =>
    obtain ⟨F,G,h⟩ := ih
    exact ⟨fun r => enter F G r (r-k*b), fun r => leave F G r (min b r),
      h.full, h.leftStep, h.rightStep⟩

/-- Follow a path in one layer, after entering at its first vertex x.
The direct-transition counter stays fixed throughout the layer. -/
theorem Path.follow (p : Path P x y)
    (level : ∀ v, P v → Layer b k r v)
    (w : Walk b k seen x s d)
    (prior : ∀ v, Box b k v → v.sum < r → v ∈ seen)
    (fresh : ∀ v, P v → v ∈ seen → v = x) :
    ∃ seen' s', Walk b k seen' y s' d ∧
      ∀ v, v ∈ seen' ↔ v ∈ seen ∨ P v := by
  induction p generalizing seen s with
  | point x =>
    refine ⟨seen,s,w,?_⟩
    intro v
    exact ⟨.inl, fun h => h.elim id (fun e => e.symm ▸ w.inv.last)⟩
  | @join P Q a c e f p q link dis ih jh =>
    have lp : ∀ v, P v → Layer b k r v := fun v h => level v (.inl h)
    have lq : ∀ v, Q v → Layer b k r v := fun v h => level v (.inr h)
    obtain ⟨mid,t,wm,hm⟩ :=
      ih lp w prior (fun v h => fresh v (.inl h))
    have noQ : ∀ v, Q v → v ∉ mid := by
      intro v hv h
      rcases (hm v).mp h with old | used
      · have va := fresh v (.inr hv) old
        exact dis v (va.symm ▸ p.ends.1) hv
      · exact dis v used hv
    obtain ⟨z,u,v⟩ := link
    have hc := lp c p.ends.2
    have he := lq e q.ends.1
    have hz : z ∈ mid := by
      have := u.rank
      have := hc.2
      exact (hm z).mpr (.inl (prior z (u.down hc.1) (by omega)))
    have we := wm.via hz (.inr u) (.inl v) he.1 (noQ e q.ends.1)
    have old' : ∀ v, Box b k v → v.sum < r → v ∈ e :: mid :=
      fun v hv hvr => List.mem_cons.mpr (.inr ((hm v).mpr (.inl (prior v hv hvr))))
    have new' : ∀ v, Q v → v ∈ e :: mid → v = e := by
      intro v hv h
      exact (List.mem_cons.mp h).resolve_right (noQ v hv)
    obtain ⟨dest,t',wf,hf⟩ := jh lq we old' new'
    refine ⟨dest,t',wf,?_⟩
    intro v
    rw [hf, List.mem_cons, hm]
    have qe := q.ends.1
    grind

theorem Family.walk (h : Family b k F G) (r : Nat) (hr : r ≤ k*b) :
    ∃ seen s, Walk b k seen (orient r (G r) (F r)) s r ∧
      ∀ v, v ∈ seen ↔ Box b k v ∧ v.sum ≤ r := by
  induction r with
  | zero =>
    have p := (h.path 0 hr).flip 0
    have eq := p.ends.2.1.bottom p.ends.2.2
    rw [eq]
    refine ⟨_,_,.start,?_⟩
    intro v
    rw [List.mem_singleton]
    constructor
    · rintro rfl
      exact ⟨zero_box, by simp [List.sum_replicate_nat]⟩
    · exact fun ⟨hv,hs⟩ => hv.bottom (by omega)
  | succ r ih =>
    obtain ⟨seen,s,w,mem⟩ := ih (by omega)
    have p := (h.path (r+1) hr).flip (r+1)
    have step : Up (orient r (G r) (F r)) (orient (r+1) (F (r+1)) (G (r+1))) := by
      rw [orient_next]
      exact orient_up r (h.right r hr) (h.left r hr)
    let e := orient (r+1) (F (r+1)) (G (r+1))
    have eprop : Layer b k (r+1) e := p.ends.1
    have he := eprop.2
    have fresh : e ∉ seen := fun h => by have := ((mem e).mp h).2; omega
    have w' := w.direct (.inl step) eprop.1 fresh
    have prior : ∀ v : V, Box b k v → v.sum < r+1 → v ∈ e :: seen :=
      fun v hv hs => List.mem_cons.mpr (.inr ((mem v).mpr ⟨hv, by omega⟩))
    have clean : ∀ v, Layer b k (r+1) v → v ∈ e :: seen → v = e := by
      intro v hv h
      rw [List.mem_cons, mem] at h
      have := hv.2
      exact h.resolve_right (by intro hh; omega)
    obtain ⟨dest,t,wt,ht⟩ := p.follow (fun _ hv => hv) w' prior clean
    refine ⟨dest,t,wt,?_⟩
    intro v
    rw [ht, List.mem_cons, mem]
    have := eprop.1
    unfold Layer
    change (v = e ∨ _) ∨ _ ↔ _
    grind

/-- Reserve one missing vertex for every rank still above d. -/
theorem count_cap (h : Family b k F G)
    (nd : seen.Nodup) (bound : ∀ v ∈ seen, Box b k v ∧ v.sum ≤ d) :
    seen.length + (k*b-d) ≤ (b+1)^k := by
  suffices ∀ m : Nat, k*b-d = m → seen.length + m ≤ (b+1)^k by
    exact this _ rfl
  intro m
  induction m generalizing seen d with
  | zero =>
    intro _
    have sub : seen ⊆ vertices b k := fun {_} hv => mem_vertices.mpr (bound _ hv).1
    simpa [size_vertices] using nd.length_le_of_subset sub
  | succ m ih =>
    intro hm
    have q := (h.path (d+1) (by omega)).ends.1
    have eq := q.2
    have fresh : F (d+1) ∉ seen := by
      intro hx
      have := (bound _ hx).2
      omega
    have nb : ∀ v ∈ F (d+1) :: seen, Box b k v ∧ v.sum ≤ d+1 := by
      intro v hv
      rcases List.mem_cons.mp hv with rfl | hv
      · exact ⟨q.1,by omega⟩
      · exact ⟨(bound v hv).1, Nat.le_succ_of_le (bound v hv).2⟩
    have := ih (List.nodup_cons.mpr ⟨fresh,nd⟩) nb (by omega)
    rw [List.length_cons] at this
    omega

theorem upper (w : Walk b k seen x s d) : s + 2 + k*b ≤ 2*(b+1)^k := by
  obtain ⟨F,G,h⟩ := family b k
  have bal := w.inv.balance
  have cap := count_cap h w.inv.nodup w.inv.bounded
  omega

/-- An attainable number of steps for a grid with side n and dimension k. -/
def Attains (n k t : Nat) : Prop :=
  0 < n ∧ ∃ seen x d, Walk (n-1) k seen x t d

def Maximum (n k t : Nat) : Prop :=
  Attains n k t ∧ ∀ s, Attains n k s → s ≤ t

/-- Exact optimum, including single-cell grids. -/
theorem exact_max (n k : Nat) (hn : 0 < n) :
    Maximum n k (2*n^k - 2 - k*(n-1)) := by
  cases n with
  | zero => omega
  | succ b =>
    simp only [Nat.succ_sub_one]
    obtain ⟨F,G,h⟩ := family b k
    obtain ⟨seen,s,w,mem⟩ := h.walk (k*b) (by omega)
    have sub : vertices b k ⊆ seen := by
      intro v hv
      have inside := mem_vertices.mp hv
      exact (mem v).mpr ⟨inside,inside.cap⟩
    have size := nodup_vertices.length_le_of_subset sub
    rw [size_vertices] at size
    have u := upper w
    have bal := w.inv.balance
    have eq : 2*(b+1)^k - 2 - k*b = s := by omega
    rw [eq]
    refine ⟨⟨hn,_,_,_,w⟩, ?_⟩
    rintro t ⟨_,l,x,d,p⟩
    have := upper p
    simp only [Nat.succ_sub_one] at this
    omega

/-- Samberg's proposed expression, restricted to positive k as in the prompt. -/
def proposed (n k : Nat) :=
  if n > 1 then 2*n^k + k/n - k*n - (if k = 1 then 1 else 0)
    - (if n = 2 ∧ k = 2 then 1 else 0) else 0

theorem binary_example : Maximum 2 5 57 ∧ proposed 2 5 = 56 :=
  ⟨exact_max 2 5 (by decide), by decide⟩

theorem three_example : Maximum 4 3 117 ∧ proposed 4 3 = 116 :=
  ⟨exact_max 4 3 (by decide), by decide⟩

theorem refutation : ¬ (∀ n k : Nat, 0 < n → 0 < k → Maximum n k (proposed n k)) := by
  intro h
  have a := (h 2 5 (by decide) (by decide)).2 57 binary_example.1.1
  rw [binary_example.2] at a
  omega

theorem three_refutation :
    ¬ (∀ n : Nat, 1 < n → Maximum n 3 (2*n^3 + 3/n - 3*n)) := by
  intro h
  have a := (h 4 (by decide)).2 117 three_example.1.1
  exact (by decide : ¬ (117 ≤ 2*4^3 + 3/4 - 3*4)) a

#print axioms exact_max
#print axioms refutation
#print axioms three_refutation
end Samberg
