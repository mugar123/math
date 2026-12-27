import ForecastResult

/-!
# Dependencia de la historia disponible

Las filas de las dos partidas pueden diferir en el instante i. La igualdad
hasta el instante anterior basta para la igualdad del coste de cada opción.
-/
namespace Erdos688.Forecast
open Finset Proposal

namespace Play

structure Agrees (p q : Play) (i : ℕ) : Prop where
  pop : p.X = q.X
  turns : p.k = q.k
  truth : ∀ l < i, p.R l = q.R l
  guess : ∀ l < i, p.Q l = q.Q l

variable {p q : Play} {i j : ℕ}

theorem Agrees.earlier (h : p.Agrees q i) (hl : j ≤ i) : p.Agrees q j :=
  ⟨h.pop,h.turns,fun l he => h.truth l (he.trans_le hl),fun l he => h.guess l (he.trans_le hl)⟩

theorem Agrees.free (h : p.Agrees q i) : p.V i = q.V i := by
  have he : (range i).biUnion p.R = (range i).biUnion q.R := by
    ext x
    simp only [mem_biUnion]
    exact exists_congr fun j => and_congr_right fun hj => by rw [h.truth j (mem_range.mp hj)]
  rw [V,V,h.pop,he]

theorem Agrees.first (h : p.Agrees q i) (hl : j < i) : p.A j = q.A j := by
  rw [A,A,h.truth _ hl,h.guess _ hl,(h.earlier hl.le).free]

theorem Agrees.second (h : p.Agrees q i) (hl : j < i) : p.B j = q.B j := by
  rw [B,B,h.truth _ hl,h.guess _ hl,(h.earlier hl.le).free]

theorem Agrees.coins (h : p.Agrees q i) (x : ℕ) : p.coin i x = q.coin i x := by
  have he : p.M i x = q.M i x := by
    refine sum_congr rfl fun j hj => ?_
    rw [h.first (mem_range.mp hj),h.second (mem_range.mp hj)]
  rw [coin,coin,he]

end Play

abbrev Rule := Play → Book

def Past (b : Rule) : Prop :=
  ∀ (p q : Play) (i : ℕ), p.Agrees q i →
    ∀ U, (b p).score p i (p.V i ∩ U) = (b q).score q i (q.V i ∩ U)

theorem const_past (b : Book) : Past (fun _ => b) := by
  intro p q i h U
  have hp (j : Ticket) : b.price p j i = b.price q j i := by
    unfold Book.price
    congr 1
    refine prod_congr rfl fun l hl => ?_
    rw [Book.gain,Book.gain,h.first (mem_range.mp hl),h.second (mem_range.mp hl)]
  simp only [Book.score,h.free,h.coins,hp]

#print axioms const_past
end Erdos688.Forecast
