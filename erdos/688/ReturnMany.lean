import ReturnLaunch

/-!
# Una cantidad lineal de comienzos con dos etiquetas

La constante de Roth depende solo de cuántas escalas se piden. En
cada comienzo funcionan todas ellas para la misma pareja de primos.
-/
open Filter Topology
namespace Erdos688.Return
open Finset Energy Window PrimeBridge Bands Stair Eight Sync Peak

noncomputable def returns (n : ℕ) (a : ℕ → ℕ) (E Z : Finset ℕ) (B : ℕ)
    (C : Finset (ℕ × ℕ → ℕ)) (e : ℕ × ℕ) :=
  launch (fibre n a E Z e) e B C

theorem one_scale {n B D : ℕ} (a : ℕ → ℕ) (E Z : Finset ℕ)
    (hn : 1 < n) (hb : RothBlock D B) (hl : (∑ e ∈ pool n a, n / period e) ≤ n)
    {R : ℕ × ℕ → ℕ} (hr : Scale n B a R) :
    D*(∑ e ∈ pool n a, (missed (fibre n a E Z e) B (period e * R e)).card) ≤ 3*n := by
  have hh := sum_le_sum (s:=pool n a)
    (fun e he => miss_period E Z hn hb he (hr.1 e he))
  rw [← mul_sum,sum_add_distrib] at hh
  have := hr.2
  omega

theorem many_scales {n B D : ℕ} (a : ℕ → ℕ) (E Z : Finset ℕ) (C : Finset (ℕ × ℕ → ℕ))
    (hn : 1 < n) (hb : RothBlock D B) (hl : (∑ e ∈ pool n a, n / period e) ≤ n)
    (hr : ∀ R ∈ C, Scale n B a R) :
    D*(∑ x ∈ sites n a E Z, (available n a E x).card) ≤
      D*(∑ e ∈ pool n a, (returns n a E Z B C e).card) + C.card*(3*n) := by
  have hh := sum_le_sum (s:=pool n a) (fun e _ => launch_bound (fibre n a E Z e) e B C)
  rw [fibre_mass,sum_add_distrib] at hh
  have ht := Nat.mul_le_mul_left D hh
  rw [mul_add,sum_comm (s:=pool n a) (t:=C),mul_sum C] at ht
  refine ht.trans (Nat.add_le_add_left ?_ _)
  have he := sum_le_sum (s:=C) (fun R hR => one_scale a E Z hn hb hl (hr R hR))
  rw [sum_const,smul_eq_mul] at he
  exact he

theorem simultaneous (J K : ℕ) : ∃ B : ℕ, 0 < B ∧
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (E Z : Finset ℕ) (C : Finset (ℕ × ℕ → ℕ)),
      50000*(holes n a).length ≤ n → weight E ≤ 1/5000 →
      Z ⊆ interval n → Z.card*Z.card ≤ K*K*n →
      C.card ≤ J → (∀ R ∈ C, Scale n B a R) →
      19*n ≤ 1000000*(∑ e ∈ pool n a, (returns n a E Z B C e).card) := by
  obtain ⟨B,hb⟩ := block_exists ((J+1)*1000000) (by positivity)
  refine ⟨B,hb.1,?_⟩
  filter_upwards [eventually_gt_atTop (1:ℕ),pool_length,available_mass K] with
    n hn hl hm a E Z C hu he hz hs hc hr
  have hh := many_scales a E Z C hn hb (hl a) hr
  rw [mul_assoc (J+1),mul_assoc (J+1)] at hh
  have hi := Nat.mul_le_mul_left (J+1) (hm a E Z hu he hz hs)
  have hj := Nat.mul_le_mul_right (3*n) (hc.trans (Nat.le_succ J))
  apply Nat.le_of_mul_le_mul_left _ (Nat.succ_pos J)
  rw [Nat.succ_eq_add_one] at hj ⊢
  have ht : (J+1)*(22*n) = (J+1)*(19*n) + (J+1)*(3*n) := by ring
  omega

#print axioms one_scale
#print axioms many_scales
#print axioms simultaneous
end Erdos688.Return
