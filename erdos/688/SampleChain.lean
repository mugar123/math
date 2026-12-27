import SampleStep

/-!
# Transferencia finita a todas las clases libres

El perfil de segmentos A es fijo en los bloques. Las probabilidades
aumentan. De cotas para las uniones pequeñas en cada paso se deduce una
cota de la unión total al final, pagando cada error una sola vez.
-/
namespace Erdos688.Sample
open Finset

theorem iterate {u s e : ℕ → ℝ} {M : ℝ} (m : ℕ) (h0 : u 0 ≤ M)
    (hs : ∀ i < m, 0 ≤ s i ∧ s i ≤ 1) (he : ∀ i < m, 0 ≤ e i)
    (hh : ∀ i < m, u (i+1) ≤ (1-s i)*u i + e i) :
    u m ≤ (∏ i ∈ range m, (1-s i))*M + ∑ i ∈ range m, e i := by
  induction m with
  | zero => simpa
  | succ m ih =>
    have h := ih (fun i hi => hs i (Nat.lt_succ_of_lt hi))
      (fun i hi => he i (Nat.lt_succ_of_lt hi))
      (fun i hi => hh i (Nat.lt_succ_of_lt hi))
    have hm := hs m (Nat.lt_succ_self m)
    have herr : 0 ≤ ∑ i ∈ range m, e i :=
      sum_nonneg fun i hi => he i (Nat.lt_succ_of_lt (mem_range.mp hi))
    have a := mul_le_mul_of_nonneg_left h (sub_nonneg.mpr hm.2)
    have k := mul_nonneg hm.1 herr
    rw [prod_range_succ,sum_range_succ]
    linarith only [a,k,hh m (Nat.lt_succ_self m)]

structure Tests (J : Pool) (A : Profile) (W : ℕ → Pool) (b s e : ℕ → ℝ)
    (k : ℕ → ℕ) (m : ℕ) : Prop where
  beta : ∀ i ≤ m, 0 < b i ∧ b i ≤ 1
  order : ∀ i < m, b i ≤ b (i+1)
  mass : ∀ i < m, 0 ≤ s i ∧ s i ≤ 1
  error : ∀ i < m, 0 ≤ e i
  small : ∀ i < m, LocalBound J A (W i) (W (i+1)) (k i) (s i) (e i)

variable {J : Pool} {A : Profile} {W : ℕ → Pool} {b s e : ℕ → ℝ} {k : ℕ → ℕ} {m : ℕ}

noncomputable def fee (J : Pool) (W : ℕ → Pool) (b e : ℕ → ℝ) (k : ℕ → ℕ) (m : ℕ) :=
  ∑ i ∈ range m, cost J (W (i+1)) (k i) (b i) (e i)

noncomputable def ratio (s : ℕ → ℝ) (m : ℕ) := ∏ i ∈ range m, (1-s i)

theorem Tests.total (h : Tests J A W b s e k m) :
    count J A (W m) ≤ ratio s m * load J A (W 0) + fee J W b e k m := by
  have hb := h.beta 0 (Nat.zero_le m)
  apply (lower (h.beta m le_rfl).2 J A (W m)).trans
  refine iterate (u:=fun i => potential (b i) J A (W i))
    (e:=fun i => cost J (W (i+1)) (k i) (b i) (e i)) m
    (upper hb.1.le hb.2 J A (W 0)) h.mass ?_ ?_
  · exact fun i hi => cost_nonneg (h.beta i hi.le).1.le (h.error i hi) J (W (i+1)) (k i)
  · exact fun i hi => (h.small i hi).next (h.mass i hi).2 (h.error i hi)
      (h.beta i hi.le).1 (h.order i hi) (h.beta (i+1) hi).2

noncomputable def holes (J : Pool) (A : Profile) (V : Pool) :=
  (V.filter fun x => Disjoint J (A x)).card

theorem split_count (J : Pool) (A : Profile) (V : Pool) :
    (holes J A V : ℝ) + count J A V = V.card := by
  rw [count_card,holes,← Nat.cast_add]
  exact_mod_cast card_filter_add_card_filter_not (s:=V) (fun x => Disjoint J (A x))

theorem Tests.holes_lower (h : Tests J A W b s e k m) {N err : ℝ}
    (hw : ratio s m * N - err ≤ ((W m).card:ℝ)) :
    ratio s m * (N - load J A (W 0)) - err - fee J W b e k m ≤
      (holes J A (W m):ℝ) := by
  linarith only [hw,h.total,split_count J A (W m)]

#print axioms iterate
#print axioms Tests.total
#print axioms Tests.holes_lower
end Erdos688.Sample
