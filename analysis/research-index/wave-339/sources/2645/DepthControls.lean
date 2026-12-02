import H91Depth199

open MovingOffset MovingOffset.ClockLift H91Clock199 H91Depth199

namespace DepthControls

private theorem row0 : RootClass scaledV 199 1 0 0 := by
  refine ⟨by decide,?_⟩
  intro t
  change (((199 : Int)^1 ∣ scaledV t) ↔ t%1=0)
  exact ⟨fun _ => Nat.mod_one t, fun _ => actualBase t⟩

theorem row1 : RootClass scaledV 199 1 1 165 := by
  have h := liftFromResidue 0 0 82 100 (by decide) row0 (by decide +kernel)
  rwa [show 0+(199 : Nat)^0*liftDigit 199 180 82=165 by decide] at h

theorem row2 : RootClass scaledV 199 1 2 12105 := by
  have h := liftFromResidue 1 165 66 100 (by decide) row1 (by decide +kernel)
  rwa [show 165+(199 : Nat)^1*liftDigit 199 180 66=12105 by decide] at h

theorem row3 : RootClass scaledV 199 1 3 2229761 := by
  have h := liftFromResidue 2 12105 181 100 (by decide) row2 (by decide +kernel)
  rwa [show 12105+(199 : Nat)^2*liftDigit 199 180 181=2229761 by decide] at h

theorem row4 : RootClass scaledV 199 1 4 569632889 := by
  have h := liftFromResidue 3 2229761 119 100 (by decide) row3 (by decide +kernel)
  rwa [show 2229761+(199 : Nat)^3*liftDigit 199 180 119=569632889 by decide] at h

theorem originalEven : ExactPower 199 2 (V 165) :=
  (toUnscaled row1).exactAtWrongDigit (toUnscaled row2) 165 (by decide) (by decide)

theorem deeperEven : ExactPower 199 4 (V 2229761) :=
  (toUnscaled row3).exactAtWrongDigit (toUnscaled row4) 2229761 (by decide) (by decide)

theorem wrongThirdClass (t : Nat) (parent : t % 199^2=12105)
    (wrong : t % 199^3≠2229761) : ExactPower 199 3 (V t) :=
  (toUnscaled row2).exactAtWrongDigit (toUnscaled row3) t parent wrong

theorem wrongThirdExact : ExactPower 199 3 (V 2269362) :=
  wrongThirdClass 2269362 (by decide) (by decide)

private theorem prime199 : PrimeByDivisors 199 :=
  primeOfTrial 199 15 (by decide) (by decide) (by decide +kernel)

private theorem inert199 : ∀ r : Int, r^2%199 ≠ (11 : Int)%199 :=
  noRootOfBlock 199 11 (by decide) 8 (by decide) (by decide +kernel)

theorem wrongThirdClass_rejected (t : Nat) (parent : t % 199^2=12105)
    (wrong : t % 199^3≠2229761) : ¬ ∃ w y, Ordinate (h91 (a t) (b t)) w y := by
  have h := rejectOddIntegralTarget 199 (by decide) 11 (V t)
    prime199 inert199 3 (wrongThirdClass t parent wrong) (by decide)
  rintro ⟨w,y,hy⟩
  exact h ⟨_,_, h91_forward (a t) (b t) hy⟩

theorem wrongThirdDigit_rejected : ¬ ∃ w y, Ordinate (h91 (a 2269362) (b 2269362)) w y :=
  wrongThirdClass_rejected 2269362 (by decide) (by decide)

#print axioms MovingOffset.ClockLift.RootClass.lift
#print axioms MovingOffset.ClockLift.rootClassThrough
#print axioms MovingOffset.ClockLift.rootClassThroughFromOrigin
#print axioms MovingOffset.ClockLift.strideThrough
#print axioms MovingOffset.ClockLift.quarticClock_taylor
#print axioms H91Depth199.actualRootClass
#print axioms H91Depth199.actualPositive
#print axioms H91Depth199.scaledResidue_correct
#print axioms DepthControls.row4
#print axioms DepthControls.originalEven
#print axioms DepthControls.deeperEven
#print axioms DepthControls.wrongThirdDigit_rejected

end DepthControls
