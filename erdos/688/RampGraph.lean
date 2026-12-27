import RampContact
import CyclePeel

/-!
# El grafo de filas ordenadas con colores de contacto

Los vértices son las parejas ordenadas de la escalera. Pasamos de
intercambios con orientación al total de grados sin dividir por dos.
-/
namespace Erdos688.Ramp
open Finset Grid PrimeBridge Window Erdos688.Cycle

variable {n : ℕ} {a : ℕ → ℕ} {E : Finset ℕ} {σ : Switchboard}
    {P : Finset Grid.Pair} {I : Family}

noncomputable def links (hc : Coherent P I σ) (e : ↥P) : Finset ↥P := by
  classical
  exact univ.filter fun d => (contactGraph hc).Adj e d

theorem mem_links {hc : Coherent P I σ} {e d : ↥P} :
    d ∈ links hc e ↔ ∃ x, Contact P I σ x e.val d.val := by
  classical
  rw [links,mem_filter]
  exact ⟨fun h => h.2,fun h => ⟨mem_univ _,h⟩⟩

theorem links_size (hn : 1 < n) (hc : Coherent (eligible n E) (family n a) σ) :
    ((switches (interval n) (eligible n E) (family n a) σ).card : ℝ) ≤
      ∑ e, deg (links hc) e := by
  let S := switches (interval n) (eligible n E) (family n a) σ
  let D := (univ : Finset ↥(eligible n E)).sigma (links hc)
  let send : ↥S → ↥D := fun u => ⟨⟨(ends hc u).1,(ends hc u).2⟩,
    mem_sigma.mpr ⟨mem_univ _,mem_links.mpr (ends_adj hc u)⟩⟩
  have hh : S.card ≤ D.card := by
    refine card_le_card_of_injective (f:=send) ?_
    intro u v huv
    have he : ends hc u = ends hc v := congrArg (fun z : ↥D => (z.val.1,z.val.2)) huv
    exact ends_inj hn hc he
  unfold D at hh
  rw [card_sigma] at hh
  simpa only [Nat.cast_sum,deg] using Nat.cast_le (α:=ℝ) |>.mpr hh

theorem links_colored (hn : 1 < n) (hc : Coherent (eligible n E) (family n a) σ) :
    ∃ c : ↥(eligible n E) → ↥(eligible n E) → ℕ,
    LocalGraph (links hc) (fun d => tags d.val) c ∧
    ∀ e d, d ∈ links hc e →
      Contact (eligible n E) (family n a) σ (c e d) e.val d.val := by
  classical
  let V := eligible n E
  have hs : ∀ i j, j ∈ links hc i ↔ i ∈ links hc j := by
    intro i j
    rw [mem_links,mem_links]
    exact ⟨fun ⟨x,h⟩ => ⟨x,h.symm hc⟩,fun ⟨x,h⟩ => ⟨x,h.symm hc⟩⟩
  have ht (i j : ↥V) : ∃ x, (j ∈ links hc i →
      Contact V (family n a) σ x i.val j.val) ∧ (j ∉ links hc i → x = 0) := by
    by_cases h : j ∈ links hc i
    · obtain ⟨x,hx⟩ := mem_links.mp h
      exact ⟨x,fun _ => hx,fun hn' => (hn' h).elim⟩
    exact ⟨0,fun h' => (h h').elim,fun _ => rfl⟩
  choose c ht' using ht
  have hm := fun (i j : ↥V) => (ht' i j).1
  refine ⟨c,⟨hs,?_,?_,?_,?_,?_⟩,hm⟩
  · intro i
    exact card_pair (mem_filter.mp i.property).2.1
  · intro i j
    by_cases h : j ∈ links hc i
    · exact unique hn hc (hm i j h) ((hm j i ((hs i j).mp h)).symm hc)
    rw [(ht' i j).2 h,(ht' j i).2 (mt (hs j i).mp h)]
  · exact fun i j h => ((hm i j h).compatible hc).1
  · intro i j k hi hj hn'
    have h₁ := (hm i k hi).symm hc
    have h₂ := hm k j hj
    exact separate hn hc h₁ h₂ (h₁.diff h₂ (fun he => hn' (Subtype.ext he)))
  · intro i j k hi hj he
    by_contra hn'
    exact ((hm i k hi).symm hc).diff (hm k j hj) (fun h => hn' (Subtype.ext h)) he

#print axioms mem_links
#print axioms links_size
#print axioms links_colored
end Erdos688.Ramp
