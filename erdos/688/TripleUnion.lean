import TripleWindow
import TripleIncidence

/-!
# Unión local con exponente tres cuartos

La estimación es uniforme en las clases y solo utiliza una franja
diádica de los primos disponibles. Su versión explícita pierde la
potencia 2/3 del logaritmo. El requisito lineal de OneEighth sigue abierto.
-/

open Filter
namespace Erdos688.Local
open Finset Bands

theorem triple_target {L : ℕ} (hL : 4 ≤ L)
    (hs : dyadic L ⊆ band L (3/4) (99/100)) (b : ℕ → ℕ) :
    (tripleLength L)^3 * (dyadic L).card^2 ≤
      (target L b).card^2 * ((dyadic L).card+(target L b).card) := by
  classical
  have ht : target L b ⊆ Icc 1 L := by
    intro m hm
    unfold target at hm
    simp only [mem_filter] at hm
    exact hm.1
  apply AP.triple_incidence L (tripleLength L) (dyadic L) (target L b) b ht
    (fun _ hp => dyadic_steps (by omega) hp)
    (fun _ hx _ hy hne => dyadic_unique (ht hx) (ht hy) hne)
    (fun _ hp => dyadic_odd hL hp)
  intro p hp m hm he
  unfold target
  simp only [mem_filter]
  exact ⟨hm,p,hs hp,he⟩

theorem eventual_triple_explicit :
    ∀ᶠ L : ℕ in atTop, ∀ b : ℕ → ℕ,
      (L:ℝ)^((3:ℝ)/4) / (128*(2*Real.log L)^((2:ℝ)/3)) ≤ ((target L b).card:ℝ) := by
  filter_upwards [eventually_ge_atTop (4:ℕ), eventually_scale_subset,
    eventual_incidence_size] with L hL hs he b
  exact he _ (triple_target hL hs b)

theorem eventual_triple_power {a : ℝ} (ha : a < 3/4) :
    ∀ᶠ L : ℕ in atTop, ∀ b : ℕ → ℕ, (L:ℝ)^a ≤ ((target L b).card:ℝ) := by
  filter_upwards [eventual_incidence_power ha,eventual_triple_explicit] with L h h' b
  exact h.trans (h' b)

#print axioms triple_target
#print axioms eventual_triple_explicit
#print axioms eventual_triple_power
end Erdos688.Local
