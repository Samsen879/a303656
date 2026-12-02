import Algebra
import Affine

namespace SplitFive

abbrev IntMatrix := Matrix Int

def reps (m : Matrix F5) : IntMatrix := m.map (fun r => (r.val : Int))

def InBox (q : Int) (m : IntMatrix) : Prop :=
  (0≤m.a ∧ m.a<q) ∧ (0≤m.b ∧ m.b<q) ∧ (0≤m.c ∧ m.c<q) ∧ (0≤m.d ∧ m.d<q)

def low (m : IntMatrix) : IntMatrix := m.map (·%5)
def high (m : IntMatrix) : IntMatrix := m.map (·/5)

def lift (b e : IntMatrix) : IntMatrix := ⟨b.a+5*e.a,b.b+5*e.b,b.c+5*e.c,b.d+5*e.d⟩

def derivative (b e : IntMatrix) : Int := b.d*e.a-b.c*e.b-b.b*e.c+b.a*e.d

theorem determinant_expansion (b e : IntMatrix) :
    (lift b e).det=b.det+5*derivative b e+25*e.det := by
  simp only [Matrix.det,lift,derivative,Int.add_mul,Int.mul_add,Int.mul_sub,Int.mul_assoc]
  rw [Int.mul_comm e.a b.d,Int.mul_comm e.b b.c,
    Int.mul_left_comm b.a 5,Int.mul_left_comm b.b 5,
    Int.mul_left_comm e.a 5,Int.mul_left_comm e.b 5]
  omega

theorem lift_split (m : IntMatrix) : lift (low m) (high m)=m :=
  Matrix.ext (Int.emod_add_mul_ediv m.a 5) (Int.emod_add_mul_ediv m.b 5)
    (Int.emod_add_mul_ediv m.c 5) (Int.emod_add_mul_ediv m.d 5)

theorem zero_det_exclusion {m : IntMatrix} (h : low m=zeroMatrix) : m.det%25=0 := by
  have e := determinant_expansion (low m) (high m)
  rw [lift_split,h] at e
  have z : (zeroMatrix : IntMatrix).det=0 := rfl
  have dz : derivative zeroMatrix (high m)=0 := by simp [derivative,zeroMatrix]
  rw [z,dz] at e
  omega

theorem lift_low {b e : IntMatrix} (hb : InBox 5 b) : low (lift b e)=b := by
  obtain ⟨⟨a0,a5⟩,⟨b0,b5⟩,⟨c0,c5⟩,⟨d0,d5⟩⟩ := hb
  apply Matrix.ext <;> simp only [low,Matrix.map,lift] <;> omega

theorem lift_bounded {b e : IntMatrix} (hb : InBox 5 b) (he : InBox 5 e) :
    InBox 25 (lift b e) := by
  obtain ⟨⟨a0,a5⟩,⟨b0,b5⟩,⟨c0,c5⟩,⟨d0,d5⟩⟩ := hb
  obtain ⟨⟨i0,i5⟩,⟨j0,j5⟩,⟨k0,k5⟩,⟨l0,l5⟩⟩ := he
  simp only [InBox,lift]
  exact ⟨⟨by omega,by omega⟩,⟨by omega,by omega⟩,⟨by omega,by omega⟩,⟨by omega,by omega⟩⟩

theorem high_bounded {m : IntMatrix} (h : InBox 25 m) : InBox 5 (high m) := by
  obtain ⟨⟨a0,a25⟩,⟨b0,b25⟩,⟨c0,c25⟩,⟨d0,d25⟩⟩ := h
  simp only [InBox,high,Matrix.map]
  exact ⟨⟨by omega,by omega⟩,⟨by omega,by omega⟩,⟨by omega,by omega⟩,⟨by omega,by omega⟩⟩

def liftTarget (b : IntMatrix) (H : Int) : Int := H/5-b.det/5

theorem lift_congruence (b e : IntMatrix) (H : Int) (base : b.det%5=H%5) :
    (lift b e).det%25=H%25 ↔ (derivative b e)%5=(liftTarget b H)%5 := by
  rw [determinant_expansion]
  unfold liftTarget
  omega

inductive Slot where
  | a | b | c | d

def cofactor (b : IntMatrix) : Slot → Int
  | .a => b.d
  | .b => -b.c
  | .c => -b.b
  | .d => b.a

