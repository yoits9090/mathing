import Core
import Mathlib.Tactic.Ring

namespace Digit180.Conv
open Module
open scoped BigOperators

noncomputable def sectorTerm (p : ℕ) [Fact p.Prime] (x y z : K p) (u : D) : K p :=
  if ht u = 5 then ((sg u : ℤ) : K p) *
    x ^ (oa u.1).exp * y ^ (ob u.2.1).exp * z ^ (oc u.2.2).exp else 0

noncomputable def sectorSum (p : ℕ) [Fact p.Prime] (x y z : K p) : K p :=
  ∑ u : D, sectorTerm p x y z u

noncomputable def topShift (p : ℕ) [Fact p.Prime] (x y : K p) : K p :=
  (x ^ (p ^ 2)) ^ 2 * (y ^ (p ^ 2))

private theorem mon_split (p : ℕ) [Fact p.Prime] (x : K p)
    (a d : OptionTerm) (top : ℕ) :
    mon p x a d top =
      x ^ a.exp * (x ^ p) ^ d.exp * (x ^ (p ^ 2)) ^ top := by
  unfold mon
  have htop : top * p ^ 2 = p ^ 2 * top := Nat.mul_comm _ _
  rw [htop]
  simp only [pow_add, pow_mul]

private theorem pair_summand (p : ℕ) [Fact p.Prime] (x y z : K p)
    (u v : D) :
    (if ht u = 5 ∧ ht v = 5 then ((sg u * sg v : ℤ) : K p) *
      (mon p x (oa u.1) (oa v.1) 2 *
        mon p y (ob u.2.1) (ob v.2.1) 1 *
        mon p z (oc u.2.2) (oc v.2.2) 0) else 0) =
      sectorTerm p x y z u * sectorTerm p (x ^ p) (y ^ p) (z ^ p) v *
        topShift p x y := by
  by_cases hu : ht u = 5 <;> by_cases hv : ht v = 5
  · simp [sectorTerm, topShift, hu, hv, mon_split]
    ring_nf
  · simp [sectorTerm, hu, hv]
  · simp [sectorTerm, hu, hv]
  · simp [sectorTerm, hu, hv]

private theorem double_sector_factor (p : ℕ) [Fact p.Prime]
    (x y z : K p) :
    (∑ u : D, ∑ v : D,
      if ht u = 5 ∧ ht v = 5 then ((sg u * sg v : ℤ) : K p) *
        (mon p x (oa u.1) (oa v.1) 2 *
          mon p y (ob u.2.1) (ob v.2.1) 1 *
          mon p z (oc u.2.2) (oc v.2.2) 0) else 0) =
      sectorSum p x y z * sectorSum p (x ^ p) (y ^ p) (z ^ p) *
        topShift p x y := by
  calc
    _ = ∑ u : D, ∑ v : D,
        sectorTerm p x y z u * sectorTerm p (x ^ p) (y ^ p) (z ^ p) v *
          topShift p x y := by
      apply Finset.sum_congr rfl
      intro u hu
      apply Finset.sum_congr rfl
      intro v hv
      exact pair_summand p x y z u v
    _ = (∑ u : D, sectorTerm p x y z u) *
        (∑ v : D, sectorTerm p (x ^ p) (y ^ p) (z ^ p) v) *
          topShift p x y := by
      calc
        _ = ∑ u : D,
            (∑ v : D,
              sectorTerm p x y z u * sectorTerm p (x ^ p) (y ^ p) (z ^ p) v) *
              topShift p x y := by
          apply Finset.sum_congr rfl
          intro u hu
          rw [← Finset.sum_mul]
        _ = (∑ u : D,
            ∑ v : D,
              sectorTerm p x y z u * sectorTerm p (x ^ p) (y ^ p) (z ^ p) v) *
              topShift p x y := by
          rw [← Finset.sum_mul]
        _ = (∑ u : D, sectorTerm p x y z u) *
            (∑ v : D, sectorTerm p (x ^ p) (y ^ p) (z ^ p) v) *
              topShift p x y := by
          rw [Fintype.sum_mul_sum]

theorem sectorSum_eq_vand (p : ℕ) [Fact p.Prime] (x y z : K p) :
    sectorSum p x y z = vand x y z := by
  unfold sectorSum sectorTerm ht sg oa ob oc
  simp [Fintype.sum_prod_type, Fin.sum_univ_succ, first, second, third]
  unfold vand
  <;> ring

theorem sector_factor (p : ℕ) [Fact p.Prime] (x y z : K p) :
    (∑ u : D, ∑ v : D,
      if ht u = 5 ∧ ht v = 5 then ((sg u * sg v : ℤ) : K p) *
        (mon p x (oa u.1) (oa v.1) 2 *
          mon p y (ob u.2.1) (ob v.2.1) 1 *
          mon p z (oc u.2.2) (oc v.2.2) 0) else 0) =
      vand x y z * (vand x y z) ^ p *
        ((x ^ (p ^ 2)) ^ 2 * (y ^ (p ^ 2))) := by
  rw [double_sector_factor, sectorSum_eq_vand, sectorSum_eq_vand]
  have hfrob : vand (x ^ p) (y ^ p) (z ^ p) = (vand x y z) ^ p := by
    simpa only [pow_one] using vand_frob p x y z 1
  rw [hfrob]
  unfold topShift
  rfl

end Digit180.Conv
