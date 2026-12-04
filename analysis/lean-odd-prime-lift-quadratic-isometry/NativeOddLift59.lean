import ExpResidualLift

namespace NativeOddLift59

open TerminalParity OddPrimeLift ExpResidualLift

theorem prime59 : Prime 59 := prime_of_mask (by decide) (by decide)

def sqrt15Lift : Int := 115728
def lambdaLift : Int := 4+sqrt15Lift
def cycleUnit : Int := lambdaLift^58

/-- The higher square-root read extends the original p^2 choice 855. -/
theorem native_lift_reads :
    sqrt15Lift%3481=855 ∧ sqrt15Lift^2%205379=15 ∧
      cycleUnit%205379=473 ∧ cycleUnit%3481=473 := by decide

theorem initial_depth : Depth 59 1 (cycleUnit-1) := by decide

/-- The 59th power of the pinned native scalar-cycle lift has exact
    depth two by the general theorem. -/
theorem native_p59_gain : Depth 59 2 (cycleUnit^59-1) :=
  exact_power_depth (p:=59) (w:=1) (s:=1) (n:=59) prime59 (by decide) (by decide)
    initial_depth (by decide)

/-- Independent modular reading on the reduced integer representative. -/
theorem reduced_digit :
    (473:Int)^59%205379=1+8*59^2 := by decide

/-- A simple quadratic test on the pinned integral representative. -/
theorem quadratic_control :
    Isometry 59 (fun t => quadratic 1 0 (-1) ((473:Int)^t)/59) :=
  quadratic_isometry (p:=59) (w:=1) prime59 (by decide) (by decide)
    (by decide) (by decide) (by decide)

end NativeOddLift59

#print axioms NativeOddLift59.native_lift_reads
#print axioms NativeOddLift59.native_p59_gain
#print axioms NativeOddLift59.reduced_digit
#print axioms NativeOddLift59.quadratic_control
