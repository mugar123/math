import ReturnShape

/-!
# Cinco posiciones, dos distancias y una pareja común

Se exhiben los cinco puntos en el intervalo, las dos progresiones,
las ocho etiquetas pequeñas en cada punto y la intersección exacta
de los conjuntos de etiquetas de dos puntos distintos.
-/
open Filter Topology
namespace Erdos688.Return
open Finset Energy Window PrimeBridge Bands Stair Eight Sync Peak

def five (x d g : ℕ) : Finset ℕ := {x,x+d,x+2*d,x+g,x+2*g}

theorem five_card {x d g : ℕ} (hd : 0 < d) (hg : 2*d < g) :
    (five x d g).card = 5 := by
  unfold five
  rw [card_insert_of_notMem,card_insert_of_notMem,card_insert_of_notMem,
    card_pair] <;> first | omega | (simp only [mem_insert, mem_singleton]; omega)

def Witness (n : ℕ) (a : ℕ → ℕ) (E Z : Finset ℕ) (B T x : ℕ) : Prop :=
  ∃ p q d g : ℕ, Admissible n p ∧ p*p ≤ n ∧ p ∉ E ∧ Admissible n q ∧ p ≠ q ∧
    0 < d ∧ p*q ∣ d ∧ d ≤ B*(p*q) ∧ p*q ∣ g ∧ (T+2)*d < g ∧ n < B*g ∧
    (five x d g).card = 5 ∧ five x d g ⊆ interval n \ Z ∧
    (∀ y ∈ five x d g, 8 ≤ (labels n a y \ E).card ∧ p ∈ labels n a y \ E ∧
      q ∈ hits (primes n) a y) ∧
    ∀ y ∈ five x d g, ∀ z ∈ five x d g, y ≠ z →
      (hits (primes n) a y).toFinset ∩ (hits (primes n) a z).toFinset = {p,q}

theorem at_start {n B T x : ℕ} {a : ℕ → ℕ} {E Z : Finset ℕ} (hn : 1 < n) (hb : 0 < B)
    (hx : x ∈ starts n a E Z B (both n B T)) : Witness n a E Z B T x := by
  classical
  obtain ⟨e,he,h⟩ := mem_biUnion.mp hx
  obtain ⟨hx',hr⟩ := mem_launch.mp h
  have hp := (period_info hn he).1
  obtain ⟨i,hi,hu,hy,hz⟩ := hr (fun _ => 1) (mem_insert_self _ _)
  obtain ⟨j,hj,_,hw,hv⟩ := hr (distant n B T) (mem_insert_of_mem (mem_singleton_self _))
  simp only [mul_one] at hy hz
  let d := i*period e
  let g := j*(period e*distant n B T e)
  have hd : 0 < d := Nat.mul_pos hi hp
  have hd' : d ≤ B*period e := Nat.mul_le_mul_right _ hu
  have hg : period e*distant n B T e ≤ g := Nat.le_mul_of_pos_left _ hj
  have hl : (T+2)*d < g := by
    refine lt_of_lt_of_le ?_ hg
    refine lt_of_le_of_lt (Nat.mul_le_mul_left _ hd') ?_
    rw [← mul_assoc,mul_comm _ (period e)]
    exact Nat.mul_lt_mul_of_pos_left (Nat.lt_add_of_pos_left (Nat.succ_pos _)) hp
  have hn' : n < B*g :=
    (spread_length n B hp hb).trans_le (Nat.mul_le_mul_left _
      ((Nat.mul_le_mul_left _ (Nat.le_add_right _ _)).trans hg))
  have hs : five x d g ⊆ fibre n a E Z e := by
    simp only [five,insert_subset_iff,singleton_subset_iff,two_mul,← add_assoc]
    exact ⟨hx',hy,hz,hw,hv⟩
  obtain ⟨_,_,hx1,hx2,hneq⟩ := fibre_data hn hx'
  obtain ⟨hp',hpe⟩ := mem_sdiff.mp hx1
  obtain ⟨⟨hap,_⟩,hp2⟩ := mem_labels.mp hp'
  have hg' := (Nat.mul_le_mul_right d (show 2 ≤ T+2 by omega)).trans_lt hl
  refine ⟨e.1,e.2,d,g,hap,hp2,hpe,((mem_hits ..).mp hx2).1,hneq,hd,dvd_mul_left _ _,hd',
    dvd_mul_of_dvd_right (dvd_mul_right _ _) _,hl,hn',five_card hd hg',?_,?_,?_⟩
  · exact fun _ hy' => (fibre_data hn (hs hy')).1
  · intro y hy'
    obtain ⟨_,h8,h1,h2,_⟩ := fibre_data hn (hs hy')
    exact ⟨h8,h1,h2⟩
  · exact fun _ hy' _ hz' hne => only_pair hn (hs hy') (hs hz') hne

theorem five_points (K : ℕ) : ∃ B D : ℕ, 0 < B ∧ ∀ T : ℕ,
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (E Z : Finset ℕ),
      50000*(holes n a).length ≤ n → weight E ≤ 1/5000 →
      Z ⊆ interval n → Z.card*Z.card ≤ K*K*n →
      ∃ S : Finset ℕ, n ≤ D*(AP.steps S).card ∧ n^4 ≤ D*S.card^7 ∧
        ∀ x ∈ S, Witness n a E Z B T x := by
  obtain ⟨B,D,hb,h⟩ := six_starts 2 K
  refine ⟨B,D,hb,fun T => ?_⟩
  filter_upwards [h,both_scale B T,eventually_gt_atTop (1:ℕ)] with n hh hr hn a E Z hu he hz hs
  obtain ⟨ha,hc⟩ := hh a E Z _ hu he hz hs (both_card n B T) (hr a)
  exact ⟨_,ha,hc,fun x hx => at_start hn hb hx⟩

#print axioms five_card
#print axioms at_start
#print axioms five_points
end Erdos688.Return
