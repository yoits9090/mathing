import Rows
import Mathlib.RingTheory.Trace.Basic
open scoped BigOperators
namespace Digit180
open Module
/-- Convolution of two coordinate rows with the trace row recovers the trace
of the field product, for a genuine three-element power basis. -/
theorem coordinate_trace (p : ℕ) [Fact p.Prime] (b : Basis (Fin 3) (ZMod p) (K p))
    (θ : K p) (hb : ∀ i, b i = θ ^ i.val) (x y z : K p) :
    Algebra.trace (ZMod p) (K p) (x*y*z) =
      ∑ i : Fin 3, ∑ j : Fin 3, b.repr x i * b.repr y j *
        Algebra.trace (ZMod p) (K p) (θ^(i.val+j.val)*z) := by
  calc
    _ = Algebra.trace (ZMod p) (K p)
      (((∑ i : Fin 3, b.repr x i • b i) * (∑ j : Fin 3, b.repr y j • b j)) * z) := by
        rw [b.sum_repr, b.sum_repr]
    _ = _ := by
      simp only [Finset.sum_mul, Finset.mul_sum, map_sum]
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro i _
      apply Finset.sum_congr rfl
      intro j _
      rw [smul_mul_assoc, mul_smul_comm, smul_mul_assoc, smul_mul_assoc,
        map_smul, map_smul, hb, hb, pow_add]
      simp [mul_assoc]
end Digit180
