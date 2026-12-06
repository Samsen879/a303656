import Counts
import LiftFive

namespace SplitFive.Controls

def labelShift (label : Nat × Nat) : Nat := 3^label.1+5^label.2

def oddIntegerMatrix (u v : Vec Int) : IntMatrix :=
  let dx := u.x-v.x
  let dy := u.y-v.y
  let sx := u.x+v.x
  let sy := u.y+v.y
  ⟨(dx+dy)/2,(dx-dy)/2,(sy-sx)/2,(sy+sx)/2⟩

def nativeU : Vec Int := ⟨2,4⟩
def nativeV : Vec Int := ⟨1,3⟩
def nativeMatrix : IntMatrix := oddIntegerMatrix nativeU nativeV
def nativeBase : Matrix F5 := residueMatrix nativeMatrix

theorem native_isotropic :
    labelShift (1,0)=4 ∧ labelShift (2,1)=14 ∧
    nativeU.norm=24-4 ∧ nativeV.norm=24-14 ∧
    (nativeU.map residue).norm=0 ∧ nativeU.map residue≠zeroVec ∧
    (nativeV.map residue).norm=0 ∧ nativeV.map residue≠zeroVec ∧
    nativeMatrix=⟨1,0,2,5⟩ ∧ nativeMatrix.det=5 ∧ nativeMatrix.frob=30 ∧
    nativeBase.det=0 ∧ nativeBase≠zeroMatrix ∧ nativeBase.frob=0 ∧
    decode .odd nativeBase=(nativeU.map residue,nativeV.map residue) := by
  decide +kernel

theorem native_lifts :
    IsLift nativeBase 5 nativeMatrix ∧ IsLift nativeBase 10 ⟨1,0,2,10⟩ := by
  simp only [IsLift,InBox]
  decide +kernel

def deeperZero : IntMatrix := oddIntegerMatrix ⟨5,5⟩ zeroVec
def deeperRankOne : IntMatrix := oddIntegerMatrix ⟨1,7⟩ zeroVec

theorem native_deep :
    labelShift (0,0)=2 ∧ labelShift (3,2)=52 ∧
    (Vec.mk 5 5 : Vec Int).norm=52-2 ∧ (Vec.mk 1 7 : Vec Int).norm=52-2 ∧
    (zeroVec : Vec Int).norm=52-52 ∧
    deeperZero=⟨5,0,0,5⟩ ∧ deeperRankOne=⟨4,-3,3,4⟩ ∧
    deeperZero.det=25 ∧ deeperRankOne.det=25 ∧
    residueMatrix deeperZero=zeroMatrix ∧
    (residueMatrix deeperRankOne).det=0 ∧ residueMatrix deeperRankOne≠zeroMatrix := by
  decide +kernel

theorem native_deep_lifts :
    IsLift zeroMatrix 25 deeperZero ∧ IsLift (residueMatrix deeperRankOne) 25 ⟨4,22,3,4⟩ := by
  simp only [IsLift,InBox]
  decide +kernel

theorem native_unit :
    labelShift (0,0)=2 ∧ labelShift (1,0)=4 ∧
    (Vec.mk 1 1 : Vec Int).norm=4-2 ∧ (zeroVec : Vec Int).norm=4-4 ∧
    oddIntegerMatrix ⟨1,1⟩ zeroVec=⟨1,0,0,1⟩ ∧
    (oddIntegerMatrix ⟨1,1⟩ zeroVec).det=1 := by
  decide +kernel

theorem reducedTotals :
    (digits.map (fun d => hist (rawNorms d))).map List.sum=[145,120,120,120,120] ∧
    (hist rankOneNorms).sum=144 ∧ 80*9=144*5 := by
  rw [rawTable,rankOneProfile]
  decide +kernel

end SplitFive.Controls
