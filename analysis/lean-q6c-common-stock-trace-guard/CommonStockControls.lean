import CommonStockRecovery

namespace CommonStockControls

open CommonStockRecovery SignedStockWindow

/-- The full common gcd is 15. The common stock gcd is only 5.
The raw factors allocate the third power of 5 as 2+1. -/
theorem raw_inputs :
    (675:Int)*16665 = 1375*8181 ∧
    (1375:Int) = 5^3*11 ∧ Int.gcd 1375 8181 = 1 ∧ Int.gcd 13 (1375*8181) = 1 ∧
    Int.gcd 675 16665 = 15 ∧ commonStock 675 16665 1375 = 5 ∧
    ExactPower 5 2 675 ∧ ExactPower 5 1 16665 := by
  refine ⟨by decide,by decide,by decide,by decide,by decide,by unfold commonStock; decide,
    ⟨27,by decide,by decide⟩,⟨3333,by decide,by decide⟩⟩

theorem raw_trace_guard :
    (Int.gcd (7890*7890) 1375 : Int) = commonStock 675 16665 1375 * commonStock 675 16665 1375 :=
  trace_gcd_stock_of_stock_unit (d := 675) (t := 16665) (N := 8181) (k := 13)
    (by decide) (by decide) (by decide) (by decide) (by decide)

theorem normalized_trace_unit : Int.gcd 1578 55 = 1 := by
  obtain ⟨_,d₁,t₁,H₁,hd,ht,hh,_,hu⟩ :=
    peel_from_guard (d := 675) (t := 16665) (k := 13) (H := 1375)
      (by decide) raw_trace_guard
  have hc : commonStock 675 16665 1375 = 5 := by unfold commonStock; decide
  rw [hc] at hd ht hh
  have he : d₁ = 135 := by omega
  have hf : t₁ = 3333 := by omega
  have hg : H₁ = 55 := by omega
  simpa [he,hf,hg] using hu

theorem exact_power_cut :
    ((5:Int)^1 ∣ commonStock 675 16665 1375) ∧
    ¬ ((5:Int)^2 ∣ commonStock 675 16665 1375) ∧
    ¬ ((3:Int) ∣ commonStock 675 16665 1375) := by
  refine ⟨(power_guard (p := 5) raw_trace_guard 1).mpr ⟨by decide,by decide⟩,?_,?_⟩
  · intro h
    exact (by decide : ¬(5:Int)^(2+2) ∣ 1375) ((power_guard (p := 5) raw_trace_guard 2).mp h).2
  · intro h
    exact (by decide : ¬(3:Int) ∣ 1375) (support_guard.mp h).2.2

def window (rawHi : Int) : List Int :=
  ClippedCRT.clip 2063 (stockPeriod 5 11)
    (ClippedCRT.lowIndex 0 5 9496) (ClippedCRT.highIndex 0 5 rawHi)

theorem correct_window :
    window 26004 = [2063,5088] ∧
    (window 26004).filter (fun v => decide ((3:Int)^3 ∣ v-1578)) = [5088] ∧
    (window 26004).filter (fun v => decide ((3:Int)^3 ∣ v+1578)) = [] := by decide

private theorem stock_good : StockSigns 5 11 1578 449955 2517 5088 :=
  stock_forward (d := 135) (t := 3333) (by decide) (by decide) (by decide) (by decide)

private theorem pass_3_good : Strong .plus 3 5088 1578 :=
  strong_of_factor (d := 135) (t := 3333) .plus (by decide)

theorem bounded_example :
    ∃ d t : Int, d = 675 ∧ t = 16665 ∧ d*t = 1375*8181 ∧ commonStock d t 1375 = 5 := by
  have hDepth : ExactPower 3 1 1578 := ⟨526,by decide,by decide⟩
  have hStock : stockPeriod 5 11 ∣ residual 1578 5088 449955 :=
    stock_residual (by decide) (by decide) (by decide) (by decide) stock_good
  have h3 : (3:Int)^(3+1) ∣ residual 1578 5088 449955 :=
    Int.dvd_sub (branch_power hDepth (by decide) pass_3_good) (by decide)
  obtain ⟨hL,hU⟩ := physical_error_bounds (a := 2390084) (b := 2590084)
    (T := 1578) (V := 5088) (S := 449955) (by decide) (by decide) (by decide) (by decide)
  obtain ⟨d,t,_,_,hT,hV,hS,hc⟩ := bounded_stock_lift (H₁ := 55) (W := 200000)
    hStock h3 hL hU (by unfold stockPeriod; decide) (by decide) (by decide) (by decide) (by decide)
    (by decide : 0 < (5:Int)) (by decide : 0 < (1375:Int)) (by decide) (by decide)
    (by decide : Int.gcd 1375 8181 = 1) (by decide) (by decide)
  exact ⟨d,t,by omega,by omega,hS,hc⟩