def write (p : Slot) (e : IntMatrix) (x : Int) : IntMatrix :=
  match p with
  | .a => ⟨x,e.b,e.c,e.d⟩
  | .b => ⟨e.a,x,e.c,e.d⟩
  | .c => ⟨e.a,e.b,x,e.d⟩
  | .d => ⟨e.a,e.b,e.c,x⟩

theorem write_bounded (p : Slot) {e : IntMatrix} (he : InBox 5 e)
    {x : Int} (hx : 0≤x ∧ x<5) : InBox 5 (write p e x) := by
  obtain ⟨ha,hb,hc,hd⟩ := he
  cases p
  · exact ⟨hx,hb,hc,hd⟩
  · exact ⟨ha,hx,hc,hd⟩
  · exact ⟨ha,hb,hx,hd⟩
  · exact ⟨ha,hb,hc,hx⟩

theorem derivative_write (b e : IntMatrix) (p : Slot) (x : Int) :
    derivative b (write p e x)=derivative b (write p e 0)+cofactor b p*x := by
  cases p <;> simp only [derivative,write,cofactor,Int.mul_zero,Int.neg_mul] <;> omega

def inv5 (k : Int) : Int := if k%5=2 then 3 else if k%5=3 then 2 else k%5

theorem inv5_unit (k : Int) (h : k%5≠0) : (k*inv5 k)%5=1%5 := by
  have values : k%5=1 ∨ k%5=2 ∨ k%5=3 ∨ k%5=4 := by omega
  rw [Int.mul_emod k (inv5 k) 5]
  unfold inv5
  rcases values with r | r | r | r <;> rw [r] <;> decide

def solvedDigit (b e : IntMatrix) (H : Int) (p : Slot) : Int :=
  SingularLift.affineSolution 5 (derivative b (write p e 0)) (inv5 (cofactor b p)) (liftTarget b H)

/-- For any fixed other three digits, exactly this digit works at a unit cofactor.
The same statement covers unit and singular determinant targets. -/
theorem unit_lift_digit (b e : IntMatrix) (H : Int) (p : Slot)
    (base : b.det%5=H%5) (unit : (cofactor b p)%5≠0) :
    (0≤solvedDigit b e H p ∧ solvedDigit b e H p<5) ∧
      ∀ z : Int, 0≤z → z<5 →
        ((lift b (write p e z)).det%25=H%25 ↔ z=solvedDigit b e H p) := by
  refine ⟨SingularLift.affineSolution_bounds _ _ _ _ (by decide),?_⟩
  intro z z0 z5
  rw [lift_congruence _ _ _ base,derivative_write]
  exact SingularLift.affine_unique _ _ _ _ _ _ (inv5_unit _ unit) ⟨z0,z5⟩

private theorem cofactor_exists {b : IntMatrix} (h : InBox 5 b) (nz : b≠zeroMatrix) :
    ∃ p, (cofactor b p)%5≠0 := by
  obtain ⟨⟨a0,a5⟩,⟨b0,b5⟩,⟨c0,c5⟩,⟨d0,d5⟩⟩ := h
  by_cases ha : b.a=0
  · by_cases hb : b.b=0
    · by_cases hc : b.c=0
      · refine ⟨.a,?_⟩
        change b.d%5≠0
        intro hd
        exact nz (Matrix.ext ha hb hc (by change b.d=0; omega))
      · exact ⟨.b,by change (-b.c)%5≠0; omega⟩
    · exact ⟨.c,by change (-b.b)%5≠0; omega⟩
  · exact ⟨.d,by change b.a%5≠0; omega⟩

theorem reps_bounded (b : Matrix F5) : InBox 5 (reps b) := by
  have a := b.a.isLt
  have b' := b.b.isLt
  have c := b.c.isLt
  have d := b.d.isLt
  simp only [InBox,reps,Matrix.map]
  exact ⟨⟨by omega,by omega⟩,⟨by omega,by omega⟩,⟨by omega,by omega⟩,⟨by omega,by omega⟩⟩

theorem reps_residue (m : IntMatrix) : reps (residueMatrix m)=low m := by
  apply Matrix.ext <;> simp only [reps,residueMatrix,residue,Matrix.map,low] <;> omega

