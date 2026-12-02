import Contract

namespace Digit180.Conv
open Module
variable (p : ℕ) [Fact p.Prime] (b : Basis (Fin 3) (ZMod p) (K p)) (θ : K p)
def ah (a : AIndex) := topHeight (oa a.1) (oa a.2.1) a.2.2
def bh (a : BIndex) := topHeight (ob a.1) (ob a.2.1) a.2.2
def ch (a : CIndex) := bottomHeight (oc a.1) (oc a.2.1) a.2.2

/-- All elementary, independently chosen options for one fixed assignment of
columns to rows, selected at their actual combined height. -/
noncomputable def orderedAtoms (x y z : K p) : ZMod p :=
  ∑ a : AIndex, ∑ d : BIndex, ∑ c : CIndex,
    if ah a + bh d + ch c = 179 then
      topAtom p b x (oa a.1) (oa a.2.1) 2 a.2.2 *
      topAtom p b y (ob d.1) (ob d.2.1) 1 d.2.2 *
      bottomAtom p θ z (oc c.1) (oc c.2.1) c.2.2 else 0

private theorem trace_int (n : ℤ) (w : K p) :
    Algebra.trace (ZMod p) (K p) ((n : K p)*w) =
      (n : ZMod p)*Algebra.trace (ZMod p) (K p) w := by
  simpa only [zsmul_eq_mul] using map_zsmul (Algebra.trace (ZMod p) (K p)) n w

theorem collect (hb : ∀ i, b i = θ ^ i.val) (x y z : K p) :
    orderedAtoms p b θ x y z =
    Algebra.trace (ZMod p) (K p) (∑ u : D, ∑ v : D,
     if ht u=5 ∧ ht v=5 then ((sg u * sg v : ℤ) : K p) *
       (mon p x (oa u.1) (oa v.1) 2 * mon p y (ob u.2.1) (ob v.2.1) 1 *
         mon p z (oc u.2.2) (oc v.2.2) 0) else 0) := by
  unfold orderedAtoms
  rw [regroup]
  simp only [ah, bh, ch, map_sum]
  apply Finset.sum_congr rfl
  intro u _
  apply Finset.sum_congr rfl
  intro v _
  refine (contract p b θ hb x y z u v).trans ?_
  by_cases h : ht u = 5 ∧ ht v = 5
  · simp only [h.1, h.2, eq_self, and_self, ite_true, trace_int]
  · simp [h]

/-- The finite height window includes every atom in all three rows. -/
theorem all_heights_in_range :
    (∀ a, ah a < 180) ∧ (∀ d, bh d < 180) ∧ (∀ c, ch c < 180) := by decide

/-- Exactly eight indexed triples survive at either lower position. -/
theorem lower_sector_count : (Finset.univ.filter (fun u : D => ht u = 5)).card = 8 := by
  decide

/-- The duplicated zero exponent triple comes from two different choices. -/
theorem lower_zero_duplicates :
    (∀ u : D, (ht u = 5 ∧ (oa u.1).exp = 0 ∧
      (ob u.2.1).exp = 0 ∧ (oc u.2.2).exp = 0) ↔
      u = (0,0,0) ∨ u = (1,0,1)) ∧
    sg (0,0,0) = -1 ∧ sg (1,0,1) = 1 := by decide
end Digit180.Conv
