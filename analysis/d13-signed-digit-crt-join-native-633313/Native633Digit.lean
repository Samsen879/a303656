import SignedDigitCRT
import NativeF34Data
import StockDigitData

namespace Native633Digit

open SignedDigitCRT JointReceiverCut ReceiverReconstruction
open NativeF34Data (A S B g U N F G)

set_option maxHeartbeats 4000000
set_option maxRecDepth 4096
set_option exponentiation.threshold 100000

def receiver : Receiver := ⟨A,S,B,g,U⟩
def H : Int := F*G
def Q : Int := N/StockDigitData.E
def T : Int := 1430394
def input : Input := rawInput receiver T
def modulus : Int := rootMod (Nat.lcm 4913 323)
def kDigit : Int := 2199001

theorem original_stock_projection :
    StockDigitData.E = StockDigitData.baseDenominator*633313 ∧
    N = StockDigitData.E*Q ∧
    S = g*H*N ∧
    StockDigitData.u = StockDigitData.p*StockDigitData.partner ∧
    StockDigitData.uLo ≤ StockDigitData.u ∧ StockDigitData.u ≤ StockDigitData.uHi ∧
    StockDigitData.stride ∣ StockDigitData.u-StockDigitData.uLo ∧
    StockDigitData.eLo ≤ StockDigitData.E*StockDigitData.u ∧
    StockDigitData.E*StockDigitData.u ≤ StockDigitData.eHi ∧
    (StockDigitData.E*StockDigitData.u)%32 = 17 := by
  unfold H Q
  decide

theorem native_modular_trace_and_stock_boundary :
    modulus = 2427022 ∧
    Cong modulus (StockDigitData.u*kDigit) Q ∧
    Cong modulus (g*kDigit-13*H*StockDigitData.E*StockDigitData.u) T ∧
    N%(StockDigitData.E*StockDigitData.u) = StockDigitData.reportedRemainder ∧
    ¬ (StockDigitData.E*StockDigitData.u ∣ N) := by
  unfold Cong modulus Q H kDigit T rootMod
  decide

theorem neither_projected_factor_in_owner31 :
    Int.gcd StockDigitData.p StockDigitData.owner31 = 1 ∧
    Int.gcd StockDigitData.partner StockDigitData.owner31 = 1 := by decide

theorem pinned_local_lift :
    (StockDigitData.u*StockDigitData.u*input.radL)%4913 = 1156 ∧
    (StockDigitData.u*StockDigitData.u*input.radM)%4913 = 2643 := by
  unfold input rawInput receiver Receiver.sigma TwoRadicand.lower TwoRadicand.upper T
  decide

def leftBad : Label := ⟨2346,2164,4906,2255,2215,2736⟩
def rightBad : Label := ⟨6766,4296,228,40,22,118⟩

/-- The lower label agrees while the upper sign differs. Each local
label passes its own test on the same stock quotient projection. -/
theorem rejects_mixed_upper_sign :
    At 4913 input leftBad ∧ At 323 input rightBad ∧
    leftBad.L%442 = 136 ∧ rightBad.L%442 = 136 ∧
    leftBad.M%442 = 396 ∧ rightBad.M%442 = 318 ∧
    leftBad.a%17 = 10 ∧ rightBad.a%17 = 7 ∧
    ¬ ∃ v : Label, AgreeAt 4913 v leftBad ∧ AgreeAt 323 v rightBad ∧ At 93347 input v := by
  refine ⟨?_,?_,by decide,by decide,by decide,by decide,by decide,by decide,?_⟩
  · unfold At Cong
    decide
  · unfold At Cong
    decide
  · intro h
    have hBad := (glue_iff.mp h).2.2
    exact (by unfold Compatible Cong; decide : ¬Compatible 4913 323 leftBad rightBad) hBad

def merged : Label := ⟨24888,2164,92473,13526,19555,69784⟩
def leftGood : Label := reduceLabel 4913 merged
def rightGood : Label := reduceLabel 323 merged

theorem same_label_digits :
    leftGood = ⟨24888,2164,4039,3700,4816,1002⟩ ∧
    rightGood = ⟨8092,2164,95,283,175,16⟩ ∧
    AgreeAt 4913 merged leftGood ∧ AgreeAt 323 merged rightGood := by
  unfold leftGood rightGood merged reduceLabel AgreeAt Cong rootMod
  decide

theorem exact_combined_local_survivor :
    At 93347 input merged ∧
    (24888,2164) ∈ shortlist 93347 (project 93347 receiver T) := by
  have h1 : At 4913 input leftGood := by unfold At Cong; decide
  have h2 : At 323 input rightGood := by unfold At Cong; decide
  have hL : AgreeAt 4913 leftGood merged := by unfold AgreeAt Cong; decide
  have hR : AgreeAt 323 rightGood merged := by unfold AgreeAt Cong; decide
  have hf : At 93347 input merged := (at_lcm_iff 4913 323 input merged).mpr
    ⟨transport_labels hL h1,transport_labels hR h2⟩
  refine ⟨hf,?_⟩
  have hMem := project_member (by decide) hf
  change (merged.L%(rootMod 93347:Int),merged.M%(rootMod 93347:Int)) ∈
    shortlist 93347 (reduceInput 93347 (rawInput receiver T)) at hMem
  rw [← project_eq] at hMem
  exact hMem

end Native633Digit

#print axioms Native633Digit.original_stock_projection
#print axioms Native633Digit.native_modular_trace_and_stock_boundary
#print axioms Native633Digit.pinned_local_lift
#print axioms Native633Digit.rejects_mixed_upper_sign
#print axioms Native633Digit.same_label_digits
#print axioms Native633Digit.exact_combined_local_survivor
#print axioms Native633Digit.neither_projected_factor_in_owner31
