import ForecastHistory

/-!
# Una sola elección fijada antes de recibir la respuesta real

Se aplica elección clásica para fijar el desempate como función de la
lista de costes. La recursión solo precisa valores en turnos anteriores.
-/
namespace Erdos688.Forecast
open Finset Proposal
open scoped Classical

noncomputable def pick (S : Finset Pool) (f : Pool → ℝ) :=
  if h : S.Nonempty then (S.exists_min_image f h).choose else ∅

theorem pick_spec (S : Finset Pool) (f : Pool → ℝ) (h : S.Nonempty) :
    pick S f ∈ S ∧ ∀ T ∈ S, f (pick S f) ≤ f T := by
  unfold pick
  rw [dite_eq_left h]
  exact (S.exists_min_image f h).choose_spec

namespace Menu
variable (d : Menu) (b : Rule) (X : Pool) (k : ℕ) (R : Rows)

noncomputable def propose (p : Play) (i : ℕ) :=
  pick (d.options i) (fun U => (b p).score p i (p.V i ∩ U))

theorem propose_same (hp : Past b) {p q : Play} {i : ℕ} (h : p.Agrees q i) :
    d.propose b p i = d.propose b q i := by
  exact congrArg (pick (d.options i)) (funext (hp p q i h))

noncomputable def predict (i : ℕ) : Pool :=
  d.propose b ⟨X,k,R,fun j => if _h : j < i then predict j else ∅⟩ i
termination_by i

noncomputable def trace := Play.mk X k R (d.predict b X k R)

theorem at_turn (hp : Past b) (i : ℕ) :
    d.predict b X k R i = d.propose b (d.trace b X k R) i := by
  rw [predict]
  apply d.propose_same b hp
  refine ⟨rfl,rfl,fun _ _ => rfl,fun j hj => ?_⟩
  simp [hj,trace]

theorem past_only (hp : Past b) (S : Rows) (i : ℕ)
    (h : ∀ l < i, R l = S l) :
    d.predict b X k R i = d.predict b X k S i := by
  induction i using Nat.strong_induction_on with
  | ind i ih =>
    rw [d.at_turn b X k R hp,d.at_turn b X k S hp]
    exact d.propose_same b hp ⟨rfl,rfl,h,fun j hj =>
      ih j hj (fun l hl => h l (hl.trans hj))⟩

theorem actual (hp : Past b) (hd : d.Data X k) (hr : d.Stock k R) :
    d.Legal (d.trace b X k R) ∧ (b (d.trace b X k R)).Chooses (d.trace b X k R) := by
  let p := d.trace b X k R
  have he (i : ℕ) (hi : i < k) :
      p.Q i ∈ d.options i ∧ (b p).score p i (p.V i ∩ p.Q i) ≤ (b p).score p i (p.V i ∩ p.R i) := by
    have hg : p.Q i = d.propose b p i := d.at_turn b X k R hp i
    have hs := pick_spec (d.options i) (fun U => (b p).score p i (p.V i ∩ U))
      ⟨R i,hr i hi⟩
    rw [hg]
    exact ⟨hs.1,hs.2 _ (hr i hi)⟩
  exact ⟨⟨hd,hr,fun i hi => (he i hi).1⟩,fun i hi => (he i hi).2⟩

theorem forecast (hd : d.Data X k) (hr : d.Stock k R) :
    let p := d.trace (fun _ => d.plain X k) X k R
    ∑ i ∈ p.bad, ((R i).card:ℝ) ≤
      2 * waste (range k) R + holesCost (X.card+2) (p.V k).card +
      Forecast.fee d.δ (capLog X) d.peak X.card +
        ∑ i ∈ range k, Forecast.fee d.δ (capLog X) (d.m i) (d.r i) := by
  obtain ⟨hl,hh⟩ := d.actual (fun _ => d.plain X k) X k R (const_past _) hd hr
  exact d.bound _ hl hh

#print axioms past_only
#print axioms actual
#print axioms forecast
end Menu
end Erdos688.Forecast
