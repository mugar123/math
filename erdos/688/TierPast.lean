import TierCharge

/-!
# Igualdad de precios cuando coincide la historia

Las pruebas futuras, los plazos, las aportaciones y las escalas se fijan
de antemano. Los precios varían con las respuestas y con las propuestas.
-/
namespace Erdos688.Forecast
open Finset Proposal Tier

theorem Book.score_equal {r s : Play} {i : ℕ} (h : r.Agrees s i) {b c : Book}
    (ht : b.tests = c.tests) (he : b.stop = c.stop) (hs : b.start = c.start)
    (hd : b.scale = c.scale) (ha : b.δ = c.δ) (hw : b.rentRate = c.rentRate)
    (hr : ∀ u l, l ≤ i → ∀ T, b.rate u l T = c.rate u l T)
    (U : Pool) : b.score r i (r.V i ∩ U) = c.score s i (s.V i ∩ U) := by
  have hp (u : Ticket) : b.price r u i = c.price s u i := by
    rw [Book.price,Book.price,hs]
    refine congrArg (fun y => c.start u * y) ?_
    refine prod_congr rfl fun l hl => ?_
    have hi := mem_range.mp hl
    rw [ha,hd,Book.gain,Book.gain,h.first hi,h.second hi,hr u l hi.le,hr u l hi.le]
  have hx : b.active (i+1) = c.active (i+1) := by
    rw [Book.active,Book.active,ht,he]
  simp only [Book.score,h.free,h.coins,hp,ha,hd,hw,hx]
  refine congrArg₂ (fun a b : ℝ => a + b) rfl ?_
  refine sum_congr rfl fun u _ => ?_
  rw [hr u i le_rfl]

namespace Menu
variable (d : Menu)

theorem rate_same (X : Pool) (k J : ℕ) {r s : Play} {l : ℕ}
    (h : r.Agrees s l) (u : Ticket) (T : Pool) :
    (d.tiered X k J r).rate u l T = (d.tiered X k J s).rate u l T := by
  have he : (d.tiered X k J r).value u l T = (d.tiered X k J s).value u l T := by
    dsimp only [tiered]
    split <;> exact r.same_points h _ _
  rw [Book.rate,Book.rate,he]
  rfl

theorem tiered_past (X : Pool) (k J : ℕ) : Past (d.tiered X k J) := by
  intro r s i h U
  exact Book.score_equal (b:=d.tiered X k J r) (c:=d.tiered X k J s) h
    rfl rfl rfl rfl rfl rfl (fun u _ hl T => d.rate_same X k J (h.earlier hl) u T) U

#print axioms rate_same
#print axioms tiered_past
end Menu
end Erdos688.Forecast
