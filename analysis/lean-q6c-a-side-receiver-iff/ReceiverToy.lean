import ReceiverReconstruction

namespace ReceiverToy

open ReceiverReconstruction

def good : Receiver := ⟨3,15,18,12,22⟩
def lCut : Bounds := ⟨-10,-9⟩
def tCut : Bounds := ⟨14,15⟩
def vCut : Bounds := ⟨28,29⟩

theorem goodS : SSide good tCut vCut 2 1 15 :=
  ⟨by decide,by decide,by decide,by decide,by decide,⟨by decide,by decide⟩,⟨by decide,by decide⟩⟩

theorem goodRoots : ReceiverRoots good lCut 2 (-10) 16 :=
  ⟨⟨by decide,⟨by decide,by decide⟩,by decide,by decide,by decide,by decide,by decide,
    by decide,by decide⟩,by decide,by decide⟩

theorem exact_reconstruction :
    ∃ a b x y : Int, AxisData good lCut 2 (-10) 16 1 a b x y ∧
      a = 1 ∧ b = 3 ∧ x = -1 ∧ y = 1 := by
  obtain ⟨a,b,x,y,h⟩ := (receiver_roots_iff_axisAt (by unfold Receiver.balanced good; decide) goodS).mp goodRoots
  obtain ⟨ha,hb,hx,hy⟩ := frame_eq_divisions h.toFrameData
  exact ⟨a,b,x,y,h,ha.symm,hb.symm,hx.symm,hy.symm⟩

theorem exact_norms :
    2*norm (-1) 1 = 4 ∧ 2*norm 2 (-1) = 10 ∧
    2*norm 1 4 = 34 ∧ 2*norm 4 2 = 40 ∧ CornerNorms good 1 1 (-1) 1 := by
  unfold CornerNorms norm good
  decide

theorem rejects_shifted_endpoint : ¬ ∃ a b x y : Int, AxisData good ⟨-9,-9⟩ 2 (-10) 16 1 a b x y := by
  rintro ⟨a,b,x,y,h⟩
  exact (by decide : ¬((-9:Int) ≤ -10)) h.inWindow.1

def wrongDirection : Receiver := ⟨3,37,40,34,66⟩

/-- This wrong orientation retains an exact S-side and both A-side squares. -/
theorem orientation_is_essential :
    SSide wrongDirection ⟨37,37⟩ ⟨50,50⟩ 24 1 37 ∧
    SignedRootsAt wrongDirection ⟨-10,-10⟩ 24 (-10) 16 ∧
    ¬ ∃ L M : Int, FrameAt wrongDirection ⟨-10,-10⟩ 24 L M := by
  refine ⟨⟨by decide,by decide,by decide,by decide,by decide,⟨by decide,by decide⟩,⟨by decide,by decide⟩⟩,
    ⟨by decide,⟨by decide,by decide⟩,by decide,by decide,by decide,by decide,by decide,by decide,by decide⟩,?_⟩
  rintro ⟨L,M,a,b,x,y,h⟩
  have hLo : -10 ≤ L := h.inWindow.1
  have hHi : L ≤ -10 := h.inWindow.2
  have hL : L = -10 := by omega
  have hx := h.x_eq
  rw [hL] at hx
  have hdvd : (26:Int) ∣ 3*(-10)+2*24 := ⟨x,hx.symm⟩
  exact (by decide : ¬(26:Int) ∣ 3*(-10)+2*24) hdvd

end ReceiverToy

#print axioms ReceiverToy.goodS
#print axioms ReceiverToy.goodRoots
#print axioms ReceiverToy.exact_reconstruction
#print axioms ReceiverToy.exact_norms
#print axioms ReceiverToy.rejects_shifted_endpoint
#print axioms ReceiverToy.orientation_is_essential
