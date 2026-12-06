import Mathlib.Algebra.Polynomial.Roots
import Mathlib.FieldTheory.Finite.Basic
import Mathlib.RingTheory.RootsOfUnity.PrimitiveRoots

/-!
# Lemma L4: the two bounds for a nonzero sum

We count ordered pairs of field elements in two cosets of the subgroup of
`M`-th roots of unity. Both coordinate projections are injective on the
solutions, and their images consist of roots of the same polynomial.
-/

open Polynomial

namespace Wave3.L4

variable {p M : ℕ} [Fact p.Prime]

/-- The left coset of the `M`-th roots of unity, viewed in the field. -/
def coset (M : ℕ) (u : (ZMod p)ˣ) : Set (ZMod p) :=
  {x | ∃ w ∈ rootsOfUnity M (ZMod p), x = ((u * w : (ZMod p)ˣ) : ZMod p)}

/-- Cauchy's theorem supplies an element of order `M` in the unit group. -/
theorem card_mu (hM : M.Prime) (hdiv : M ∣ p - 1) :
    Nat.card (rootsOfUnity M (ZMod p)) = M := by
  letI : Fact M.Prime := ⟨hM⟩
  letI : NeZero M := ⟨hM.ne_zero⟩
  have hdiv' : M ∣ Fintype.card (ZMod p)ˣ := by
    simpa only [ZMod.card_units] using hdiv
  obtain ⟨v, hv⟩ := exists_prime_orderOf_dvd_card M hdiv'
  have hprim : IsPrimitiveRoot v M := hv ▸ IsPrimitiveRoot.orderOf v
  rw [Nat.card_eq_fintype_card]
  exact hprim.card_rootsOfUnity'

