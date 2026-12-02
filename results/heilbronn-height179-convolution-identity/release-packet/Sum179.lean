import Core

namespace Digit180.Conv
/-- Additive evaluation of a table on the slice of total height 179. -/
noncomputable def slice {R : Type*} [AddCommGroup R] :
    (Fin 180 → Fin 180 → Fin 180 → R) →+ R where
  toFun f := ∑ a, ∑ b, ∑ c, if a.val+b.val+c.val=179 then f a b c else 0
  map_zero' := by simp
  map_add' f g := by
    have hh (P : Prop) [Decidable P] (u v : R) :
        (if P then u+v else 0) = (if P then u else 0)+(if P then v else 0) := by
      split <;> simp
    simp only [Pi.add_apply, hh, Finset.sum_add_distrib]

theorem norm_coefficient_ne_zero (p : ℕ) [Fact p.Prime] (x y z : K p) :
    -3 * Algebra.norm (ZMod p) (vand x y z) ≠ 0 ↔
      p ≠ 3 ∧ x ≠ y ∧ x ≠ z ∧ y ≠ z := by
  have hp := (Fact.out : Nat.Prime p)
  have hz : (3 : ZMod p) = 0 ↔ p = 3 := by
    change ((3 : ℕ) : ZMod p) = 0 ↔ _
    rw [ZMod.natCast_eq_zero_iff]
    exact Nat.dvd_prime_two_le Nat.prime_three hp.two_le
  simp only [ne_eq, mul_eq_zero, neg_eq_zero, hz, Algebra.norm_eq_zero_iff, vand, sub_eq_zero]
  grind

end Digit180.Conv
