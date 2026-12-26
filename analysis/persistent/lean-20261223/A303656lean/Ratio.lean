module

public import A303656lean.DivisorPair

/-! SHAPES (Y3) and the finite-cutoff equivalence P-NTAIL-113. -/

@[expose] public noncomputable section

namespace AC.Ratio

open Finset Grid

def outer (M q : ℕ) (C : Shape → ℕ → ℝ) (s t : Shape) (u v : ℕ) :=
  Gamma s t q u v *
    ∑ d ∈ clean M (joint s t q) q,
      J d * X M q C s (joint s t q) u d * X M q C t (joint s t q) v d

def Y3pair (M q : ℕ) (C : Shape → ℕ → ℝ) (s t : Shape) :=
  ∑ u ∈ smooth M (joint s t q), ∑ v ∈ smooth M (joint s t q),
    outer M q C s t u v

def Y3 (M : ℕ) (C : Shape → ℕ → ℝ) :=
  ∑ q ∈ heads M, κ (schedC q) * ∑ s ∈ shapes M, ∑ t ∈ shapes M, Y3pair M q C s t

theorem outer_nonneg {M q u v : ℕ} {s t : Shape} (hs : s.reduced) (ht : t.reduced)
    (hq : q ∈ heads M) (hu : u ∈ smooth M (joint s t q)) (hv : v ∈ smooth M (joint s t q))
    {c : Grid → ℝ} (hc : ∀ A, 0 ≤ c A) :
    0 ≤ outer M q (count c) s t u v := by
  have h := joint_free s t (mem_heads.mp hq).1
  refine mul_nonneg (Gamma_pos s t q (odd_pos (mem_smooth.mp hu).1)
    (odd_pos (mem_smooth.mp hv).1)).le (sum_nonneg fun d hd => ?_)
  have hj : 0 < J d := J_pos (odd_pos (mem_clean.mp hd).1)
  exact mul_nonneg (mul_nonneg hj.le (X_nonneg hs hq h hu hc d)) (X_nonneg ht hq h hv hc d)

theorem outer_eq {M q u v : ℕ} {s t : Shape}
    (hu : u ∈ smooth M (joint s t q)) (hv : v ∈ smooth M (joint s t q))
    (C : Shape → ℕ → ℝ) :
    outer M q C s t u v =
      ∑ z ∈ clean M (joint s t q) q, ∑ w ∈ clean M (joint s t q) q,
        Gamma s t q (u*z) (v*w) * W M q C s (u*z) * W M q C t (v*w) := by
  rw [outer,X_expansion,mul_sum]
  apply sum_congr rfl
  intro z hz
  rw [mul_sum]
  apply sum_congr rfl
  intro w hw
  rw [Gamma_split hu hv hz hw]
  ring

theorem Y3pair_eq (M : ℕ) {q : ℕ} (hq : q.Prime) (C : Shape → ℕ → ℝ) (s t : Shape) :
    Y3pair M q C s t = pairCost M q C s t := by
  rw [pairCost_split hq,Y3pair]
  exact sum_congr rfl fun _ hu => sum_congr rfl fun _ hv => outer_eq hu hv C

theorem Y3_eq (M : ℕ) (c : Grid → ℝ) :
    Y3 M (count c) = cellBill (cells M) c := by
  rw [cellBill_shapes,Y3]
  exact sum_congr rfl fun q hq => congrArg (_ * ·)
    (sum_congr rfl fun s _ => sum_congr rfl fun t _ =>
      Y3pair_eq M (mem_heads.mp hq).1 (count c) s t)

theorem Y3_finite {M : ℕ} {V : Panel} (hv : ∀ p ∈ V, p.grid.D ≤ M) :
    Y3 M (count (multiplicity V)) = tailBill V := by
  rw [Y3_eq,group_cells hv]

theorem native_count (L : ℕ) : native L = count (E1 L) := by
  funext s n
  by_cases hn : 0 < n
  · exact Shape.Y1 s L hn
  have e : n = 0 := by omega
  simp [e,native,count,Shape.C,Shape.Y1set,Shape.entries]

theorem Y3_native (L M : ℕ) :
    Y3 M (native L) = tailBill (jointCut L M) := by
  rw [native_count,Y3_eq,jointCut_bill,E1_eq]

theorem Y3_mono (L : ℕ) : Monotone (fun M => Y3 M (native L)) := by
  intro M N h
  simp only [Y3_native]
  apply tailBill_mono
  intro p hp
  obtain ⟨hl,hm⟩ := mem_jointCut.mp hp
  exact mem_jointCut.mpr ⟨hl,hm.trans h⟩

def RatioCondition (L : ℕ) (b : ℝ) := ∀ M : ℕ, 1 ≤ M → Y3 M (native L) ≤ b

theorem P113 (L : ℕ) (b : ℝ) : TailBound L b ↔ RatioCondition L b := by
  rw [tail_iff_joint,RatioCondition]
  simp only [Y3_native,jointCut_bill]

theorem T_iff_ratio :
    TailCondition ↔ RatioCondition (10^7) (11/250) := by
  rw [TailCondition,show (44:ℝ) / 1000 = 11 / 250 by norm_num]
  exact P113 _ _

end AC.Ratio
