import ParityCapacity
import Mathlib.Analysis.SpecialFunctions.BinaryEntropy
import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.NumberTheory.Harmonic.EulerMascheroni

/-!
# Corrección en la cuenta de las distancias impares

Las dos mitades de los números lisos de cada lado producen el término
de entropía binaria. Si un lado mide menos de un cuarto, el exceso en
la cuenta de primos de ese lado compensa el descenso de la entropía.
-/
namespace Erdos688.Center.Side
open Real

noncomputable def shape (t x : ℝ) :=
  x * (1 + t * (1 - eulerMascheroniConstant - log x))

noncomputable def offset (x : ℝ) :=
  1 - eulerMascheroniConstant + binEntropy x - log 2

noncomputable def credit (x : ℝ) :=
  (max x (1/4) - x) + (max (1-x) (1/4) - (1-x))

variable {x v : ℝ}

theorem shape_half (t x : ℝ) :
    2*(shape t x - shape t (x/2)) =
      x * (1 + t * (1 - eulerMascheroniConstant - log x - log 2)) := by
  by_cases hx : x = 0
  · simp [shape,hx]
  rw [shape,shape, log_div hx (by norm_num)]
  ring

theorem shape_two (t x : ℝ) :
    2*(shape t x - shape t (x/2)) + 2*(shape t (1-x) - shape t ((1-x)/2)) =
      1+t*offset x := by
  rw [shape_half,shape_half,offset,binEntropy,log_inv,log_inv]
  ring

theorem offset_half : offset (1/2) = 1 - eulerMascheroniConstant := by
  simp [offset]

theorem offset_quarter :
    offset (1/4) = 1 - eulerMascheroniConstant + log 2 - 3/4*log 3 := by
  have hf : log 4 = 2*log 2 := by
    rw [show (4:ℝ) = 2*2 by norm_num,log_mul (by norm_num) (by norm_num)]
    ring
  rw [offset,binEntropy,log_inv,log_inv,show (1:ℝ)-1/4 = 3/4 by norm_num,
      log_div (by norm_num : (1:ℝ) ≠ 0) (by norm_num),
      log_div (by norm_num : (3:ℝ) ≠ 0) (by norm_num),log_one,hf]
  ring

theorem offset_lower : 1/5 < offset (1/4) := by
  rw [offset_quarter]
  linarith only [eulerMascheroniConstant_lt_two_thirds,log_two_gt_d9,log_three_lt_d9]

theorem entropy_chord (hx : 0 ≤ x) (hu : x ≤ 1/4) :
    4*x * binEntropy (1/4) ≤ binEntropy x := by
  have he := strictConcave_binEntropy.concaveOn.2
    (show (1/4:ℝ) ∈ Set.Icc (0:ℝ) 1 by constructor <;> norm_num)
    (show (0:ℝ) ∈ Set.Icc (0:ℝ) 1 by constructor <;> norm_num)
    (show 0 ≤ 4*x by positivity) (show 0 ≤ 1-4*x by linarith) (by ring)
  simpa only [smul_eq_mul,binEntropy_zero,mul_zero,add_zero,
    show (4:ℝ)*x*(1/4) = x by ring] using he

theorem offset_one (hx : 0 ≤ x) (hu : x ≤ 1/2) (hv : 0 ≤ v) (hw : v ≤ 1/2) :
    v * offset (1/4) ≤ v * offset x + 2*(max x (1/4)-x) := by
  unfold offset
  rcases le_total x (1/4) with hl|hl
  · have hh : v*binEntropy (1/4) ≤ 1/2 := by
      exact (mul_le_of_le_one_right hv (binEntropy_le_log_two.trans
        (by linarith only [log_two_lt_d9]))).trans hw
    rw [max_eq_right hl]
    linarith only [mul_le_mul_of_nonneg_left (entropy_chord hx hl) hv,
      mul_le_mul_of_nonneg_left hh (show 0 ≤ 1-4*x by linarith)]
  have he : binEntropy (1/4) ≤ binEntropy x :=
    binEntropy_strictMonoOn.monotoneOn (by constructor <;> norm_num)
      ⟨hx,by simpa only [one_div] using hu⟩ hl
  rw [max_eq_left hl]
  linarith only [mul_le_mul_of_nonneg_left he hv]

theorem offset_all (hx : 0 ≤ x) (hu : x ≤ 1) (hv : 0 ≤ v) (hw : v ≤ 1/2) :
    v * offset (1/4) ≤ v * offset x + 2*credit x := by
  unfold credit
  rcases le_total x (1/2) with hl|hl
  · linarith only [offset_one hx hl hv hw, le_max_left (1-x) (1/4)]
  have he := offset_one (sub_nonneg.mpr hu) (by linarith only [hl]) hv hw
  have hr : offset (1-x) = offset x := by rw [offset,offset,binEntropy_one_sub]
  rw [hr] at he
  linarith only [he,le_max_left x (1/4)]

#print axioms offset_lower
#print axioms shape_two
#print axioms offset_all
end Erdos688.Center.Side
