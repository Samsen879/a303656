module

public import A303656lean.Conditional

/-! Squaring a union bound, including the diagonal and both orders of every
distinct pair. The law may come from a larger family of past targets. -/

@[expose] public noncomputable section

namespace AC

open Function Finset
open scoped Classical

variable {I : Type*} [DecidableEq I]

theorem square_decomp (R : Finset I) (f : I → ℝ) :
    (∑ p ∈ R, f p) ^ 2 = (∑ p ∈ R, f p ^ 2) +
      ∑ p ∈ R, ∑ q ∈ R.erase p, f p * f q := by
  rw [sq, sum_mul, ← sum_add_distrib]
  apply sum_congr rfl
  intro p hp
  rw [mul_sum, sq]
  exact (add_sum_erase R (fun q => f p * f q) hp).symm

omit [DecidableEq I] in
theorem union_bit_le (R : Finset I) (F : I → Prop) :
    bit (∃ p ∈ R, F p) ≤ ∑ p ∈ R, bit (F p) := by
  by_cases h : ∃ p ∈ R, F p
  · rw [bit_of h]
    obtain ⟨p, hp, he⟩ := h
    exact (bit_of he).ge.trans (single_le_sum (f := fun p => bit (F p))
      (fun _ _ => bit_nonneg _) hp)
  · rw [bit_not_of h]
    exact sum_nonneg fun _ _ => bit_nonneg _

variable {ι : Type*} [LinearOrder ι] [Fintype ι]
  {G : ι → Type*} [∀ i, Fintype (G i)] [∀ i, Nonempty (G i)]
  {B : ι → Point G → Prop} {δ : ι → ℝ}

def fracAt (k : ι) (A : Point G → Prop) (x : Point G) : ℝ :=
  avg (fun y : G k => bit (A (update x k y)))

def hitUnion (R : Finset I) (F : I → Point G → Prop) (x : Point G) : Prop :=
  ∃ p ∈ R, F p x

omit [DecidableEq I] [Fintype ι] [∀ i, Nonempty (G i)] in
theorem frac_union (k : ι) (R : Finset I) (F : I → Point G → Prop) (x : Point G) :
    fracAt k (hitUnion R F) x ≤ ∑ p ∈ R, fracAt k (F p) x := by
  unfold fracAt hitUnion
  rw [← avg_sum R (fun p y => bit (F p (update x k y)))]
  exact avg_mono fun y => union_bit_le R (fun p => F p (update x k y))

omit [Fintype ι] [∀ i, Nonempty (G i)] in
theorem frac_nonneg (k : ι) (A : Point G → Prop) (x : Point G) : 0 ≤ fracAt k A x :=
  avg_nonneg fun _ => bit_nonneg _

theorem avg_frac (k : ι) (A : Point G → Prop) :
    avg (fracAt k A) = avg (fun x => bit (A x)) :=
  avg_resample k (fun x => bit (A x))