theorem residue_reps (b : Matrix F5) : residueMatrix (reps b)=b := by
  have a := b.a.isLt
  have b' := b.b.isLt
  have c := b.c.isLt
  have d := b.d.isLt
  apply Matrix.ext <;> apply Fin.ext <;> simp only [reps,residueMatrix,residue,Matrix.map] <;> omega

theorem residue_eq_iff (a b : Int) : residue a=residue b ↔ a%5=b%5 := by
  constructor
  · intro eq
    have h := congrArg Fin.val eq
    change (a%5).toNat=(b%5).toNat at h
    omega
  · intro h
    exact Fin.ext (congrArg Int.toNat h)

set_option maxRecDepth 16000 in
set_option maxHeartbeats 0 in
theorem det_of_reps : ∀ a b c d : F5,
    residue (reps ⟨a,b,c,d⟩).det = (Matrix.mk a b c d).det := by decide +kernel

theorem residue_det (m : IntMatrix) : residue m.det=(residueMatrix m).det := by
  have expansion := determinant_expansion (low m) (high m)
  rw [lift_split] at expansion
  have hm : residue m.det=residue (low m).det := (residue_eq_iff _ _).mpr (by omega)
  rw [hm,← reps_residue]
  exact det_of_reps _ _ _ _

def IsLift (b : Matrix F5) (H : Int) (m : IntMatrix) : Prop :=
  InBox 25 m ∧ residueMatrix m=b ∧ m.det%25=H%25

theorem zero_cannot_lift {H : Int} (no : H%25≠0) {m : IntMatrix} (h : IsLift zeroMatrix H m) :
    False := by
  have z : low m=zeroMatrix := by
    rw [← reps_residue,h.2.1]
    rfl
  exact no (h.2.2.symm.trans (zero_det_exclusion z))

theorem zero_no_target5 (m : IntMatrix) : ¬IsLift zeroMatrix 5 m :=
  zero_cannot_lift (by decide)

theorem zero_no_target10 (m : IntMatrix) : ¬IsLift zeroMatrix 10 m :=
  zero_cannot_lift (by decide)

/-- For every nonzero target residue modulo 25 the reduced determinant and
nonzero conditions characterize the bases that actually lift. -/
theorem liftable (b : Matrix F5) (H : Int) (nonzeroTarget : H%25≠0) :
    (∃ m, IsLift b H m) ↔ b.det=residue H ∧ b≠zeroMatrix := by
  constructor
  · rintro ⟨m,hm⟩
    have d := hm.2.2
    have eq : residue m.det=residue H := (residue_eq_iff _ _).mpr (by omega)
    rw [residue_det,hm.2.1] at eq
    refine ⟨eq,?_⟩
    rintro rfl
    exact zero_cannot_lift nonzeroTarget hm
  · rintro ⟨eq,nz⟩
    let B := reps b
    have b5 := reps_bounded b
    have Bnz : B≠zeroMatrix := by
      intro z
      apply nz
      have r := congrArg residueMatrix z
      rw [residue_reps] at r
      exact r
    have rel : B.det%5=H%5 := (residue_eq_iff _ _).mp ((det_of_reps b.a b.b b.c b.d).trans eq)
    obtain ⟨p,unit⟩ := cofactor_exists b5 Bnz
    let z := solvedDigit B zeroMatrix H p
    let E := write p zeroMatrix z
    obtain ⟨ok,other⟩ := unit_lift_digit B zeroMatrix H p rel unit
    have good : (lift B E).det%25=H%25 := (other z ok.1 ok.2).mpr rfl
    have bound : InBox 25 (lift B E) := lift_bounded b5 (write_bounded p (by unfold InBox; decide) ok)
    have red : residueMatrix (lift B E)=b := by
      have data := congrArg residueMatrix (lift_low (e := E) b5)
      rw [residue_reps] at data
      have fromLow : residueMatrix (low (lift B E))=residueMatrix (lift B E) := by
        rw [← reps_residue,residue_reps]
      exact fromLow.symm.trans data
    exact ⟨lift B E,bound,red,good⟩

theorem v5One_liftable (b : Matrix F5) (H : Int) (h : H%5=0) (nn : H%25≠0) :
    (∃ m, IsLift b H m) ↔ b.det=0 ∧ b≠zeroMatrix := by
  rw [liftable _ _ nn]
  have r : residue H=0 := by apply Fin.ext; change (H%5).toNat=0; simp [h]
  rw [r]

end SplitFive
