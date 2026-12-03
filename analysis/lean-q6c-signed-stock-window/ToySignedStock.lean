import SignedStockWindow

namespace ToySignedStock

open SignedStockWindow

theorem raw_stock :
    (1715 : Int) = 5*7^3 ∧ 1715 = 35*49 ∧ 1715 = 7^2*35 ∧
    (12363435 : Int) = 7^2*252315 ∧ 252315 = (5*7)*(3^4*89) ∧
    Int.gcd 1715 7209 = 1 ∧ Int.gcd 1715 26 = 1 ∧
    Int.gcd 35 49 = 7 ∧ Int.gcd 7 35 = 7 ∧
    Int.gcd (798^2) 1715 = 49 ∧ Int.gcd (116382^2) 1715 = 49 := by decide

theorem raw_depths :
    ExactPower 7 1 945 ∧ ExactPower 7 2 13083 ∧
    ExactPower 7 1 105 ∧ ExactPower 7 2 117747 :=
  ⟨⟨135,by decide,by decide⟩,⟨267,by decide,by decide⟩,
   ⟨15,by decide,by decide⟩,⟨2403,by decide,by decide⟩⟩

theorem raw_pairs :
    (945 : Int)*13083 = 12363435 ∧ (105 : Int)*117747 = 12363435 ∧
    (798 : Int) = 13083-13*945 ∧ (25368 : Int) = 13083+13*945 ∧
    (116382 : Int) = 117747-13*105 ∧ (119112 : Int) = 117747+13*105 ∧
    Int.gcd (Int.gcd 945 13083 : Int) 1715 = 7 ∧
    Int.gcd (Int.gcd 105 117747 : Int) 1715 = 7 ∧
    Int.gcd 945 1715 = 35 ∧ Int.gcd 105 1715 = 35 := by decide

theorem actual_3_depths :
    ExactPower 3 3 135 ∧ ExactPower 3 1 1869 ∧
    ExactPower 3 1 15 ∧ ExactPower 3 3 16821 :=
  ⟨⟨5,by decide,by decide⟩,⟨623,by decide,by decide⟩,
   ⟨5,by decide,by decide⟩,⟨623,by decide,by decide⟩⟩

def lifts (r lo hi : Int) : List Int :=
  ClippedCRT.clip r (stockPeriod 5 7)
    (ClippedCRT.lowIndex 0 7 lo) (ClippedCRT.highIndex 0 7 hi)

def survivors (sg : Branch) (T r lo hi : Int) : List Int :=
  (lifts r lo hi).filter (fun v => decide ((3:Int)^3 ∣ near sg v T))

theorem period_and_inverses :
    stockPeriod 5 7 = 1225 ∧ (Int.lcm (stockPeriod 5 7) (3^3) : Int) = 33075 ∧
    (1225 : Int) ∣ 114*634-1 ∧ (1225 : Int) ∣ 16626*526-1 := by
  unfold stockPeriod
  decide

theorem root_plus : StockSigns 5 7 114 252315 634 1174 := by
  unfold StockSigns center
  decide

theorem root_minus : StockSigns 5 7 16626 252315 526 1091 := by
  unfold StockSigns center
  decide

theorem scaled_cuts :
    ClippedCRT.lowIndex 0 7 15394 = 2200 ∧ ClippedCRT.highIndex 0 7 26011 = 3715 ∧
    ClippedCRT.lowIndex 0 7 109138 = 15592 ∧ ClippedCRT.highIndex 0 7 119755 = 17107 := by
  decide

theorem both_windows :
    lifts 1174 15394 26011 = [2399,3624] ∧
    lifts 1091 109138 119755 = [15791,17016] ∧
    survivors .plus 114 1174 15394 26011 = [3624] ∧
    survivors .minus 16626 1091 109138 119755 = [17016] ∧
    survivors .minus 114 1174 15394 26011 = [] ∧
    survivors .plus 16626 1091 109138 119755 = [] := by decide

theorem deep_plus : Strong .plus 3 3624 114 :=
  strong_of_factor (d := 135) (t := 1869) .plus (by decide)

theorem deep_minus : Strong .minus 3 17016 16626 :=
  strong_of_factor (d := 15) (t := 16821) .minus (by decide)

theorem shallow_signs : Weak .plus 1 3624 114 ∧ Weak .minus 1 17016 16626 :=
  ⟨weak_depth ⟨38,by decide,by decide⟩ (by decide) deep_plus,
   weak_depth ⟨5542,by decide,by decide⟩ (by decide) deep_minus⟩

theorem plus_stock : StockSigns 5 7 114 252315 634 3624 :=
  stock_forward (d := 135) (t := 1869) (by decide) (by decide) (by decide) (by decide)

theorem minus_stock : StockSigns 5 7 16626 252315 526 17016 :=
  stock_forward (d := 15) (t := 16821) (by decide) (by decide) (by decide) (by decide)

