import Projected

namespace CommonProjection.Controls

open RankOneLine RankTwoPivot

def labelShift (label : Nat × Nat) : Int := (3 : Int)^label.1+5^label.2

def nativeBasis : Basis := ⟨⟨5,3⟩,⟨3,2⟩,by decide +kernel⟩
def nativePivot : Pivot := Pivot.ofFirstCheck nativeBasis 1 58 84
  (by decide +kernel) ⟨58,rfl⟩ (by decide +kernel)
def nativeCut : Window := ⟨101,102,1,86⟩
def truePoint : Vec := ⟨30,50⟩
def falsePoint : Vec := ⟨30,-50⟩
def nativeData : ProjectedData := ⟨20,truePoint⟩

def nativeAdmission : Admission nativePivot nativeCut 30 := by
  refine ⟨nativeData,by decide +kernel,?_,⟨by decide +kernel,by decide +kernel⟩,
    by decide +kernel,?_⟩
  · unfold rhoInCut
    decide +kernel
  · unfold Triple.Canonical Wedge
    decide +kernel

def nativeWitness : Witnesses nativePivot nativeCut 30 :=
  toOld (by decide +kernel) nativeAdmission

theorem native_reconstruction :
    nativePivot.B.A=34 ∧ nativePivot.B.C=21 ∧ nativePivot.u₀=12 ∧
    nativeWitness.val=(⟨⟨0,4⟩,⟨5,7⟩,⟨0,10⟩⟩ : Triple) ∧
    parameters nativePivot nativeWitness.val.base truePoint=(-18,30) ∧
    truePoint.norm=3400 ∧ nativeCut.t+nativeWitness.val.base.norm=102 ∧
    nativePivot.numerator (-18) 30=480 ∧ nativePivot.Full (-18) 30 := by
  decide +kernel

theorem native_roundtrip :
    fromOld (by decide +kernel) nativeWitness=nativeAdmission :=
  from_to_old (by decide +kernel) nativeAdmission

theorem native_false_projection :
    falsePoint.norm=truePoint.norm ∧
    (falsePoint.x-nativePivot.u₀)^2+(falsePoint.y-nativeData.rho)^2≤nativePivot.B.A*(4*100) ∧
    ¬InLattice nativePivot.B falsePoint ∧
    ¬∃ z : Vec, project nativePivot.B z=falsePoint := by
  refine ⟨by decide +kernel,by decide +kernel,by decide +kernel,?_⟩
  rintro ⟨z,h⟩
  have hL := project_lattice nativePivot.B z
  rw [h] at hL
  exact (show ¬InLattice nativePivot.B falsePoint by decide +kernel) hL

theorem native_rho_only (rho : Int) :
    RhoClass nativePivot.B nativePivot.u₀ rho ∧ rhoInCut nativePivot nativeCut rho ↔ rho=20 := by
  constructor
  · rintro ⟨res,interval⟩
    have c : nativeCut.low=16 ∧ nativeCut.high=16 := by decide +kernel
    unfold rhoInCut at interval
    rw [c.1,c.2] at interval
    have lo : 544≤144+rho^2 := interval.1
    have hi : 144+rho^2≤544 := interval.2
    have eq : rho^2=400 := by omega
    have roots : (rho-20)*(rho+20)=0 := by grind
    rcases Int.mul_eq_zero.mp roots with hp | hn
    · omega
    · have bad : rho=(-20) := by omega
      rw [bad] at res
      exact False.elim ((show ¬RhoClass nativePivot.B nativePivot.u₀ (-20) by decide +kernel) res)
  · rintro rfl
    exact ⟨nativeAdmission.property.rho,nativeAdmission.property.band⟩

def labels : List (Nat × Nat) := [(1,2),(3,0)]

theorem native_labels :
    labelShift (0,0)=2 ∧ labels.map labelShift=[28,28] ∧ labelShift (4,1)=86 ∧
    labels.map (fun m => ((0,0),m,(4,1),nativeCut.t+nativeWitness.val.base.norm))=
      [((0,0),(1,2),(4,1),102),((0,0),(3,0),(4,1),102)] := by
  decide +kernel

theorem native_shear :
    (shear nativeBasis 1).C=55 ∧
    unproject (shear nativeBasis 1) truePoint=unproject nativeBasis truePoint ∧
    (shiftCompanion nativePivot 1).Full (-48) 30 := by
  refine ⟨by decide +kernel,shear_unproject nativeBasis 1 truePoint (by decide +kernel),?_⟩
  exact (shifted_full nativePivot 1 (-18) 30).mpr (by decide +kernel)

end CommonProjection.Controls
