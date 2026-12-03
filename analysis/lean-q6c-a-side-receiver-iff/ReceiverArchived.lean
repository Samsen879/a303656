import ReceiverReconstruction
import NativeF34Data
import ReceiverControlData

namespace ReceiverArchived

open ReceiverReconstruction TwoRadicand
open NativeF34Data (A S B g U sigma L0 L1)
open ReceiverControlData (Lstar Tstar)

set_option maxHeartbeats 2000000
set_option maxRecDepth 2048

def r : Receiver := ⟨A,S,B,g,U⟩
def lCut : Bounds := ⟨L0,L1⟩

def p : Int := -173798
def q : Int := 340019
def h : Int := p*p+q*q
def re : Int := q*q-p*p
def im : Int := -2*p*q
def Lnum : Int := re*Lstar+im*Tstar
def Tnum : Int := -im*Lstar+re*Tstar
def Lc : Int := Lnum/h
def Tc : Int := Tnum/h

theorem published_rotation :
    h = 145818665165 ∧ re = 85407175557 ∧ im = 118189244324 ∧
    Lnum = h*Lc ∧ Tnum = h*Tc := by decide

theorem original_circle_and_direction :
    r.balanced ∧ r.sigma = sigma ∧ Lstar*Lstar+Tstar*Tstar = sigma ∧
    0 < Tc ∧ Lc < 0 ∧ lCut.Contains Lc ∧ Lc*Lc = lower r.sigma Tc ∧
    (26:Int) ∣ 3*Lc+2*Tc ∧ (26:Int) ∣ 3*Tc-2*Lc := by
  refine ⟨?_,by decide,by decide,by decide,by decide,⟨by decide,by decide⟩,by decide,by decide,by decide⟩
  unfold Receiver.balanced r
  decide

theorem second_square_obstruction :
    report 11 A r.sigma Tc = some ⟨1,6,true,false⟩ := by decide

theorem no_archived_A_frame :
    ¬ ∃ L M : Int, FrameAt r lCut Tc L M := by
  intro hw
  obtain ⟨L,M,hRoots⟩ := (aSide_admissible_iff r lCut Tc).mpr hw
  have hNo := (report_integer_obstructions second_square_obstruction).2 rfl
  exact hNo ⟨M,hRoots.upperSquare⟩

theorem no_archived_S_side (tWindow vWindow : Bounds) (d t : Int) :
    ¬SSide r tWindow vWindow Tc d t := by
  intro hs
  have hFalse : squareResidue 11 (Tc*Tc+52*r.S) = false := by decide
  have hNot : ¬ModularSquare 11 (Tc*Tc+52*r.S) := by
    intro hMod
    have hYes := (squareResidue_spec (by decide : 0 < (11:Nat)) _).mpr hMod
    rw [hFalse] at hYes
    contradiction
  exact no_integer_square_of_local_obstruction hNot ⟨t+13*d,sSide_auxiliary_square hs⟩

end ReceiverArchived

#print axioms ReceiverArchived.published_rotation
#print axioms ReceiverArchived.original_circle_and_direction
#print axioms ReceiverArchived.second_square_obstruction
#print axioms ReceiverArchived.no_archived_A_frame
#print axioms ReceiverArchived.no_archived_S_side
