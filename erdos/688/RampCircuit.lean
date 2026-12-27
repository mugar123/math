import RampGraph

/-!
# Un ciclo aritmético sin repeticiones

La fila i determina los únicos dos primos admisibles comunes a
las posiciones i e i+1. Los índices son cíclicos, incluida la pareja
formada por la última posición y la primera.
-/
namespace Erdos688.Ramp
open Finset Grid PrimeBridge Window Erdos688.Cycle

abbrev RingIndex := Fin 14

def allTags (p : RingIndex → Grid.Pair) := univ.biUnion (fun i => tags (p i))

structure Circuit (n : ℕ) (a : ℕ → ℕ) (E : Finset ℕ)
    (p : RingIndex → Grid.Pair) (x : RingIndex → ℕ) : Prop where
  inside : ∀ i, x i ∈ interval n
  distinct : Function.Injective x
  row : ∀ i, p i ∈ eligible n E
  separate : ∀ i j, i ≠ j → Disjoint (tags (p i)) (tags (p j))
  common : ∀ i, (hits (primes n) a (x i)).toFinset ∩
      (hits (primes n) a (x (i+1))).toFinset = tags (p i)

variable {n : ℕ} {a : ℕ → ℕ} {E : Finset ℕ} {σ : Switchboard}
    {p : RingIndex → Grid.Pair} {x : RingIndex → ℕ}

theorem Circuit.twentyeight (h : Circuit n a E p x) : (allTags p).card = 28 := by
  have hd : ((univ : Finset RingIndex) : Set RingIndex).PairwiseDisjoint (fun i => tags (p i)) :=
    fun i _ j _ hij => h.separate i j hij
  rw [allTags,card_biUnion hd]
  have hw (i : RingIndex) : (tags (p i)).card = 2 := card_pair (mem_filter.mp (h.row i)).2.1
  simp [hw,RingIndex]

theorem Circuit.distinct_primes (h : Circuit n a E p x) (hn : 1 < n) :
    ∀ q ∈ allTags p, q.Prime ∧ (n:ℝ)^((9:ℝ)/25) < q ∧
      (q:ℝ) ≤ (n:ℝ)^((51:ℝ)/100) ∧ q ∉ E := by
  intro q hq
  obtain ⟨i,_,ht⟩ := mem_biUnion.mp hq
  obtain ⟨hb,_,ha,hb'⟩ := mem_filter.mp (h.row i)
  obtain ⟨hl,hr,_⟩ := board_info hn hb
  have hp : q ∈ zone n ∧ q ∉ E := by
    rcases mem_insert.mp ht with rfl | he
    · exact ⟨hl,ha⟩
    rw [mem_singleton.mp he]
    exact ⟨hr,hb'⟩
  obtain ⟨⟨h₁,h₂⟩,h₃⟩ := (Bands.mem_band ..).mp hp.1
  exact ⟨h₃,h₁,h₂,hp.2⟩

theorem Circuit.period_bound (h : Circuit n a E p x) (hn : 1 < n) (i : RingIndex) :
    ((p i).1:ℝ)*(p i).2 ≤ (n:ℝ)^((87:ℝ)/100) :=
  (board_info hn (mem_filter.mp (h.row i)).1).2.2

theorem of_contacts (hn : 1 < n) (hc : Coherent (eligible n E) (family n a) σ)
    (z : RingIndex → ↥(eligible n E)) (hx : Function.Injective x)
    (hlabel : ∀ i j, i ≠ j → Disjoint (tags (z i).val) (tags (z j).val))
    (h : ∀ i, Contact (eligible n E) (family n a) σ (x i) (z i).val (z (i+1)).val) :
    Circuit n a E (fun i => (z (i+1)).val) x := by
  refine ⟨fun i => (mem_filter.mp (mem_col.mp (h i).1).2).1,hx,
    fun i => (z (i+1)).property,fun i j he => hlabel _ _ (fun hij => he (add_right_cancel hij)),?_⟩
  intro i
  have hi : ∀ j : RingIndex, j ≠ j+1 := by decide
  exact common_tags hn ((h i).symm hc).1 (h (i+1)).1 (fun he => hi i (hx he))

#print axioms Circuit.twentyeight
#print axioms Circuit.distinct_primes
#print axioms Circuit.period_bound
#print axioms of_contacts
end Erdos688.Ramp
