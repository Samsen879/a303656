import ProductCount

namespace JointCRT.Controls

def labelShift (label : Nat × Nat) : Nat := 3^label.1+5^label.2

def encodeInt (k : Chart) (u v : Vec Int) : Matrix Int :=
  let dx := u.1-v.1
  let dy := u.2-v.2
  let sx := u.1+v.1
  let sy := u.2+v.2
  match k with
  | .even => ⟨dx/2,dy/2,-(sy/2),sx/2⟩
  | .odd => ⟨(dx+dy)/2,(dx-dy)/2,(sy-sx)/2,(sy+sx)/2⟩

def intResidue (n : Nat) [NeZero n] (x : Int) : Fin n :=
  Fin.ofNat n (x % (n : Int)).toNat

def mixed206 : Matrix Int := encodeInt .even (6,12) (0,0)
def mixed202 : Matrix Int := encodeInt .odd (10,10) (5,5)

theorem native206 :
    labelShift (0,2)=26 ∧ labelShift (4,3)=206 ∧
    norm ((6,12) : Vec Int)=206-26 ∧ norm ((0,0) : Vec Int)=206-206 ∧
    mixed206=⟨3,6,-6,3⟩ ∧ mixed206.det=45 ∧
    mixed206.det%9=0 ∧ mixed206.det%25≠0 ∧
    splitMatrix (mixed206.map (intResidue 15))=(zeroMatrix,⟨3,1,4,3⟩) ∧
    (Matrix.mk 3 1 4 3 : Matrix R5).det=0 ∧
    (Matrix.mk 3 1 4 3 : Matrix R5)≠zeroMatrix ∧
    constraints 8 .even (mixed206.map (intResidue 15)) 0 0 0 := by
  decide +kernel

theorem native202 :
    labelShift (0,0)=2 ∧ labelShift (3,3)=152 ∧
    norm ((10,10) : Vec Int)=202-2 ∧ norm ((5,5) : Vec Int)=202-152 ∧
    mixed202=⟨5,0,0,15⟩ ∧ mixed202.det=75 ∧
    mixed202.det%9≠0 ∧ mixed202.det%25=0 ∧
    splitMatrix (mixed202.map (intResidue 15))=(⟨2,0,0,0⟩,zeroMatrix) ∧
    (Matrix.mk 2 0 0 0 : Matrix R3).det=0 ∧
    (Matrix.mk 2 0 0 0 : Matrix R3)≠zeroMatrix ∧
    constraints 8 .odd (mixed202.map (intResidue 15)) 0 5 5 := by
  decide +kernel

def onlyZero [OfNat α 0] [DecidableEq α] (m : Matrix α) : Bool := m==zeroMatrix
def nonzero [OfNat α 0] [DecidableEq α] (m : Matrix α) : Bool := m != zeroMatrix

theorem native206_fiber :
    ((matrices 3).filter (accept 2 .even 0 0 0 onlyZero)).length=1 ∧
    ((matrices 5).filter (accept 3 .even 0 0 0 nonzero)).length=80 ∧
    (allJoint.filter (jointFiber .even 0 0 0 onlyZero nonzero)).length=80 := by
  rw [constrained_count]
  decide +kernel

theorem native202_fiber :
    ((matrices 3).filter (accept 2 .odd 0 2 2 nonzero)).length=16 ∧
    ((matrices 5).filter (accept 3 .odd 0 0 0 onlyZero)).length=1 ∧
    (allJoint.filter (jointFiber .odd 0 5 5 nonzero onlyZero)).length=16 := by
  rw [constrained_count]
  decide +kernel

-- Native shifts 26 and 86 have gap 60. At j = 11 mod 15 the
-- determinant and both norm residues are zero, with both valuations one.
theorem native86_rejected :
    labelShift (0,2)=26 ∧ labelShift (4,1)=86 ∧
    (60 : Nat)%3=0 ∧ (60 : Nat)%9≠0 ∧ (60 : Nat)%5=0 ∧ (60 : Nat)%25≠0 ∧
    ((matrices 3).filter (accept 2 .even 0 0 0 nonzero)).length=0 ∧
    ((matrices 5).filter (accept 3 .even 0 0 0 nonzero)).length=80 ∧
    (allJoint.filter (jointFiber .even 0 0 0 nonzero nonzero)).length=0 := by
  rw [constrained_count]
  decide +kernel

def primitive [Mul α] [Sub α] [OfNat α 0] [DecidableEq α]
    (d : α) (m : Matrix α) : Bool := m.det==d && (m.a != 0 || m.b != 0)

theorem primitive3 : ∀ d : R3, ((matrices 3).filter (primitive d)).length=24 := by
  decide +kernel

theorem primitive5 : ∀ d : R5, ((matrices 5).filter (primitive d)).length=120 := by
  decide +kernel

theorem primitive_joint (d : R15) :
    (allJoint.filter (fun m => primitive (reduce3 d) (splitMatrix m).1 &&
      primitive (reduce5 d) (splitMatrix m).2)).length=2880 := by
  rw [show allJoint=mergeLists (matrices 3) (matrices 5) from rfl,
    joint_count,primitive3,primitive5]

theorem native206_in_fiber :
    mixed206.map (intResidue 15) ∈ allJoint.filter (jointFiber .even 0 0 0 onlyZero nonzero) :=
  List.mem_filter.mpr ⟨allJoint_once.2 _,by decide +kernel⟩

theorem native202_in_fiber :
    mixed202.map (intResidue 15) ∈ allJoint.filter (jointFiber .odd 0 5 5 nonzero onlyZero) :=
  List.mem_filter.mpr ⟨allJoint_once.2 _,by decide +kernel⟩

theorem primitive_iff (d : R15) (m : Matrix R15) :
    (primitive (reduce3 d) (splitMatrix m).1 &&
      primitive (reduce5 d) (splitMatrix m).2)=true ↔
    m.det=d ∧
      ((splitMatrix m).1.a != 0 || (splitMatrix m).1.b != 0)=true ∧
      ((splitMatrix m).2.a != 0 || (splitMatrix m).2.b != 0)=true := by
  simp only [primitive,Bool.and_eq_true,beq_iff_eq,scalar_eq_iff,det_reduce3,det_reduce5]
  constructor
  · rintro ⟨⟨d3,h3⟩,⟨d5,h5⟩⟩
    exact ⟨⟨d3,d5⟩,h3,h5⟩
  · rintro ⟨⟨d3,d5⟩,h3,h5⟩
    exact ⟨⟨d3,h3⟩,⟨d5,h5⟩⟩

end JointCRT.Controls
