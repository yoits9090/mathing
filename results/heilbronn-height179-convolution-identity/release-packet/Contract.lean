import Core
import Mathlib.Tactic.Ring

namespace Digit180.Conv
open Module
abbrev AIndex := Fin 4 × Fin 4 × Fin 3
abbrev BIndex := Fin 3 × Fin 3 × Fin 3
abbrev CIndex := Fin 4 × Fin 4 × Fin 5
abbrev Coordinates := Fin 3 × Fin 3 × Fin 5

/-- Move from column assignments grouped by row to assignments grouped by
lower Frobenius position. The coordinate indices remain independent. -/
def rowEquiv : (D × D × Coordinates) ≃ (AIndex × BIndex × CIndex) where
  toFun := fun ⟨u,v,i,j,s⟩ =>
    ((u.1,v.1,i), (u.2.1,v.2.1,j), (u.2.2,v.2.2,s))
  invFun := fun ⟨a,b,c⟩ =>
    ((a.1,b.1,c.1),(a.2.1,b.2.1,c.2.1),(a.2.2,b.2.2,c.2.2))
  left_inv := fun _ => rfl
  right_inv := fun _ => rfl

theorem regroup {R : Type*} [AddCommMonoid R] (f : AIndex → BIndex → CIndex → R) :
    (∑ a, ∑ b, ∑ c, f a b c) =
    ∑ u : D, ∑ v : D, ∑ i : Fin 3, ∑ j : Fin 3, ∑ s : Fin 5,
      f (u.1,v.1,i) (u.2.1,v.2.1,j) (u.2.2,v.2.2,s) := by
  have e := rowEquiv.sum_comp (fun t : AIndex × BIndex × CIndex => f t.1 t.2.1 t.2.2)
  simp only [Fintype.sum_prod_type, rowEquiv, Equiv.coe_fn_mk] at e ⊢
  exact e.symm

private theorem ht_bound : ∀ u : D, ht u < 11 := by decide

theorem selected (u v : D) (i j : Fin 3) (s : Fin 5) :
    topHeight (oa u.1) (oa v.1) i + topHeight (ob u.2.1) (ob v.2.1) j +
      bottomHeight (oc u.2.2) (oc v.2.2) s = 179 ↔
    i.val+j.val=s.val ∧ ht u=5 ∧ ht v=5 := by
  have e := target_sector i j s ⟨ht u, ht_bound u⟩ ⟨ht v, ht_bound v⟩
  simp only [ht, topHeight, bottomHeight, Nat.mul_add] at e ⊢
  omega

private theorem pick {R : Type*} [AddCommMonoid R] (i j : Fin 3) (f : Fin 5 → R) :
    ∑ s : Fin 5, (if i.val+j.val=s.val then f s else 0) =
      f ⟨i.val+j.val, by omega⟩ := by
  let k : Fin 5 := ⟨i.val+j.val, by omega⟩
  have hh (s : Fin 5) : i.val+j.val=s.val ↔ s=k := by
    rw [Fin.ext_iff]; dsimp [k]; exact eq_comm
  simp_rw [hh]
  simp [k]

variable (p : ℕ) [Fact p.Prime] (b : Basis (Fin 3) (ZMod p) (K p)) (θ : K p)
theorem contract (hb : ∀ i, b i = θ ^ i.val) (x y z : K p) (u v : D) :
    (∑ i : Fin 3, ∑ j : Fin 3, ∑ s : Fin 5,
      if topHeight (oa u.1) (oa v.1) i + topHeight (ob u.2.1) (ob v.2.1) j +
        bottomHeight (oc u.2.2) (oc v.2.2) s = 179 then
        topAtom p b x (oa u.1) (oa v.1) 2 i * topAtom p b y (ob u.2.1) (ob v.2.1) 1 j *
        bottomAtom p θ z (oc u.2.2) (oc v.2.2) s else 0) =
    if ht u=5 ∧ ht v=5 then
      ((sg u * sg v : ℤ) : ZMod p) * Algebra.trace (ZMod p) (K p)
        (mon p x (oa u.1) (oa v.1) 2 * mon p y (ob u.2.1) (ob v.2.1) 1 *
         mon p z (oc u.2.2) (oc v.2.2) 0)
    else 0 := by
  simp_rw [selected]
  by_cases huv : ht u = 5 ∧ ht v = 5
  · simp only [huv, and_true, ite_true]
    simp_rw [pick]
    rw [coordinate_trace p b θ hb]
    simp only [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i _
    apply Finset.sum_congr rfl
    intro j _
    simp only [topAtom, bottomAtom, sg, Int.cast_mul]
    ring
  · simp [huv]
end Digit180.Conv
