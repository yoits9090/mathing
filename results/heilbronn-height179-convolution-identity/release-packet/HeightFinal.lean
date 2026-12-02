import Core
namespace Digit180.Conv
def grouped {R I : Type*} [Fintype I] [CommSemiring R] (h : I → ℕ) (f : I → R) (t : Fin 180) :=
  ∑ i, if h i=t.val then f i else 0
private theorem group3 {R I J K : Type*} [Fintype I] [Fintype J] [Fintype K] [CommSemiring R]
    (hA : I → ℕ) (hB : J → ℕ) (hC : K → ℕ) (f : I → R) (g : J → R) (k : K → R)
    (i j l : Fin 180) :
    grouped hA f i * grouped hB g j * grouped hC k l =
      ∑ a, ∑ b, ∑ c, if hA a=i.val ∧ hB b=j.val ∧ hC c=l.val then f a*g b*k c else 0 := by
  classical
  unfold grouped
  rw [Fintype.sum_mul_sum]
  simp only [Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro a _
  apply Finset.sum_congr rfl
  intro b _
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro c _
  split_ifs <;> simp_all

private theorem sum_swap_blocks {R I J K A B C : Type*} [AddCommMonoid R]
    [Fintype I] [Fintype J] [Fintype K] [Fintype A] [Fintype B] [Fintype C]
    (f : I → J → K → A → B → C → R) :
    (∑ i, ∑ j, ∑ k, ∑ a, ∑ b, ∑ c, f i j k a b c) =
     ∑ a, ∑ b, ∑ c, ∑ i, ∑ j, ∑ k, f i j k a b c := by
  let g (u : I × J × K) (v : A × B × C) := f u.1 u.2.1 u.2.2 v.1 v.2.1 v.2.2
  have h : (∑ u, ∑ v, g u v) = ∑ v, ∑ u, g u v := Finset.sum_comm
  simpa only [Fintype.sum_prod_type, g] using h
private theorem pickCoord {R : Type*} [AddCommMonoid R] (n : ℕ) (hn : n < 180)
    (f : Fin 180 → R) :
    (∑ t : Fin 180, if n = t.val then f t else 0) = f ⟨n,hn⟩ := by
  have e (t : Fin 180) : (n = t.val) ↔ t = ⟨n, hn⟩ := by rw [Fin.ext_iff]; exact eq_comm
  simp_rw [e]
  simp

private theorem height_kronecker {R : Type*} [AddCommMonoid R] (a b c : ℕ) (x : R) :
    (∑ i : Fin 180, ∑ j : Fin 180, ∑ k : Fin 180,
      if i.val+j.val+k.val=179 ∧ a=i.val ∧ b=j.val ∧ c=k.val then x else 0) =
      if a+b+c=179 then x else 0 := by
  by_cases h : a+b+c=179
  · have eqv (i j k : Fin 180) :
        (i.val+j.val+k.val=179 ∧ a=i.val ∧ b=j.val ∧ c=k.val) ↔
        a=i.val ∧ b=j.val ∧ c=k.val := by omega
    simp_rw [eqv]
    have sep (i j k : Fin 180) :
        (if a=i.val ∧ b=j.val ∧ c=k.val then x else 0) =
        (if c=k.val then (if b=j.val then (if a=i.val then x else 0) else 0) else 0) := by
      split_ifs <;> simp_all
    simp_rw [sep, pickCoord c (by omega), pickCoord b (by omega), pickCoord a (by omega)]
    simp [h]
  · have empty (i j k : Fin 180) : ¬(i.val+j.val+k.val=179 ∧ a=i.val ∧ b=j.val ∧ c=k.val) := by omega
    simp [empty,h]
private theorem extract {R : Type*} [AddCommMonoid R] {I : Type*} [Fintype I] (P : Prop) [Decidable P] (v : I → R) :
      (if P then ∑ r, v r else 0) = ∑ r, if P then v r else 0 := by
    by_cases hh : P <;> simp [hh]
private theorem combine {R : Type*} [AddCommMonoid R] (P Q : Prop) [Decidable P] [Decidable Q] (v : R) :
      (if P then (if Q then v else 0) else 0) = if P ∧ Q then v else 0 := by
    by_cases h : P <;> simp [h]
theorem grouped_convolution {R : Type*} [CommSemiring R]
    {I J L : Type*} [Fintype I] [Fintype J] [Fintype L]
    (hA : I → ℕ) (hB : J → ℕ) (hC : L → ℕ)
    (f : I → R) (g : J → R) (k : L → R) :
    (∑ t₁ : Fin 180, ∑ t₂ : Fin 180, ∑ t₃ : Fin 180,
      if t₁.val + t₂.val + t₃.val = 179 then
        grouped hA f t₁ * grouped hB g t₂ * grouped hC k t₃ else 0) =
    (∑ a : I, ∑ b : J, ∑ c : L,
      if hA a + hB b + hC c = 179 then f a * g b * k c else 0) := by
  classical
  simp only [group3, extract, combine]
  rw [sum_swap_blocks]
  simp_rw [height_kronecker]

open Module
/-- The first 180-position row is the grouped sum over its actual options. -/
theorem topRow_first_grouped (p : ℕ) [Fact p.Prime]
    (b : Basis (Fin 3) (ZMod p) (K p)) (x : K p) (top : ℕ) (t : Fin 180) :
    topRow p b first top t x =
      grouped
        (fun q : Fin 4 × Fin 4 × Fin 3 => topHeight (oa q.1) (oa q.2.1) q.2.2)
        (fun q => topAtom p b x (oa q.1) (oa q.2.1) top q.2.2) t := by
  classical
  simp [topRow, grouped, Fintype.sum_prod_type, Fin.sum_univ_succ, oa, topAtom, topHeight, mon, first, List.flatMap, List.map, add_assoc]

/-- The second 180-position row is the grouped sum over its actual options. -/
theorem topRow_second_grouped (p : ℕ) [Fact p.Prime]
    (b : Basis (Fin 3) (ZMod p) (K p)) (x : K p) (top : ℕ) (t : Fin 180) :
    topRow p b second top t x =
      grouped
        (fun q : Fin 3 × Fin 3 × Fin 3 => topHeight (ob q.1) (ob q.2.1) q.2.2)
        (fun q => topAtom p b x (ob q.1) (ob q.2.1) top q.2.2) t := by
  classical
  simp [topRow, grouped, Fintype.sum_prod_type, Fin.sum_univ_succ, ob, topAtom, topHeight, mon, second, List.flatMap, List.map, add_assoc]

end Digit180.Conv
