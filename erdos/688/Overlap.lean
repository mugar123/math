import Std

/-! Una condición necesaria para cubrir un intervalo.
    El argumento combinatorio vale para cualquier familia de conjuntos. -/
namespace Erdos688

/-- Pares ordenados de clases distintas que inciden en el mismo punto. -/
def pairs (d : Nat) : Nat := d * (d - 1)

/-- Parte del recuento de pares que excede K veces el solapamiento local.
    La resta de naturales se trunca en cero. -/
def excess (K d : Nat) : Nat := (d - K) * (d - 1)

theorem local_bound (K d t : Nat) (hsub : d ≤ t) (hcover : 1 ≤ t) :
    pairs d + K ≤ K * t + excess K d := by
  have h := Nat.mul_le_mul_left K (show d - 1 ≤ t - 1 by omega)
  have he : K * (t - 1) + K = K * t := by
    rw [← Nat.mul_succ, show (t - 1).succ = t by omega]
  unfold pairs excess
  rcases Nat.le_total d K with hd | hd
  · have := Nat.mul_le_mul_right (d - 1) hd
    omega
  · have he' : (d - K) * (d - 1) + K * (d - 1) = d * (d - 1) := by
      rw [← Nat.add_mul, Nat.sub_add_cancel hd]
    omega

/-- d cuenta las incidencias de la subfamilia y t las de la familia completa. -/
theorem cover_bound (K : Nat) (xs : List Nat) (d t : Nat → Nat)
    (hsub : ∀ m ∈ xs, d m ≤ t m) (hcover : ∀ m ∈ xs, 1 ≤ t m) :
    (xs.map (fun m => pairs (d m))).sum + K * xs.length ≤
      K * (xs.map t).sum + (xs.map (fun m => excess K (d m))).sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    simp only [List.mem_cons, forall_eq_or_imp] at hsub hcover
    have ha := local_bound K (d x) (t x) hsub.1 hcover.1
    have hb := ih hsub.2 hcover.2
    simp only [List.map_cons, List.sum_cons, List.length_cons, Nat.mul_succ, Nat.mul_add]
    omega

/-- Si se rebasa la cota, existe un punto sin cubrir. -/
theorem exists_hole (K : Nat) (xs : List Nat) (d t : Nat → Nat)
    (hsub : ∀ m ∈ xs, d m ≤ t m)
    (hgap : K * (xs.map t).sum + (xs.map (fun m => excess K (d m))).sum <
      (xs.map (fun m => pairs (d m))).sum + K * xs.length) :
    ∃ m ∈ xs, t m = 0 := by
  apply Classical.byContradiction
  intro hn
  have hc : ∀ m ∈ xs, 1 ≤ t m := by
    intro m hm
    exact Nat.one_le_iff_ne_zero.mpr fun h => hn ⟨m, hm, h⟩
  exact Nat.not_lt_of_ge (cover_bound K xs d t hsub hc) hgap

#print axioms exists_hole
end Erdos688

namespace Erdos688

/-- Se admiten módulos arbitrarios. Para el problema se usa la lista de primos
    permitidos, sin repeticiones. -/
def hits (ps : List Nat) (a : Nat → Nat) (m : Nat) : List Nat :=
  ps.filter (fun p => a p % p == m % p)

def total (ps : List Nat) (a : Nat → Nat) (m : Nat) :=
  (hits ps a m).length

def small (ps : List Nat) (a : Nat → Nat) (n m : Nat) :=
  ((hits ps a m).filter (fun p => p*p ≤ n)).length

theorem interval_bound (n K : Nat) (ps : List Nat) (a : Nat → Nat)
    (hc : ∀ m : Nat, 1 ≤ m → m ≤ n → ∃ p ∈ ps, a p % p = m % p) :
    let xs := List.range' 1 n
    let d := small ps a n
    (xs.map (fun m => pairs (d m))).sum + K * n ≤
      K * (xs.map (total ps a)).sum + (xs.map (fun m => excess K (d m))).sum := by
  have hs : ∀ m ∈ List.range' 1 n, small ps a n m ≤ total ps a m :=
    fun m _ => List.length_filter_le _ _
  have ht : ∀ m ∈ List.range' 1 n, 1 ≤ total ps a m := by
    intro m hm
    obtain ⟨i, hi, he⟩ := List.mem_range'.mp hm
    simp only [Nat.one_mul] at he
    obtain ⟨p,hp,ha⟩ := hc m (by omega) (by omega)
    exact List.length_pos_iff_exists_mem.mpr ⟨p, List.mem_filter.mpr ⟨hp, beq_iff_eq.mpr ha⟩⟩
  simpa only [List.length_range'] using cover_bound K _ _ _ hs ht

/-- Prueba finita por división de ensayo, para certificados pequeños. -/
def testPrime (p : Nat) : Bool :=
  2 ≤ p && (List.range' 2 (p-2)).all (fun j => p % j != 0)

def residues43 : List (Nat × Nat) :=
  [(3,1), (5,1), (7,2), (11,5), (13,3), (17,15), (19,14), (23,12),
   (29,17), (31,8), (37,18), (41,20), (43,24)]

set_option maxRecDepth 8192 in
theorem certificate43 :
    residues43.map Prod.fst = ((List.range' 3 41).filter testPrime) ∧
    (List.range' 1 43).all (fun m => residues43.any (fun pr => m % pr.1 == pr.2)) = true ∧
    (((List.range' 4 40).filter testPrime).map (fun p => (42 / p) + 1)).sum = 41 := by
  decide +kernel

#print axioms interval_bound
#print axioms certificate43
end Erdos688
