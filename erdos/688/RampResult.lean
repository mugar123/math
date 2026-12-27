import RampCircuit

/-!
# Catorce posiciones y veintiocho primos

Se permiten hasta n/50000 huecos en la cobertura de corte 9/25.
Incluso tras prohibir una masa recíproca pequeña de primos, queda
un ciclo de longitud catorce con etiquetas y posiciones distintas.
-/
open Filter
namespace Erdos688.Ramp
open Finset Grid PrimeBridge Window Erdos688.Cycle Sync Peak

theorem fourteen :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (E : Finset ℕ),
      50000*(holes n a).length ≤ n → weight E ≤ 1/5000 →
      ∃ (p : RingIndex → Grid.Pair) (x : RingIndex → ℕ), Circuit n a E p x ∧
        (allTags p).card = 28 ∧ ∀ q ∈ allTags p, q.Prime ∧ (n:ℝ)^((9:ℝ)/25) < q ∧
          (q:ℝ) ≤ (n:ℝ)^((51:ℝ)/100) ∧ q ∉ E := by
  filter_upwards [eventually_gt_atTop (1:ℕ),prune_cost,many_swaps] with n hn hd hm a E hu he
  obtain ⟨σ,hc⟩ := coherent_exists (eligible n E) (family n a)
  obtain ⟨c,hg,hcol⟩ := links_colored hn hc
  have hs : (n:ℝ) ≤
      2500*((switches (interval n) (eligible n E) (family n a) σ).card:ℝ) := by
    exact_mod_cast hm a E σ hu he hc
  have hm' : 2*(1200*scale n)*(Fintype.card ↥(eligible n E):ℝ) <
      ∑ e, deg (links hc) e := by
    rw [Fintype.card_coe]
    exact (hd E).trans_le ((by linarith only [hs] : (n:ℝ)/2500 ≤
      ((switches (interval n) (eligible n E) (family n a) σ).card:ℝ)).trans (links_size hn hc))
  have hp : 0 < scale n := Real.rpow_pos_of_pos (Nat.cast_pos.mpr (by omega)) _
  have hn' : (Fintype.card ↥(eligible n E) : ℝ) ≤ (2*scale n)^7 := by
    rw [Fintype.card_coe]; exact scale_size hn E
  obtain ⟨z,hz⟩ := hg.from_sum (by positivity) hn' hm' (by linarith only [hp])
  have ht := of_contacts hn hc z (x:=fun i => c (z i) (z (i+1))) hz.colors
    hz.labels (fun i => hcol _ _ (hz.edge i))
  exact ⟨_,_,ht,ht.twentyeight,ht.distinct_primes hn⟩

theorem fourteen_cover :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, Covers n a →
      ∃ (p : RingIndex → Grid.Pair) (x : RingIndex → ℕ), Circuit n a ∅ p x ∧
        (allTags p).card = 28 ∧ ∀ i, ((p i).1:ℝ)*(p i).2 ≤ (n:ℝ)^((87:ℝ)/100) := by
  filter_upwards [eventually_gt_atTop (1:ℕ),fourteen] with n hn ht a hu
  obtain ⟨p,x,h,hp,_⟩ := ht a ∅ (by rw [Stair.zero_holes hu]; simp) (by norm_num [weight])
  exact ⟨p,x,h,hp,h.period_bound hn⟩

#print axioms fourteen
#print axioms fourteen_cover
end Erdos688.Ramp