private theorem mem_coset_iff_pow_eq (hM : 0 < M) {u : (ZMod p)ˣ} {x : ZMod p} :
    x ∈ coset M u ↔ x ^ M = (u : ZMod p) ^ M := by
  constructor
  · rintro ⟨w, hw, rfl⟩
    rw [Units.val_mul, mul_pow, (mem_rootsOfUnity' M w).mp hw, mul_one]
  · intro hx
    have hx0 : x ≠ 0 := by
      intro h
      rw [h, zero_pow hM.ne'] at hx
      exact (pow_ne_zero M u.ne_zero) hx.symm
    let v : (ZMod p)ˣ := Units.mk0 x hx0
    have hv : ((u⁻¹ * v : (ZMod p)ˣ) : ZMod p) ^ M = 1 := by
      rw [Units.val_mul, mul_pow, show (v : ZMod p) = x from rfl, hx, ← mul_pow,
        ← Units.val_mul, inv_mul_cancel, Units.val_one, one_pow]
    refine ⟨u⁻¹ * v, (mem_rootsOfUnity' M _).2 hv, ?_⟩
    rw [mul_inv_cancel_left]
    rfl

private theorem coset_disjoint (hM : 0 < M) {u v : (ZMod p)ˣ}
    (h : coset M u ≠ coset M v) : Disjoint (coset M u) (coset M v) := by
  rw [Set.disjoint_left]
  intro x hx hy
  have hu := (mem_coset_iff_pow_eq hM).mp hx
  have hv := (mem_coset_iff_pow_eq hM).mp hy
  apply h
  ext y
  rw [mem_coset_iff_pow_eq hM, mem_coset_iff_pow_eq hM, hu.symm.trans hv]

/-- The finite set counted by `N(z)`. -/
noncomputable def solutions (A B : Set (ZMod p)) (z : ZMod p) : Finset (ZMod p × ZMod p) := by
  classical
  exact Finset.univ.filter fun w => w.1 ∈ A ∧ w.2 ∈ B ∧ w.1 + w.2 = z

private theorem mem_solutions {A B : Set (ZMod p)} {z : ZMod p} {w : ZMod p × ZMod p} :
    w ∈ solutions A B z ↔ w.1 ∈ A ∧ w.2 ∈ B ∧ w.1 + w.2 = z := by
  classical
  simp [solutions]

private theorem card_image_fst (A B : Set (ZMod p)) (z : ZMod p) :
    ((solutions A B z).image Prod.fst).card = (solutions A B z).card := by
  apply Finset.card_image_of_injOn
  intro a ha b hb hab
  have ha' := (mem_solutions.mp ha).2.2
  have hb' := (mem_solutions.mp hb).2.2
  refine Prod.ext hab (add_left_cancel (a := a.1) ?_)
  change a.1 = b.1 at hab
  calc
    a.1 + a.2 = z := ha'
    _ = b.1 + b.2 := hb'.symm
    _ = a.1 + b.2 := by rw [hab]

private theorem card_image_snd (A B : Set (ZMod p)) (z : ZMod p) :
    ((solutions A B z).image Prod.snd).card = (solutions A B z).card := by
  apply Finset.card_image_of_injOn
  intro a ha b hb hab
  have ha' := (mem_solutions.mp ha).2.2
  have hb' := (mem_solutions.mp hb).2.2
  refine Prod.ext (add_right_cancel (b := a.2) ?_) hab
  change a.2 = b.2 at hab
  calc
    a.1 + a.2 = z := ha'
    _ = b.1 + b.2 := hb'.symm
    _ = b.1 + a.2 := by rw [hab]

private noncomputable def collisionPolynomial (M : ℕ) (z a b : ZMod p) : (ZMod p)[X] :=
  (C z - X) ^ M + X ^ M - C (a + b)

private theorem collisionPolynomial_coeff (hOdd : Odd M) (z a b : ZMod p) (k : ℕ) :
    (collisionPolynomial M z a b).coeff k =
      -((-z) ^ (M - k) * (M.choose k : ZMod p)) +
        (if k = M then 1 else 0) - (if k = 0 then a + b else 0) := by
  have hlin : (C z - X : (ZMod p)[X]) = -(X + C (-z)) := by
    rw [map_neg, neg_add, neg_neg, sub_eq_add_neg, add_comm]
  simp only [collisionPolynomial, hlin, hOdd.neg_pow, coeff_sub, coeff_add, coeff_neg,
    coeff_X_add_C_pow, coeff_X_pow, coeff_C]

private theorem collisionPolynomial_degree (hM : 2 ≤ M) (hOdd : Odd M)
    (hcast : (M : ZMod p) ≠ 0) {z : ZMod p} (hz : z ≠ 0) (a b : ZMod p) :
    (collisionPolynomial M z a b).natDegree = M - 1 ∧ collisionPolynomial M z a b ≠ 0 := by
  have htop : (collisionPolynomial M z a b).coeff (M - 1) = (M : ZMod p) * z := by
    rw [collisionPolynomial_coeff hOdd]
    rw [if_neg (by omega : M - 1 ≠ M), if_neg (by omega : M - 1 ≠ 0),
      Nat.choose_symm (by omega : 1 ≤ M), Nat.choose_one_right, show M - (M - 1) = 1 by omega]
    simp [mul_comm]
  have htop' : (collisionPolynomial M z a b).coeff (M - 1) ≠ 0 := by
    rw [htop]
    exact mul_ne_zero hcast hz
  have hle : (collisionPolynomial M z a b).natDegree ≤ M - 1 := by
    apply natDegree_le_iff_coeff_eq_zero.mpr
    intro k hk
    rw [collisionPolynomial_coeff hOdd]
    by_cases h : k = M
    · subst k
      simp [show M ≠ 0 by omega]
    · have hlt : M < k := by omega
      simp [h, show k ≠ 0 by omega, Nat.choose_eq_zero_of_lt hlt]
  refine ⟨le_antisymm hle (le_natDegree_of_ne_zero htop'), ?_⟩
  intro hzero
  exact htop' (by rw [hzero, coeff_zero])

private theorem eval_collisionPolynomial_reflect (z a b t : ZMod p) :
    (collisionPolynomial M z a b).eval (z - t) =
      (collisionPolynomial M z a b).eval t := by
  simp [collisionPolynomial, sub_sub_cancel, add_comm]

private theorem projection_union_card_le (hM : M.Prime) (hOdd : Odd M) (hdiv : M ∣ p - 1)
    (u v : (ZMod p)ˣ) {z : ZMod p} (hz : z ≠ 0) :
    let S := solutions (coset M u) (coset M v) z
    (S.image Prod.fst ∪ S.image Prod.snd).card ≤ M - 1 := by
  let S := solutions (coset M u) (coset M v) z
  let D := collisionPolynomial M z ((u : ZMod p) ^ M) ((v : ZMod p) ^ M)
  have hp : 2 ≤ p := (Fact.out : p.Prime).two_le
  have hlt : M < p := lt_of_le_of_lt (Nat.le_of_dvd (by omega : 0 < p - 1) hdiv) (by omega)
  have hcast : (M : ZMod p) ≠ 0 := by
    intro h
    exact (not_le_of_gt hlt) (Nat.le_of_dvd hM.pos ((ZMod.natCast_zmod_eq_zero_iff_dvd M p).1 h))
  have ⟨hdeg, hD⟩ := collisionPolynomial_degree hM.two_le hOdd hcast hz
    ((u : ZMod p) ^ M) ((v : ZMod p) ^ M)
  have hroots (w : ZMod p × ZMod p) (hw : w ∈ S) : D.IsRoot w.1 ∧ D.IsRoot w.2 := by
    obtain ⟨hu, hv, hsum⟩ := mem_solutions.mp hw
    have hfst : z - w.2 = w.1 := sub_eq_iff_eq_add.mpr hsum.symm
    have hsnd : D.IsRoot w.2 := by
      have hpowU := (mem_coset_iff_pow_eq hM.pos).mp hu
      have hpowV := (mem_coset_iff_pow_eq hM.pos).mp hv
      simp [IsRoot, D, collisionPolynomial, hfst, hpowU, hpowV]
    refine ⟨?_, hsnd⟩
    change D.eval w.1 = 0
    rw [← hfst]
    exact (eval_collisionPolynomial_reflect (M := M) z _ _ w.2).trans hsnd
  have hsubset : S.image Prod.fst ∪ S.image Prod.snd ⊆ D.roots.toFinset := by
    intro t ht
    rw [Multiset.mem_toFinset, mem_roots hD]
    rcases Finset.mem_union.mp ht with h | h
    · obtain ⟨w, hw, rfl⟩ := Finset.mem_image.mp h
      exact (hroots w hw).1
    · obtain ⟨w, hw, rfl⟩ := Finset.mem_image.mp h
      exact (hroots w hw).2
  exact (Finset.card_le_card hsubset).trans
    (D.roots.toFinset_card_le.trans ((Polynomial.card_roots' D).trans_eq hdeg))

/-- For every nonzero `z`, there are at most `M - 1` ordered pairs. -/
theorem solution_count_le (hM : M.Prime) (hOdd : Odd M) (hdiv : M ∣ p - 1)
    (u v : (ZMod p)ˣ) {z : ZMod p} (hz : z ≠ 0) :
    (solutions (coset M u) (coset M v) z).card ≤ M - 1 := by
  let S := solutions (coset M u) (coset M v) z
  calc
    S.card = (S.image Prod.snd).card := (card_image_snd _ _ _).symm
    _ ≤ (S.image Prod.fst ∪ S.image Prod.snd).card :=
      Finset.card_le_card Finset.subset_union_right
    _ ≤ M - 1 := projection_union_card_le hM hOdd hdiv u v hz

/-- Distinct cosets give at most `(M - 1) / 2` ordered pairs for a nonzero sum. -/
theorem solution_count_le_half_of_ne (hM : M.Prime) (hOdd : Odd M) (hdiv : M ∣ p - 1)
    (u v : (ZMod p)ˣ) {z : ZMod p} (hz : z ≠ 0) (hne : coset M u ≠ coset M v) :
    (solutions (coset M u) (coset M v) z).card ≤ (M - 1) / 2 := by
  let S := solutions (coset M u) (coset M v) z
  have hd := coset_disjoint hM.pos hne
  have himg : Disjoint (S.image Prod.fst) (S.image Prod.snd) := by
    rw [Finset.disjoint_left]
    intro x hx hy
    obtain ⟨a, ha, rfl⟩ := Finset.mem_image.mp hx
    obtain ⟨b, hb, hab⟩ := Finset.mem_image.mp hy
    exact (Set.disjoint_left.mp hd) (mem_solutions.mp ha).1
      (hab ▸ (mem_solutions.mp hb).2.1)
  have h := projection_union_card_le hM hOdd hdiv u v hz
  change (S.image Prod.fst ∪ S.image Prod.snd).card ≤ M - 1 at h
  rw [Finset.card_union_of_disjoint himg, card_image_fst, card_image_snd] at h
  change S.card + S.card ≤ M - 1 at h
  change S.card ≤ (M - 1) / 2
  omega

end Wave3.L4
