import CRT60
import Offset

namespace FrobSwap.Controls

open JointCRT

instance local4Decidable (t : Pattern) (d : R4) (f : Nat) (m : M4) :
    Decidable (Local4 t d f m) := by
  unfold Local4
  infer_instance

def atFrob (t : Pattern) (d : R4) (f : Nat) (m : M4) : Bool := decide (Local4 t d f m)

def classes (t : Pattern) (d : R4) (f : Nat) : List M4 := (matrices 4).filter (atFrob t d f)

set_option maxRecDepth 16000 in
set_option maxHeartbeats 0 in
theorem four_each_pattern (t : Pattern) (d : R4) (odd : parity d=1) :
    (classes t d 2).length=4 ∧ (classes t d 6).length=4 := by
  have small : ∀ d : R4, parity d=1 →
      ((classes .diagonal d 2).length=4 ∧ (classes .diagonal d 6).length=4) ∧
      ((classes .antidiagonal d 2).length=4 ∧ (classes .antidiagonal d 6).length=4) := by
    decide +kernel
  cases t
  · exact (small d odd).1
  · exact (small d odd).2

theorem product_fibers_each (t : Pattern) (d : R60) (odd : parity (reduce4 d)=1)
    (ys : List M15) (q : M15 → Bool) :
    let keep := fun y : M15 => decide (y.det=reduce15 d) && q y
    let joint := fun f : Nat => (enumerate60 (matrices 4) ys).filter (fun m =>
      atFrob t (reduce4 d) f (splitM60 m).1 && keep (splitM60 m).2)
    (joint 2).length=4*(ys.filter keep).length ∧ (joint 6).length=4*(ys.filter keep).length := by
  let keep := fun y : M15 => decide (y.det=reduce15 d) && q y
  have count := fun f => product_count60 (matrices 4) ys (atFrob t (reduce4 d) f) keep
  have localCounts := four_each_pattern t (reduce4 d) odd
  exact ⟨(count 2).trans (congrArg (fun n => n*(ys.filter keep).length) localCounts.1),
    (count 6).trans (congrArg (fun n => n*(ys.filter keep).length) localCounts.2)⟩

def droppedParity : M4 := ⟨1,0,1,1⟩
theorem parity_countercontrol :
    droppedParity.det=1 ∧ ¬Good .diagonal droppedParity ∧
    ¬Good .antidiagonal droppedParity ∧ frob8 droppedParity=3 ∧
    (flip .diagonal droppedParity).det=3 ∧ frob8 (flip .diagonal droppedParity)=7 := by
  decide +kernel

def locPrimitive (m : M15) : Prop :=
  let p := splitMatrix m
  (p.1.a≠0 ∨ p.1.b≠0) ∧ (p.2.a≠0 ∨ p.2.b≠0)

instance (m : M15) : Decidable (locPrimitive m) := by
  unfold locPrimitive
  infer_instance

def nonprimitive : M60 := ⟨33,0,0,1⟩
theorem primitive_countercontrol :
    nonprimitive.det=33 ∧ splitM60 nonprimitive=(⟨1,0,0,1⟩,⟨3,0,0,1⟩) ∧
    Good .diagonal (splitM60 nonprimitive).1 ∧
    ¬locPrimitive (splitM60 nonprimitive).2 ∧
    (flip60 .diagonal nonprimitive).det=33 ∧
    (splitM60 (flip60 .diagonal nonprimitive)).2=(splitM60 nonprimitive).2 := by
  decide +kernel

def labelShift (label : Nat × Nat) : Nat := 3^label.1+5^label.2
def leftLabel : Nat × Nat := (0,2)
def rightLabels : List (Nat × Nat) := [(1,2),(3,0)]

def at28 : Mod3Twist.Gap 1 := ⟨⟨⟨1,1⟩,⟨0,0⟩⟩,by decide⟩
def at30 : Mod3Twist.Gap 1 := ⟨⟨⟨0,2⟩,⟨1,1⟩⟩,by decide⟩

def matrix28 : M4 := intMatrix4 (Mod3Twist.forward (by decide) at28).val
def matrix30 : M4 := intMatrix4 (Mod3Twist.forward (by decide) at30).val

def labeledOffsets (p : Mod3Twist.Gap 1) : List ((Nat × Nat) × (Nat × Nat) × Int × Int) :=
  let n := Mod3Twist.point (labelShift leftLabel) p
  rightLabels.map (fun r => (leftLabel,r,n,n-(labelShift r : Int)))

theorem native_labels :
    labelShift leftLabel=26 ∧ rightLabels.map labelShift=[28,28] ∧
    labeledOffsets at28=[((0,2),(1,2),28,0),((0,2),(3,0),28,0)] ∧
    labeledOffsets at30=[((0,2),(1,2),30,2),((0,2),(3,0),30,2)] := by
  decide +kernel

theorem native_charts :
    matrix28=⟨1,0,0,1⟩ ∧ matrix30=⟨0,3,1,2⟩ ∧
    Good .diagonal matrix28 ∧ Good .antidiagonal matrix30 ∧
    matrix28.det=1 ∧ matrix30.det=1 ∧ frob8 matrix28=2 ∧ frob8 matrix30=6 ∧
    offset4 1 matrix28=0 ∧ offset4 1 matrix30=2 ∧
    offset4 1 (flip .diagonal matrix28)=2 ∧ offset4 1 (flip .antidiagonal matrix30)=0 := by
  decide +kernel

end FrobSwap.Controls
