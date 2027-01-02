module

public import A303656lean.AlmostAll
public import A303656lean.DensityExample
public import A303656lean.OutputExample
public import A303656lean.LemmaExample

/-! Explicit tests of the weak interface, of the support law on the
class 50 mod 120 and of the finite inputs to the last implications. -/

@[expose] public noncomputable section

namespace AC.Small

open Tail Limit Real Finset MeasureTheory

theorem weak_instance :
    WeakBound 50 2 ∧ 7 ∈ psPrimes 7 5 ∧
    ((psPrimes 7 5).card:ℝ) ≤ 50 * (256 * 7 * log 5 / (log 7)^2) ∧
    PrimeTail (witnessB 50 2) ∧ A2 := by
  exact ⟨weak_bound,ps_seven.2.1,weak_bound 7 (by norm_num) 5 (by norm_num) ps_seven.1
    (by norm_num),primeTail_of_weak (by norm_num) weak_bound,A2_of_H_PS H_PS_proved⟩

theorem checked_tail :
    shell (log 5) 7 = 0 ∧ (1:ℝ)/7 ≤ 38400 * gap (log 5) 0 ∧
    (∑ p ∈ ({7,31,257} : Finset ℕ), 1/(p:ℝ)) = 9983/55769 ∧
    (9983:ℝ)/55769 ≤ 38400 := by
  have he : (∑ p ∈ ({7,31,257} : Finset ℕ), 1/(p:ℝ)) = 9983/55769 := by norm_num
  have hn : exp (log 5) = ↑(0+5:ℕ) := by rw [exp_log (by norm_num)]; norm_num
  have hb := all_bands (log_pos (by norm_num)) hn (k := 0) {7} (by
    intro p hp
    obtain rfl := mem_singleton.mp hp
    exact ⟨small_B.1 7 (by decide),band7.1⟩)
  exact ⟨band7.1,by simpa using hb,he,he.symm.le.trans (primeTail 0 _ small_B.1)⟩

theorem support120 :
    H.real (cylinder 120 50) = 1/120 ∧ rho.real (cylinder 120 50) = 7/1800 ∧
    0 < H (cylinder 120 50 ∩ K) ∧ H (zeroSet ∩ (cylinder 120 50 ∩ K)) = 0 ∧
    (∀ a : ZMod 120, 0 < Local.f 120 a.val) ∧ (POS ↔ Local.LP) := by
  have hn : rho (cylinder 120 50) ≠ 0 := by
    intro h
    have ht := law120.1
    rw [measureReal_def,h] at ht
    norm_num at ht
  have hh : 0 < H.restrict K (cylinder 120 50) :=
    pos_of_ne_zero fun h => hn (support_equiv.2 h)
  rw [Measure.restrict_apply' K_measurable] at hh
  refine ⟨profinite120.1,law120.1,hh,?_,fun a => positive120 a.val,POS_iff_LP_unconditional⟩
  refine measure_mono_null ?_ (A2_iff_zero_on_support.mp A2_unconditional)
  exact fun _ h => ⟨h.1,h.2.2⟩

theorem almost_inputs :
    (1:ℝ)^(-(1/96:ℝ))*|Corr.E 1 1| ≤ 16 * Corr.branches 1 1 ∧
    |Corr.E 1 1| ≤ 16 * (1:ℝ)^(3/4:ℝ) ∧
    (∀ c z, oldCharge (ambient (initial 7 ∪ afterCut 7 both)) c z
      (initial 7) (afterCut 7 both) schedC (78/100) ≤ 798137/1000000) ∧
    tailBill (afterCut 7 both) < 44/1000 ∧
    (∀ c z, Avoids c both z) ∧ (∀ a : ZMod 120, 0 < Local.f 120 a.val) ∧
    (∀ n ∈ Icc 2 32, 0 < W n) ∧ initialRate 32 = 0 := by
  exact ⟨correlation_one.2.2.1,by norm_num [correlation_one.2.1],
    restricted_tail.1,restricted_tail.2.1,fun c z => restricted_tail.2.2 c _ z rfl,
    fun a => positive120 a.val,rate32.1,rate32.2.1⟩

end AC.Small
