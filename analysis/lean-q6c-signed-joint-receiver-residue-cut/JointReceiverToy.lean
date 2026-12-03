import JointReceiverCut

namespace JointReceiverToy

open ReceiverReconstruction JointReceiverCut

def toy : Receiver := ⟨1,15,16,14,20⟩
def c : Input := project 4 toy 2

/-- Both square-label lists are nonempty, and a paired label even passes
all literal divisions and the base norm. The upper receiver norm vetoes it. -/
theorem marginal_pass_joint_reject :
    c = ⟨2,100,48,4,6⟩ ∧
    squareLabels 104 c.radL = [10,42,62,94] ∧
    squareLabels 104 c.radM = [16,36,68,88] ∧
    divisions c 42 16 ∧
    norms 4 c 42 16 ∧ ¬norms 8 c 42 16 ∧ shortlist 4 c = [] := by
  refine ⟨by decide,by decide,by decide,?_,?_,?_,by decide⟩
  · unfold divisions
    decide
  · unfold norms
    decide
  · unfold norms
    decide

theorem rejects_toy_before_roots (window : Bounds) :
    ¬ ∃ L M : Int, FrameAt toy window 2 L M :=
  empty_shortlist_rejects (q := 4) (by decide)
    (by unfold Receiver.balanced toy; decide) marginal_pass_joint_reject.2.2.2.2.2.2

end JointReceiverToy

#print axioms JointReceiverToy.marginal_pass_joint_reject
#print axioms JointReceiverToy.rejects_toy_before_roots