theorem plus_unique {v : Int} (hv : v ∈ lifts 1174 15394 26011) (h3 : Strong .plus 3 v 114) :
    v = 3624 := by
  obtain ⟨hlo,hhi,hs⟩ := (all_scaled_lifts (by decide : 0 < (7:Int))
    (by unfold stockPeriod; decide) root_plus).mp hv
  exact unique_stock_branch (lo := 2200) (hi := 3715) (by omega) (by omega)
    (by decide) (by decide) hs plus_stock h3 deep_plus (by unfold stockPeriod; decide)

theorem minus_unique {v : Int} (hv : v ∈ lifts 1091 109138 119755)
    (h3 : Strong .minus 3 v 16626) : v = 17016 := by
  obtain ⟨hlo,hhi,hs⟩ := (all_scaled_lifts (by decide : 0 < (7:Int))
    (by unfold stockPeriod; decide) root_minus).mp hv
  exact unique_stock_branch (lo := 15592) (hi := 17107) (by omega) (by omega)
    (by decide) (by decide) hs minus_stock h3 deep_minus (by unfold stockPeriod; decide)

theorem endpoint_and_unit_period :
    lifts 1174 25368 25368 = [3624] ∧ lifts 1174 25367 25367 = [] ∧
    ClippedCRT.clip 0 (stockPeriod 1 1)
      (ClippedCRT.lowIndex 0 2 (-5)) (ClippedCRT.highIndex 0 2 5) = [-2,-1,0,1,2] := by
  decide

theorem both_exact :
    (135 : Int)*1869 = 252315 ∧ (15 : Int)*16821 = 252315 ∧
    (26 : Int) ∣ 3624-114 ∧ (2 : Int) ∣ 3624+114 ∧
    (26 : Int) ∣ 17016-16626 ∧ (2 : Int) ∣ 17016+16626 ∧
    residual 114 3624 252315 = 0 ∧ residual 16626 17016 252315 = 0 := by
  unfold residual
  decide

theorem plus_full_S :
    ∃ d t e k : Int, 0 < d ∧ 0 < t ∧ 114 = t-13*d ∧ 3624 = t+13*d ∧ d*t = 252315 ∧
      d = 5*e ∧ t = 7*k ∧ e*k = 7209 ∧
      (Int.gcd d (5*7) : Int) = 5 ∧ (Int.gcd t (5*7) : Int) = 7 := by
  exact recover_exact_stock (δ := 1) (a := 0) (b := 30000)
    (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
    (by decide) (by decide) plus_stock ⟨38,by decide,by decide⟩ (by decide) deep_plus
    (by decide) (by decide) (by decide) (by decide) (by decide)
    (by unfold stockPeriod; decide) (by decide) (by decide) (by decide) (by decide)

theorem weak_alone :
    StockSigns 5 7 114 252315 634 7299 ∧ Weak .plus 1 7299 114 ∧
    ¬Strong .plus 3 7299 114 := by
  refine ⟨?_,⟨2471,by decide,by decide⟩,?_⟩
  · unfold StockSigns center
    decide
  · unfold Strong near
    decide

theorem local_false_stock : StockSigns 5 7 114 252315 634 863574 := by
  unfold StockSigns center
  decide

theorem local_false_deep : Strong .plus 3 863574 114 := by
  unfold Strong near
  decide

/-- Alter the window upper endpoint. The local tests continue to pass
at a distinct address even with the two literal recovery divisibilities. -/
theorem local_false :
    15394 ≤ (7:Int)*863574 ∧ (7:Int)*863574 ≤ 6045018 ∧
    StockSigns 5 7 114 252315 634 863574 ∧ Strong .plus 3 863574 114 ∧
    Weak .plus 1 863574 114 ∧ (26:Int) ∣ 863574-114 ∧ (2:Int) ∣ 863574+114 ∧
    (99225:Int) ∣ residual 114 863574 252315 ∧ residual 114 863574 252315 = 745746920100 ∧
    residual 114 863574 252315 ≠ 0 := by
  refine ⟨by decide,by decide,local_false_stock,local_false_deep,
    weak_depth ⟨38,by decide,by decide⟩ (by decide) local_false_deep,
    by decide,by decide,?_,?_,?_⟩ <;> (unfold residual; decide)

end ToySignedStock

#print axioms ToySignedStock.raw_stock
#print axioms ToySignedStock.raw_depths
#print axioms ToySignedStock.raw_pairs
#print axioms ToySignedStock.actual_3_depths
#print axioms ToySignedStock.period_and_inverses
#print axioms ToySignedStock.scaled_cuts
#print axioms ToySignedStock.both_windows
#print axioms ToySignedStock.shallow_signs
#print axioms ToySignedStock.plus_unique
#print axioms ToySignedStock.minus_unique
#print axioms ToySignedStock.endpoint_and_unit_period
#print axioms ToySignedStock.both_exact
#print axioms ToySignedStock.weak_alone
#print axioms ToySignedStock.local_false
#print axioms ToySignedStock.plus_full_S
