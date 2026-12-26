module

public import A303656lean.SieveResult

/-! SHAPES §2: summing single endpoints in one direction. -/

@[expose] public noncomputable section

namespace AC.Ratio

open Finset Grid

def direction (M q : ℕ) (c : Grid → ℝ) (s t : Shape) :=
  ∑ A ∈ band M q s, c A * Y5array M q (count c) A t

theorem direction_eq {M q : ℕ} {s t : Shape} (hs : s.reduced) (ht : t.reduced)
    (hq : q ∈ heads M) (c : Grid → ℝ) :
    direction M q c s t = κ (schedC q) * pairCost M q (count c) s t := by
  rw [direction,pairCost_eq hs ht hq,mul_sum]
  apply sum_congr rfl
  intro A _
  rw [array_eq_Y5,Y5_finite ht hq,mul_sum,mul_sum,mul_sum]
  exact sum_congr rfl fun _ _ => by ring

theorem direction_comm {M q : ℕ} {s t : Shape} (hs : s.reduced) (ht : t.reduced)
    (hq : q ∈ heads M) (c : Grid → ℝ) :
    direction M q c s t = direction M q c t s := by
  rw [direction_eq hs ht hq,direction_eq ht hs hq,pairCost_eq hs ht hq,
    pairCost_eq ht hs hq,sum_comm]
  exact congrArg (_ * ·) (sum_congr rfl fun A _ => sum_congr rfl fun B _ => by
    rw [core_comm,mul_comm (c B)])

theorem directions {M q : ℕ} {s t : Shape} (hs : s.reduced) (ht : t.reduced)
    (hq : q ∈ heads M) (c : Grid → ℝ) :
    (∑ ij ∈ ({(s,t),(t,s)} : Finset (Shape × Shape)), direction M q c ij.1 ij.2) =
      (if s = t then 1 else 2) * direction M q c s t := by
  by_cases h : s = t
  · subst t
    simp
  · have hn : (s,t) ∉ ({(t,s)} : Finset (Shape × Shape)) := by simp [h]
    rw [sum_insert hn,sum_singleton,ite_eq_right h,two_mul,direction_comm ht hs hq]

theorem via_array (M : ℕ) (c : Grid → ℝ) :
    (∑ q ∈ heads M, ∑ s ∈ shapes M, ∑ t ∈ shapes M, direction M q c s t) =
      cellBill (cells M) c := by
  rw [cellBill_shapes]
  refine sum_congr rfl fun q hq => ?_
  rw [mul_sum]
  refine sum_congr rfl fun s hs => ?_
  rw [mul_sum]
  exact sum_congr rfl fun t ht => direction_eq (mem_shapes.mp hs).1 (mem_shapes.mp ht).1 hq c

end AC.Ratio
