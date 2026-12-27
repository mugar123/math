import RampBudget
import GridGraph

/-!
# Unicidad y separación de los contactos de la escalera

Una diferencia no nula menor que n no admite tres primos admisibles
distintos. Dos filas que se intercambian en una columna tienen, por
tanto, un único contacto. Las filas vecinas no comparten etiquetas.
-/
namespace Erdos688.Ramp
open Finset Grid PrimeBridge Window Bands Sync Return

variable {n x y : ℕ} {a : ℕ → ℕ} {E : Finset ℕ} {e d r : Pair} {σ : Switchboard}

theorem tag_hits (hn : 1 < n) (h : e ∈ col (eligible n E) (family n a) x) :
    tags e ⊆ (hits (primes n) a x).toFinset := by
  obtain ⟨hl,hr,_⟩ := mem_offDiag.mp (col_hit hn E a x h)
  exact insert_subset hl (singleton_subset_iff.mpr hr)

theorem common_tags (hn : 1 < n)
    (hx : e ∈ col (eligible n E) (family n a) x)
    (hy : e ∈ col (eligible n E) (family n a) y) (hne : x ≠ y) :
    (hits (primes n) a x).toFinset ∩ (hits (primes n) a y).toFinset = tags e := by
  symm
  apply eq_of_subset_of_card_le (subset_inter (tag_hits hn hx) (tag_hits hn hy))
  rw [tags,card_pair (mem_offDiag.mp (col_hit hn E a x hx)).2.2]
  have hi {z : ℕ} (h : e ∈ col (eligible n E) (family n a) z) : z ≤ n :=
    (point_bounds (mem_filter.mp (mem_col.mp h).2).1).2
  apply Centers.one_center (hi hx) (hi hy) hne.symm
  intro p hp
  obtain ⟨hpx,hpy⟩ := mem_inter.mp hp
  obtain ⟨ha,hx'⟩ := (mem_hits ..).mp (List.mem_toFinset.mp hpx)
  exact ⟨ha,hx'.symm.trans ((mem_hits ..).mp (List.mem_toFinset.mp hpy)).2⟩

theorem separate (hn : 1 < n) (hc : Coherent (eligible n E) (family n a) σ)
    (h : Contact (eligible n E) (family n a) σ x e d)
    (h' : Contact (eligible n E) (family n a) σ y e r)
    (hne : x ≠ y) : Disjoint (tags d) (tags r) := by
  refine disjoint_left.mpr fun p hp hq => ?_
  have hd := tag_hits hn (h.symm hc).1 hp
  have hr := tag_hits hn (h'.symm hc).1 hq
  have he := mem_inter.mpr ⟨hd,hr⟩
  rw [common_tags hn h.1 h'.1 hne] at he
  exact disjoint_left.mp (h.compatible hc).1 he hp

theorem unique (hn : 1 < n) (hc : Coherent (eligible n E) (family n a) σ)
    (h : Contact (eligible n E) (family n a) σ x e d)
    (h' : Contact (eligible n E) (family n a) σ y e d) : x = y := by
  by_contra hne
  exact disjoint_left.mp (separate hn hc h h' hne)
    (show d.1 ∈ tags d by simp [tags]) (by simp [tags])

theorem ends_inj (hn : 1 < n) (hc : Coherent (eligible n E) (family n a) σ) :
    Function.Injective (ends (X:=interval n) hc) := by
  rintro ⟨⟨x,e⟩,hu⟩ ⟨⟨y,d⟩,hv⟩ heq
  have he : e = d := congrArg (fun z => z.1.val) heq
  subst d
  have hd : σ x e = σ y e := congrArg (fun z => z.2.val) heq
  have hu' : Contact (eligible n E) (family n a) σ x e (σ x e) := mem_switch ⟨⟨x,e⟩,hu⟩
  have hv' : Contact (eligible n E) (family n a) σ y e (σ y e) := mem_switch ⟨⟨y,e⟩,hv⟩
  rw [hd] at hu'
  have := unique hn hc hu' hv'
  subst y
  rfl

#print axioms tag_hits
#print axioms common_tags
#print axioms separate
#print axioms unique
#print axioms ends_inj
end Erdos688.Ramp
