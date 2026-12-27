module

public import A303656lean.Rankin
public import A303656lean.ExactOrders
public import A303656lean.T9

/-! Lane A2 Lemma 8 at base 5 and its consequences. The sole external
input here is the finite-range count PS02. The large constant is a
witness for uniformity, not a computational estimate. -/

@[expose] public noncomputable section

namespace AC.Tail

open Finset Real Local Limit
open scoped Classical

theorem far_high {n : ℕ} (hL : 1 ≤ log (↑(n+5:ℕ))) (s : Finset ℕ)
    (hs : ∀ p ∈ s, goodPrime n p ∧
      exp (4*log (↑(n+5:ℕ))*log (log (↑(n+5:ℕ)))) < axis p 5) :
    ∑ p ∈ s, 1/(p:ℝ) ≤ 3648 * exp 28 := by
  let f (p : ℕ) := axis p 5
  rw [← sum_fiberwise_of_maps_to (fun p hp => mem_image_of_mem f hp)]
  have h : ∀ t ∈ s.image f,
      exp (4*log (↑(n+5:ℕ))*log (log (↑(n+5:ℕ)))) < t ∧ ∀ p ∈ t.primeFactors, p ≤ n+5 := by
    intro t ht
    obtain ⟨p,hp,rfl⟩ := mem_image.mp ht
    exact ⟨(hs p hp).2,fun l he => (Precision.primes_iff.mp ((hs p hp).1.2.2 he)).2⟩
  refine le_trans ?_ (smooth_rankin (by omega : 1 < n+5) hL _ h)
  apply sum_le_sum
  intro t ht
  have ht' := Nat.cast_pos.mp ((exp_pos _).trans (h t ht).1)
  exact exact_reciprocals ht' _ fun p hp => ⟨(hs p (mem_filter.mp hp).1).1,(mem_filter.mp hp).2⟩

def largeCharge (A : ℝ) := 768 * A + (3 + 3648 * exp 28)

theorem large_tail_weak {A x₀ : ℝ} {n : ℕ} (ha : 0 < A) (hps : WeakBound A x₀)
    (hl : exp 10 ≤ log (↑(n+5:ℕ))) (hx : x₀ ≤ ↑(n+5:ℕ))
    (s : Finset ℕ) (hs : ∀ p ∈ s, goodPrime n p) :
    ∑ p ∈ s, 1/(p:ℝ) ≤ largeCharge A := by
  let L := log (↑(n+5:ℕ))
  let z := 4*L*log L
  have he : exp L = ↑(n+5:ℕ) := exp_log (by positivity)
  have hL : 1 ≤ L := (one_le_exp_iff.mpr (by norm_num : (0:ℝ) ≤ 10)).trans hl
  rw [largeCharge,← sum_filter_add_sum_filter_not _ (fun p : ℕ => log p ≤ 8*L*log L)]
  refine add_le_add (weak_near ha hps hl he (hx.trans_eq he.symm) _ ?_) ?_
  · exact fun p hp => ⟨hs p (mem_filter.mp hp).1,(mem_filter.mp hp).2⟩
  rw [← sum_filter_add_sum_filter_not _ (fun p => (axis p 5:ℝ) ≤ exp z)]
  apply add_le_add
  · apply far_low (n := n) (z := z)
    intro p hp
    obtain ⟨hu,hv⟩ := mem_filter.mp hp
    obtain ⟨hw,hr⟩ := mem_filter.mp hu
    have h := hs p hw
    refine ⟨h,?_,hv⟩
    rw [← lt_log_iff_exp_lt (Nat.cast_pos.mpr h.1.pos)]
    dsimp only [z]
    linarith
  apply far_high hL
  intro p hp
  obtain ⟨hu,hv⟩ := mem_filter.mp hp
  exact ⟨hs p (mem_filter.mp hu).1,lt_of_not_ge hv⟩

theorem large_tail {A x₀ : ℝ} {n : ℕ} (ha : 0 < A) (hps : PSBound A x₀)
    (hl : exp 10 ≤ log (↑(n+5:ℕ))) (hx : x₀ ≤ ↑(n+5:ℕ))
    (s : Finset ℕ) (hs : ∀ p ∈ s, goodPrime n p) :
    ∑ p ∈ s, 1/(p:ℝ) ≤ largeCharge A := by
  exact large_tail_weak ha (weak_of_bound ha hps) hl hx s hs

/-- Round a single auxiliary threshold upward. For smaller y the extra
strip costs at most 1+log(Y) by the harmonic sum over all integers. -/
def anchor (x₀ : ℝ) : ℕ := ⌈max x₀ (exp (exp 10))⌉₊

def witnessB (A x₀ : ℝ) := 1 + log (↑(anchor x₀+5:ℕ)) + largeCharge A

theorem primeTail_of_weak {A x₀ : ℝ} (ha : 0 < A) (hps : WeakBound A x₀) :
    PrimeTail (witnessB A x₀) := by
  intro n s hs
  let m := max n (anchor x₀)
  have h₁ : max x₀ (exp (exp 10)) ≤ (↑(m+5:ℕ):ℝ) :=
    (Nat.le_ceil _).trans (Nat.cast_le.mpr
      ((le_max_right n (anchor x₀)).trans (Nat.le_add_right _ _)))
  have hx := (le_max_left _ _).trans h₁
  have hl := (le_log_iff_exp_le (by positivity : 0 < (↑(m+5:ℕ):ℝ))).mpr
    ((le_max_right _ _).trans h₁)
  rw [witnessB,← sum_filter_add_sum_filter_not _ (· ≤ anchor x₀+5)]
  refine add_le_add (Romanoff.harmonic_upper (by push_cast; linarith) ?_)
    (large_tail_weak ha hps hl hx _ ?_)
  · intro p hp
    obtain ⟨he,ht⟩ := mem_filter.mp hp
    exact ⟨(hs p he).1.pos,Nat.cast_le.mpr ht⟩
  intro p hp
  obtain ⟨he,ht⟩ := mem_filter.mp hp
  obtain ⟨hr,hg,hh⟩ := hs p he
  refine ⟨hr,by unfold m; omega,?_⟩
  exact hh.trans (Precision.primes_mono (le_max_left _ _))

theorem primeTail_of_bound {A x₀ : ℝ} (ha : 0 < A) (hps : PSBound A x₀) :
    PrimeTail (witnessB A x₀) := by
  exact primeTail_of_weak ha (weak_of_bound ha hps)

theorem primeTail_of_H_PS (h : H_PS) : ∃ B, PrimeTail B := by
  obtain ⟨A,ha,x₀,hps⟩ := h
  exact ⟨witnessB A x₀,primeTail_of_weak ha hps⟩

theorem A2_of_H_PS (h : H_PS) : A2 := by
  obtain ⟨_,hb⟩ := primeTail_of_H_PS h
  exact A2_of_L8 hb

theorem primeTail_of_PS02 (h : PS02) : ∃ B, PrimeTail B := by
  obtain ⟨A,ha,x₀,hps⟩ := h
  exact ⟨witnessB A x₀,primeTail_of_bound ha hps⟩

theorem A2_of_PS02 (h : PS02) : A2 := by
  obtain ⟨_,hb⟩ := primeTail_of_PS02 h
  exact A2_of_L8 hb

theorem POS_iff_LP_of_PS02 (h : PS02) : POS ↔ LP :=
  POS_iff_LP (A2_of_PS02 h).2

end AC.Tail
