import JointReceiverCut
import NativeF34Data
import ReceiverControlData
import JointCutData

namespace JointReceiverNative

open ReceiverReconstruction JointReceiverCut
open NativeF34Data (A S B g U sigma L0 L1)
open ReceiverControlData (Lstar Tstar)

set_option maxHeartbeats 4000000
set_option maxRecDepth 8192

def receiver : Receiver := ⟨A,S,B,g,U⟩
def sourceWindow : Bounds := ⟨L0,L1⟩
def Lnum : Int := JointCutData.c*Lstar+JointCutData.s*Tstar
def Tnum : Int := -JointCutData.s*Lstar+JointCutData.c*Tstar
def L : Int := Lnum/JointCutData.den
def T : Int := Tnum/JointCutData.den

theorem authenticated_pattern :
    JointCutData.c*JointCutData.c+JointCutData.s*JointCutData.s =
      JointCutData.den*JointCutData.den ∧
    Lnum = JointCutData.den*L ∧ Tnum = JointCutData.den*T ∧
    sourceWindow.Contains L ∧ L < 0 ∧ 0 < T ∧ L*L+T*T = receiver.sigma ∧
    (26:Int) ∣ 3*L+2*T ∧ (26:Int) ∣ 3*T-2*L := by
  refine ⟨by decide,by decide,by decide,⟨by decide,by decide⟩,by decide,by decide,by decide,by decide,by decide⟩

def dyadic : Input := project 2 receiver T
def thirteen : Input := project 13 receiver T

theorem exact_local_inputs :
    dyadic = ⟨28,48,48,2,2⟩ ∧ thirteen = ⟨314,100,100,0,0⟩ ∧
    L%52 = 42 ∧ L%338 = 328 := by decide

theorem dyadic_shortlist :
    squareLabels 52 dyadic.radL = [10,16,36,42] ∧
    squareLabels 52 dyadic.radM = [10,16,36,42] ∧ shortlist 2 dyadic = [(42,42)] := by decide

/-- The same lower label and two valid upper labels satisfy the literal
divisions. Modulo 2 the norm bits agree. Modulo 4 the upper norm differs. -/
theorem upper_carry_control :
    divisions dyadic 42 16 ∧ divisions dyadic 42 42 ∧
    norms 2 dyadic 42 16 ∧ norms 2 dyadic 42 42 ∧
    (2*norm (xAt 42 dyadic.trace) (yAt 42 dyadic.trace))%4 = 2 ∧
    (2*norm (xAt 42 dyadic.trace+3*aAt 42 16)
      (yAt 42 dyadic.trace-2*aAt 42 16))%4 = 0 ∧
    ¬norms 4 dyadic 42 16 ∧ norms 4 dyadic 42 42 := by
  refine ⟨?_,?_,?_,?_,by decide,by decide,?_,?_⟩
  · unfold divisions
    decide
  · unfold divisions
    decide
  · unfold norms
    decide
  · unfold norms
    decide
  · unfold norms
    decide
  · unfold norms
    decide

theorem base_norm_independence :
    16 ∈ squareLabels 52 dyadic.radL ∧ 42 ∈ squareLabels 52 dyadic.radM ∧
    divisions dyadic 16 42 ∧
    (2*norm (xAt 16 dyadic.trace) (yAt 16 dyadic.trace))%4 = 0 ∧
    (2*norm (xAt 16 dyadic.trace+3*aAt 16 42)
      (yAt 16 dyadic.trace-2*aAt 16 42))%4 = 2 ∧
    (16,42) ∉ shortlist 2 dyadic := by
  refine ⟨by decide,by decide,?_,by decide,by decide,by decide⟩
  unfold divisions
  decide

theorem opposite_sign_control :
    squareLabels 338 thirteen.radL = [10,328] ∧
    squareLabels 338 thirteen.radM = [10,328] ∧
    shortlist 13 thirteen = [(328,328)] ∧
    (328:Int)%13 = 3 ∧ (10:Int)%13 = 10 ∧
    ¬(26:Int) ∣ 10-328 := by decide

/-- All original exact signed roots at this fixed native trace would have
to use the unique surviving paired labels at each precision. -/
theorem required_native_labels {l m : Int} (hw : ReceiverRoots receiver sourceWindow T l m) :
    l%52 = 42 ∧ m%52 = 42 ∧ l%338 = 328 ∧ m%338 = 328 := by
  have hb : receiver.balanced := by unfold Receiver.balanced receiver; decide
  have h2 := exact_roots_mem (q := 2) (by decide) hb hw
  have h13 := exact_roots_mem (q := 13) (by decide) hb hw
  change (l%52,m%52) ∈ shortlist 2 dyadic at h2
  change (l%338,m%338) ∈ shortlist 13 thirteen at h13
  rw [dyadic_shortlist.2.2] at h2
  rw [opposite_sign_control.2.2.1] at h13
  have h2' := List.mem_singleton.mp h2
  have h13' := List.mem_singleton.mp h13
  exact ⟨congrArg Prod.fst h2',congrArg Prod.snd h2',
    congrArg Prod.fst h13',congrArg Prod.snd h13'⟩

theorem still_no_native_A_side :
    TwoRadicand.report 23 A receiver.sigma T = some ⟨1,11,true,false⟩ ∧
    ¬ ∃ l m : Int, FrameAt receiver sourceWindow T l m := by
  have h : TwoRadicand.report 23 A receiver.sigma T = some ⟨1,11,true,false⟩ := by decide
  refine ⟨h,?_⟩
  rintro ⟨l,m,hf⟩
  have roots := receiver_roots_iff_frameAt.mpr hf
  exact (TwoRadicand.report_integer_obstructions h).2 rfl ⟨m,roots.upperSquare⟩

end JointReceiverNative

#print axioms JointReceiverNative.authenticated_pattern
#print axioms JointReceiverNative.exact_local_inputs
#print axioms JointReceiverNative.dyadic_shortlist
#print axioms JointReceiverNative.upper_carry_control
#print axioms JointReceiverNative.opposite_sign_control
#print axioms JointReceiverNative.required_native_labels
#print axioms JointReceiverNative.still_no_native_A_side
#print axioms JointReceiverNative.base_norm_independence
