import Norm
import Trace

namespace Digit180

/-- The trace of the alternating Frobenius expression selected by the two
height-five option sums. This identity includes coincident labels. -/
theorem alternating_trace (p : ℕ) [Fact p.Prime] (x y z : GaloisField p 3) :
    Algebra.trace (ZMod p) (GaloisField p 3)
      (vand x y z * (vand x y z)^p * altTop (x^(p^2)) (y^(p^2)) (z^(p^2)))
      = -3 * Algebra.norm (ZMod p) (vand x y z) := by
  rw [leading_term,
      ← OAI.Problem355.Digit180.algebraMap_norm_eq_pow_three,
      map_neg, Algebra.trace_algebraMap, GaloisField.finrank p (by decide)]
  simp [nsmul_eq_mul]
end Digit180
