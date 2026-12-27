module

public import A303656lean.Profile120

/-! Verification of the q=120 benchmark using the proved finite formula. -/

@[expose] public noncomputable section

namespace AC.Small

open Local Finset

set_option maxHeartbeats 1800000 in
set_option maxRecDepth 4096 in
theorem raw120 :
    (∀ x : ZMod 120, 56 ≤ num120 x.val ∧
      (num120 x.val = 56 ↔ x.val ∈ ({50,70,80,100} : Finset ℕ))) ∧
    (∑ x : ZMod 120, num120 x.val) = 14400 ∧
    (∑ x : ZMod 120, (num120 x.val)^2) = 1926000 := by
  decide

theorem minimum120 (x : ZMod 120) :
    7/15 ≤ F 120 x.val ∧ (F 120 x.val = 7/15 ↔ x.val ∈ ({50,70,80,100} : Finset ℕ)) := by
  rw [F120,← (raw120.1 x).2]
  have hn : (56:ℝ) ≤ (num120 x.val:ℝ) := by exact_mod_cast (raw120.1 x).1
  have he : (num120 x.val:ℝ) = 56 ↔ num120 x.val = 56 := by norm_cast
  rw [← he]
  constructor
  · linarith
  constructor <;> intro h <;> linarith

theorem moments120 :
    avg (fun x : ZMod 120 => F 120 x.val) = 1 ∧
    avg (fun x : ZMod 120 => (F 120 x.val)^2) = 107/96 := by
  simp only [avg,F120,div_pow,← sum_div_by,ZMod.card,← Nat.cast_pow,← Nat.cast_sum,
    raw120.2.1,raw120.2.2]
  norm_num

theorem positive120 (A : ℤ) : 0 < f 120 A := by
  have he : (A:ZMod 120) = (((A:ZMod 120).val:ℤ):ZMod 120) := by
    rw [Int.cast_natCast,ZMod.natCast_zmod_val]
  rw [f_congr he,f]
  exact mul_pos Real.pi_pos (lt_of_lt_of_le (by norm_num) (minimum120 _).1)

theorem witness120 :
    f 120 50 = Real.pi * (7/15) ∧ f 120 (-70) = f 120 50 ∧
    ∃ x y : ℕ, ∀ p ∈ Nat.primeFactors 120, 0 < factor p (Nat.factorization 120 p) 50 x y := by
  refine ⟨?_,f_congr (by decide),(f_pos_iff ..).mp (positive120 50)⟩
  rw [f,F120,check50]
  norm_num

end AC.Small