/-- This version keeps the exact mean of each product, as in D-CRIT (5). -/
def phi (δ : ι → ℝ) (R : Finset I) (J : I → Finset ι)
    (τ : I → Point G → ℝ) (w : I → ℝ) : ℝ :=
  (∑ p ∈ R, infl δ (J p) * univ.sup' univ_nonempty (τ p) * w p) +
  ∑ p ∈ R, ∑ q ∈ R.erase p, infl δ (J p ∪ J q) * avg (fun x => τ p x * τ q x)

theorem second_le_phi (hb : Adapted B) (hd : Schedule δ) (S : Finset ι) (R : Finset I)
    (J : I → Finset ι) (τ : I → Point G → ℝ) (w : I → ℝ) (a : Point G → ℝ)
    (hs : ∀ p ∈ R, J p ⊆ S)
    (hdep : ∀ p ∈ R, DependsOn (τ p) (↑(J p) : Set ι))
    (hn : ∀ p ∈ R, ∀ x, 0 ≤ τ p x)
    (hw : ∀ p ∈ R, avg (τ p) ≤ w p)
    (ha : ∀ x, 0 ≤ a x) (hcover : ∀ x, a x ≤ ∑ p ∈ R, τ p x) :
    E B δ S (fun x => a x ^ 2) ≤ phi δ R J τ w := by
  calc
    _ ≤ E B δ S (fun x => (∑ p ∈ R, τ p x) ^ 2) := by
      apply E_mono B hd
      intro x
      rw [sq, sq]
      exact mul_self_le_mul_self (ha x) (hcover x)
    _ ≤ _ := by
      simp_rw [fun x => square_decomp R (fun p => τ p x)]
      rw [E_add, E_sum B δ S R (fun p x => τ p x ^ 2),
        E_sum B δ S R (fun p x => ∑ q ∈ R.erase p, τ p x * τ q x)]
      apply add_le_add
      · apply sum_le_sum
        intro p hp
        let u := univ.sup' univ_nonempty (τ p)
        have hsup (x) : τ p x ≤ u := le_sup' _ (mem_univ x)
        have hu := (hn p hp (Classical.arbitrary (Point G))).trans (hsup _)
        have hh : DependsOn (fun x => τ p x ^ 2) (↑(J p) : Set ι) := by
          intro x y e
          exact congrArg (· ^ 2) (hdep p hp e)
        refine (inflate hb hd (hs p hp) hh (fun _ => sq_nonneg _)).trans ?_
        rw [mul_assoc]
        apply mul_le_mul_of_nonneg_left _ (infl_pos hd _).le
        simp only [sq]
        exact avg_mul_bound (hn p hp) hu hsup (hw p hp)
      · apply sum_le_sum
        intro p hp
        rw [E_sum B δ S (R.erase p) (fun q x => τ p x * τ q x)]
        apply sum_le_sum
        intro q hq
        have hq' := (mem_erase.mp hq).2
        apply inflate hb hd (union_subset (hs p hp) (hs q hq'))
        · intro x y e
          have ep := hdep p hp (x := x) (y := y) (fun j hj => e j (mem_union_left _ hj))
          have eq := hdep q hq' (x := x) (y := y) (fun j hj => e j (mem_union_right _ hj))
          exact congrArg₂ (· * ·) ep eq
        · exact fun x => mul_nonneg (hn p hp x) (hn q hq' x)

/-- D-CRIT (9) as a finite sum over an arbitrary round. -/
def psi (δ : ι → ℝ) (R : Finset I) (J : I → Finset ι)
    (w L : I → ℝ) (C : I → I → ℝ) : ℝ :=
  (∑ p ∈ R, infl δ (J p) * w p / L p) +
  ∑ p ∈ R, ∑ q ∈ R.erase p, infl δ (J p ∪ J q) * C p q

theorem phi_le_psi (hd : Schedule δ) (R : Finset I) (J : I → Finset ι)
    (τ : I → Point G → ℝ) (w W L : I → ℝ) (C : I → I → ℝ)
    (hn : ∀ p ∈ R, ∀ x, 0 ≤ τ p x)
    (hw : ∀ p ∈ R, 0 ≤ w p ∧ w p ≤ W p)
    (ht : ∀ p ∈ R, ∀ x, τ p x ≤ 1 / L p)
    (hc : ∀ p ∈ R, ∀ q ∈ R, q ≠ p → avg (fun x => τ p x * τ q x) ≤ C p q) :
    phi δ R J τ w ≤ psi δ R J W L C := by
  apply add_le_add
  · apply sum_le_sum
    intro p hp
    have hsup : univ.sup' univ_nonempty (τ p) ≤ 1 / L p :=
      sup'_le _ _ (fun x _ => ht p hp x)
    have hu := (hn p hp (Classical.arbitrary (Point G))).trans (ht p hp _)
    rw [mul_assoc, mul_div_assoc, ← one_div_mul_eq_div]
    exact mul_le_mul_of_nonneg_left (mul_le_mul hsup (hw p hp).2 (hw p hp).1 hu)
      (infl_pos hd _).le
  · apply sum_le_sum
    intro p hp
    apply sum_le_sum
    intro q hq
    obtain ⟨hne, hq'⟩ := mem_erase.mp hq
    exact mul_le_mul_of_nonneg_left (hc p hp q hq' hne) (infl_pos hd _).le

theorem union_second (hb : Adapted B) (hd : Schedule δ) (k : ι) (R : Finset I)
    (J : I → Finset ι) (F : I → Point G → Prop) (W L : I → ℝ) (C : I → I → ℝ)
    (hs : ∀ p ∈ R, J p ⊆ past k)
    (hj : ∀ p ∈ R, DependsOn (fracAt k (F p)) (↑(J p) : Set ι))
    (hw : ∀ p ∈ R, avg (fun x => bit (F p x)) ≤ W p)
    (ht : ∀ p ∈ R, ∀ x, fracAt k (F p) x ≤ 1 / L p)
    (hc : ∀ p ∈ R, ∀ q ∈ R, q ≠ p →
      avg (fun x => fracAt k (F p) x * fracAt k (F q) x) ≤ C p q) :
    E B δ (past k) (fun x => fracAt k (hitUnion R F) x ^ 2) ≤ psi δ R J W L C := by
  let τ := fun p => fracAt k (F p)
  have hn : ∀ p ∈ R, ∀ x, 0 ≤ τ p x := fun p _ => frac_nonneg k (F p)
  have hm : ∀ p ∈ R, avg (τ p) ≤ W p := fun p hp => (avg_frac _ _).trans_le (hw p hp)
  have hW : ∀ p ∈ R, 0 ≤ W p ∧ W p ≤ W p :=
    fun p hp => ⟨(avg_nonneg (hn p hp)).trans (hm p hp), le_rfl⟩
  exact (second_le_phi hb hd (past k) R J τ W _ hs hj hn hm (frac_nonneg _ _)
    (frac_union k R F)).trans (phi_le_psi hd R J τ W W L C hn hW ht hc)

end AC
