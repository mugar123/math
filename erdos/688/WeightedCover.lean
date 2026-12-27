import WeightedBalance
import Bands

/-!
# Aplicación del precio de las clases al enunciado original
-/
namespace Erdos688.Weighted
open Finset Bands

theorem profile_test {n : ℕ} {c : ℝ} {w M : ℕ → ℝ}
    (cap : ∀ p ∈ band n c 1, ∀ a ∈ range p, row (Icc 1 n) w p a ≤ M p)
    (pos : ∀ x ∈ Icc 1 n, 0 ≤ w x)
    (cost : (∑ p ∈ band n c 1, M p) < ∑ x ∈ Icc 1 n, w x) :
    ¬ Erdos688Prop n c := by
  rintro ⟨r, hr⟩
  refine not_lt_of_ge (price_cover (single_valid r ?_) cap pos ?_) cost
  · intro p hp
    exact ((mem_band n p c 1).mp hp).2.pos
  · intro x hx
    obtain ⟨hl,hu⟩ := mem_Icc.mp hx
    obtain ⟨p,hp,hn,hpn,hres⟩ := hr x hl hu
    refine load_of_hit (p := p) ?_ hres
    rw [mem_band, Real.rpow_one]
    exact ⟨⟨hn,Nat.cast_le.mpr hpn⟩,hp⟩

end Erdos688.Weighted