private theorem stock_bad : StockSigns 5 11 1578 449955 2517 2128638 := by
  unfold StockSigns center
  decide

private theorem pass_3_bad : Strong .plus 3 2128638 1578 := by
  unfold Strong near
  decide

/-- The widened physical window contains both candidates in the same
joined class. The false candidate even has an exact integer inverse,
but its product differs from the required product. -/
theorem widened_window_failure :
    5088 ∈ window 10643194 ∧ 2128638 ∈ window 10643194 ∧
    StockSigns 5 11 1578 449955 2517 2128638 ∧ Strong .plus 3 2128638 1578 ∧
    Weak .plus 1 2128638 1578 ∧
    (26:Int) ∣ 2128638-1578 ∧ (2:Int) ∣ 2128638+1578 ∧
    (245025:Int) ∣ residual 1578 2128638 449955 ∧
    (245025:Int) ≤ residual 1578 2128638 449955 ∧
    residual 1578 2128638 449955 = 4531073847300 ∧
    ¬ ∃ d t : Int, (1578:Int) = t-13*d ∧ (2128638:Int) = t+13*d ∧ d*t = 449955 := by
  have hMem {v : Int} (hLo : 9496 ≤ (5:Int)*v) (hHi : (5:Int)*v ≤ 10643194)
      (hStock : StockSigns 5 11 1578 449955 2517 v) : v ∈ window 10643194 := by
    have hRoot : StockSigns 5 11 1578 449955 2517 2063 := by unfold StockSigns center; decide
    exact (all_scaled_lifts (by decide : 0 < (5:Int)) (by unfold stockPeriod; decide) hRoot).mpr
      ⟨hLo,hHi,hStock⟩
  refine ⟨hMem (by decide) (by decide) stock_good,hMem (by decide) (by decide) stock_bad,
    stock_bad,pass_3_bad,weak_depth ⟨526,by decide,by decide⟩ (by decide) pass_3_bad,
    by decide,by decide,?_,?_,?_,?_⟩
  · unfold residual
    decide
  · unfold residual
    decide
  · unfold residual
    decide
  · rintro ⟨d,t,hT,hV,hProduct⟩
    have hd : d = 81810 := by omega
    have ht : t = 1065108 := by omega
    rw [hd,ht] at hProduct
    exact (by decide : (81810:Int)*1065108 ≠ 449955) hProduct

theorem missing_unitary_guard :
    (5:Int)*70 = 5*70 ∧ Int.gcd 13 (5*70) = 1 ∧ Int.gcd 5 70 ≠ 1 ∧
    (Int.gcd ((70-13*5)*(70-13*5)) 5 : Int) ≠ commonStock 5 70 5 * commonStock 5 70 5 := by
  unfold commonStock
  decide

theorem missing_coefficient_guard :
    (1:Int)*26 = 13*2 ∧ Int.gcd 13 2 = 1 ∧ Int.gcd 13 (1*26) ≠ 1 ∧
    (Int.gcd ((26-13*1)*(26-13*1)) 13 : Int) ≠ commonStock 1 26 13 * commonStock 1 26 13 := by
  unfold commonStock
  decide

theorem coefficient_may_share_complement :
    Int.gcd 13 ((5:Int)*260) ≠ 1 ∧
    (Int.gcd (195*195) 25 : Int) = commonStock 5 260 25 * commonStock 5 260 25 := by
  refine ⟨by decide, ?_⟩
  exact trace_gcd_stock_of_stock_unit (d := 5) (t := 260) (k := 13) (N := 52)
    (by decide) (by decide) (by decide) (by decide) (by decide)

end CommonStockControls

#print axioms CommonStockControls.raw_inputs
#print axioms CommonStockControls.raw_trace_guard
#print axioms CommonStockControls.exact_power_cut
#print axioms CommonStockControls.correct_window
#print axioms CommonStockControls.bounded_example
#print axioms CommonStockControls.widened_window_failure
#print axioms CommonStockControls.missing_unitary_guard
#print axioms CommonStockControls.missing_coefficient_guard
#print axioms CommonStockControls.coefficient_may_share_complement
#print axioms CommonStockControls.normalized_trace_unit
