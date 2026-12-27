import WeightedPairs
import FanMass
import APModerate

/-!
# Puntos necesarios para una cobertura en el corte 9/25

Solo se carga la parte de los pares ponderados que excede seis veces la
redundancia puntual. El conjunto que recibe carga tiene grado pequeño
d ≥ 5 y grado inferior j ≥ 2. El corte inferior es 21/50.
-/

open Filter
namespace Erdos688.AP
open Window Bands PrimeBridge Finset

def positivePart (j k t : ℕ) := pairs j + 4*j*k - 6*(t-1)

noncomputable def load (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :=
  positivePart (jB n a m) (kB n a m) (total (primes n) a m)

noncomputable def criticalSet (n : ℕ) (a : ℕ → ℕ) :=
  (interval n).filter fun m => 0 < load n a m

noncomputable def criticalMiddle (n : ℕ) (a : ℕ → ℕ) (θ : ℝ) :=
  (criticalSet n a).filter fun m => (d n a m:ℝ) < (n:ℝ)^θ

theorem positive_forces {j k t : ℕ} (ht : j+k ≤ t) (h : 0 < positivePart j k t) :
    5 ≤ j+k ∧ 2 ≤ j := by
  unfold positivePart at h
  constructor
  · by_contra! hlt
    have hj : j ≤ 4 := by omega
    have hk : k ≤ 4 := by omega
    interval_cases j <;> interval_cases k <;> norm_num [pairs] at h <;> omega
  · by_contra! hlt
    interval_cases j <;> simp [pairs] at h; omega

private theorem quadratic (j k : ℕ) (h : 5 ≤ j+k) :
    2*(pairs j + 4*j*k) ≤ 3*(j+k)*(j+k-1) := by
  have he : pairs j + j = j*j := by
    cases j with
    | zero => rfl
    | succ j => simp only [pairs,Nat.succ_sub_one]; ring
  have hu : (j+k-1) + 1 = j+k := by omega
  have hz := congrArg (fun x => 3*(j+k)*x) hu
  have hq : 2*j*k+j ≤ j*j+k*k+k := by
    rcases le_or_gt j k with h'|h'
    · obtain ⟨l,hl⟩ := Nat.exists_eq_add_of_le h'
      rw [hl]
      nlinarith
    · obtain ⟨l,hl⟩ := Nat.exists_eq_add_of_le (show k+1 ≤ j by omega)
      rw [hl]
      nlinarith
  by_cases hk : 2 ≤ k
  · nlinarith only [hz,he,hq,Nat.mul_le_mul_left k hk]
  · interval_cases k
    · nlinarith only [hz,he,hq]
    · have h' : 4 ≤ j := by omega
      nlinarith [Nat.mul_le_mul_left j h']

theorem load_vs_excess (j k t : ℕ) (ht : j+k ≤ t) :
    2*positivePart j k t ≤ 3*excess 4 (j+k) := by
  by_cases hl : 0 < positivePart j k t
  · have h := (positive_forces ht hl).1
    have hu := quadratic j k h
    have he : 3*(j+k)*(j+k-1) = 3*excess 4 (j+k) + 12*(j+k-1) := by
      unfold excess
      have hh := congrArg (fun x => 3*x*(j+k-1))
        (show j+k-4+4 = j+k by omega)
      nlinarith only [hh]
    unfold positivePart
    omega
  simp [Nat.eq_zero_of_not_pos hl]

theorem load_facts {n : ℕ} (hn : 1 < n) (a : ℕ → ℕ) (m : ℕ) :
    load n a m ≤ 4*(d n a m * jB n a m) ∧
    2*load n a m ≤ 3*excess 4 (d n a m) ∧
    (0 < load n a m → 5 ≤ d n a m ∧ 2 ≤ jB n a m) := by
  have he : jB n a m + kB n a m = d n a m := by
    have := base_split hn a m
    unfold kB
    omega
  have ht : d n a m ≤ total (primes n) a m := List.length_filter_le _ _
  rw [← he] at ht ⊢
  refine ⟨?_,load_vs_excess _ _ _ ht,positive_forces ht⟩
  unfold load positivePart pairs
  apply (Nat.sub_le _ _).trans
  nlinarith [Nat.mul_le_mul_left (jB n a m) (Nat.sub_le (jB n a m) 1)]

theorem eventual_load :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, Covers n a →
      13*n ≤ 10000 * ∑ m ∈ criticalSet n a, load n a m := by
  filter_upwards [weighted_margin] with n he a ha
  have hx (m : ℕ) :
      weightedPairs n a m ≤ 6*(total (primes n) a m-1) + load n a m := by
    unfold weightedPairs load positivePart
    omega
  have hs := sum_le_sum (s := interval n) (fun m _ => hx m)
  rw [sum_add_distrib,← mul_sum] at hs
  have hw := he a ha
  have hc : (∑ m ∈ criticalSet n a, load n a m) = ∑ m ∈ interval n, load n a m := by
    rw [criticalSet,sum_filter]
    refine sum_congr rfl fun m _ => ?_
    split <;> omega
  rw [hc]
  unfold Rows.redundancy at hw
  unfold interval at hw hs ⊢
  omega

theorem eventual_low_load (D : ℕ) {b : ℝ} (hb : b < 199/275) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (H : Finset ℕ), H ⊆ interval n →
      (H.card:ℝ) ≤ (n:ℝ)^b → D * (∑ m ∈ H, load n a m) ≤ n := by
  have hu := eventual_fan_mixed (4*D) hb
  filter_upwards [hu,eventually_gt_atTop (1:ℕ)] with n he hn a H hh hs
  have hx := sum_le_sum (s := H) (fun m _ => (load_facts hn a m).1)
  rw [← mul_sum] at hx
  refine le_trans (Nat.mul_le_mul_left _ hx) ?_
  rw [← Nat.mul_assoc,Nat.mul_comm D 4]
  exact he a H hh hs

#print axioms positive_forces
#print axioms load_vs_excess
#print axioms load_facts
#print axioms eventual_load
#print axioms eventual_low_load
end Erdos688.AP
