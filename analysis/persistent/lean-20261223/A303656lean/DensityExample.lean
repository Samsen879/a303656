module

public import A303656lean.DensityZero
public import A303656lean.PSExample
public import A303656lean.MomentExample
public import A303656lean.ExtensionExample

/-! The local threshold at 120 and independent finite tests of the input
conditions. The restricted panel is the existing two-prime example. -/

@[expose] public noncomputable section

namespace AC.Small

open Finset Filter Real Limit

theorem threshold120 (hc : Corr.Chamizo2022) :
    0 < low ∧ H.real (small 120 low) = 1/30 ∧
    limsup window atTop ≤ 1/30 + (C - π^2*(107/96))/low^2 := by
  have h := I4a_of_Chamizo hc 120 low_pos
  rw [small120.1,show second 120 = _ from profinite120.2.2.2] at h
  exact ⟨low_pos,small120.1,h⟩

set_option maxRecDepth 4096 in
set_option maxHeartbeats 800000 in
theorem rate32 : (∀ n ∈ Icc 2 32, 0 < W n) ∧ initialRate 32 = 0 ∧ window 16 = 0 := by
  have hr : ∀ n ∈ Icc 2 32, ∃ a ∈ range 6, ∃ b ∈ range 6, ∃ i ∈ range 4, ∃ j ∈ range 3,
      n = a^2 + b^2 + 3^i + 5^j := by decide +kernel
  have hw : ∀ n ∈ Icc 2 32, 0 < W n := by
    intro n hn
    obtain ⟨a,_,b,_,i,_,j,_,he⟩ := hr n hn
    exact (W_pos (mem_Icc.mp hn).1).mpr ⟨a,b,i,j,he⟩
  have hz (s : Finset ℕ) (hs : ∀ n ∈ s, n ≤ 32) : countOn IntCRT.exceptional s = 0 := by
    classical
    rw [countOn,card_eq_zero]
    apply eq_empty_iff_forall_notMem.mpr
    intro n hn
    obtain ⟨h,h'⟩ := mem_filter.mp hn
    exact (hw n (mem_Icc.mpr ⟨h'.1,hs n h⟩)).ne' ((W_zero h'.1).mpr h')
  refine ⟨hw,?_,?_⟩
  · rw [initialRate,rateOn,hz _ (fun _ h => (mem_Icc.mp h).2),Nat.cast_zero,zero_div]
  rw [window,windowOn,hz _ (fun _ h => (mem_Icc.mp h).2),Nat.cast_zero,zero_div]

theorem finite_inputs :
    7 ∈ Tail.psPrimes 7 5 ∧ ((Tail.psPrimes 7 5).card:ℝ) ≤ 2 * Tail.psMain 7 5 ∧
    (1:ℝ)^(-(1/96:ℝ))*|Corr.E 1 1| ≤ 16 * Corr.branches 1 1 ∧
    (∀ c z, Avoids c both z) ∧
    (∀ A : ZMod 120, 0 < Local.f 120 A.val) ∧
    empirical (fun n => (W n)^2) 2 = 93/8 ∧ initialRate 32 = 0 := by
  exact ⟨ps_seven.2.1,ps_seven.2.2.2.1,correlation_one.2.2.1,
    fun c z => restricted_tail.2.2 c _ z rfl,fun A => positive120 A.val,
    mixed2.1,rate32.2.1⟩

end AC.Small
