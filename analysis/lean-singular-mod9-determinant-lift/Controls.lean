import Tables

namespace SingularLift

def negativeCofactorBase : Matrix := ⟨0,1,0,0⟩

theorem negativeBase_rankOne : rankOne negativeCofactorBase := by
  unfold rankOne Matrix.canonical inRange
  decide +kernel

def first3 : Fiber negativeCofactorBase 3 :=
  (rankOne_27_both negativeCofactorBase negativeBase_rankOne).1.toFun 0

def first6 : Fiber negativeCofactorBase 6 :=
  (rankOne_27_both negativeCofactorBase negativeBase_rankOne).2.toFun 0

theorem negativeCofactorControl :
    first3.val=⟨0,1,6,0⟩ ∧ first6.val=⟨0,1,3,0⟩ ∧
      first3.val.det%9=3 ∧ first6.val.det%9=6 := by
  decide +kernel

theorem physicalControls :
    (List.range 9).map (fun (j : Nat) => physicalBin9 3 2 (j : Int))=
      [144,144,0,144,144,0,144,144,0] ∧
    (List.range 9).map (fun (j : Nat) => physicalBin9 15 4 (j : Int))=
      [144,0,144,144,0,144,144,0,144] := by
  have exact3 : physicalBin9 3 2 = fun j => if j%3=2 then 0 else 144 := by
    funext j
    exact physicalBin9_table 3 2 j (by decide)
  have exact15 : physicalBin9 15 4 = fun j => if j%3=1 then 0 else 144 := by
    funext j
    exact physicalBin9_table 15 4 j (by decide)
  simp only [exact3,exact15]
  decide +kernel

end SingularLift
