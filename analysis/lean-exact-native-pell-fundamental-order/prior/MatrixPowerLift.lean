import Std

namespace MatrixPowerLift

structure Mat2 where
  a : Int
  b : Int
  c : Int
  d : Int
  deriving DecidableEq, Repr

namespace Mat2

def ident : Mat2 := ⟨1,0,0,1⟩
def zero : Mat2 := ⟨0,0,0,0⟩

def add (A B : Mat2) : Mat2 :=
  ⟨A.a+B.a,A.b+B.b,A.c+B.c,A.d+B.d⟩

def scale (k : Int) (A : Mat2) : Mat2 :=
  ⟨k*A.a,k*A.b,k*A.c,k*A.d⟩

def mul (A B : Mat2) : Mat2 :=
  ⟨A.a*B.a+A.b*B.c,A.a*B.b+A.b*B.d,
    A.c*B.a+A.d*B.c,A.c*B.b+A.d*B.d⟩

def applyVec (A : Mat2) (v : Int × Int) : Int × Int :=
  (A.a*v.1+A.b*v.2,A.c*v.1+A.d*v.2)

theorem eq_of_entries {A B : Mat2}
    (ha : A.a=B.a) (hb : A.b=B.b) (hc : A.c=B.c) (hd : A.d=B.d) : A=B := by
  cases A
  cases B
  simp_all

theorem ident_mul (A : Mat2) : mul ident A=A := by
  apply eq_of_entries <;> simp [mul,ident]

theorem mul_ident (A : Mat2) : mul A ident=A := by
  apply eq_of_entries <;> simp [mul,ident]

theorem mul_assoc (A B C : Mat2) : mul (mul A B) C=mul A (mul B C) := by
  apply eq_of_entries <;> simp only [mul] <;> grind

theorem apply_mul (A B : Mat2) (v : Int × Int) :
    applyVec (mul A B) v=applyVec A (applyVec B v) := by
  apply Prod.ext <;> simp only [applyVec,mul] <;> grind

def power (A : Mat2) : Nat → Mat2
  | 0 => ident
  | k+1 => mul A (power A k)

theorem power_add (A : Mat2) (i j : Nat) :
    power A (i+j)=mul (power A j) (power A i) := by
  induction j with
  | zero => exact (ident_mul _).symm
  | succ j ih =>
    rw [Nat.add_succ,power,ih,power,mul_assoc]

theorem power_mul (A : Mat2) (u t : Nat) :
    power A (u*t)=power (power A u) t := by
  induction t with
  | zero => rfl
  | succ t ih =>
    rw [Nat.mul_succ,power_add,ih,power]

/-- Identity modulo m, represented by exact entrywise divisibility. -/
def ModIdentity (m : Int) (A : Mat2) : Prop := ∃ B, A=add ident (scale m B)

/-- The first-order binomial expansion, with an exact integral matrix
    accounting for every term of degree at least two. -/
theorem first_order (q : Int) (A : Mat2) (k : Nat) :
    ∃ B, power (add ident (scale q A)) k =
      add (add ident (scale ((k:Int)*q) A)) (scale (q*q) B) := by
  induction k with
  | zero =>
    refine ⟨zero,?_⟩
    apply eq_of_entries <;> simp [power,add,ident,scale,zero]
  | succ k ih =>
    obtain ⟨B,hB⟩ := ih
    refine ⟨add B (add (scale (k:Int) (mul A A)) (scale q (mul A B))),?_⟩
    rw [power,hB,Int.natCast_succ]
    apply eq_of_entries <;> simp only [mul,add,scale,ident] <;> grind

/-- A matrix congruent to identity modulo p^r lifts by taking its pth power.
    No primality hypothesis is needed for this upper-bound lift. -/
theorem primePower_lift {A : Mat2} {p r : Nat} (hr : 1≤r)
    (h : ModIdentity ((p:Int)^r) A) :
    ModIdentity ((p:Int)^(r+1)) (power A p) := by
  obtain ⟨j,hj⟩ := Nat.exists_eq_add_of_le hr
  obtain ⟨B,hB⟩ := h
  obtain ⟨C,hC⟩ := first_order ((p:Int)^r) B p
  have hlin : (p:Int)*(p:Int)^r=(p:Int)^(r+1) := (Int.pow_succ' _ _).symm
  have hquad : (p:Int)^r*(p:Int)^r=(p:Int)^(r+1)*(p:Int)^j := by
    rw [← Int.pow_add,← Int.pow_add]
    congr 1
    omega
  refine ⟨add B (scale ((p:Int)^j) C),?_⟩
  rw [hB,hC,hlin,hquad]
  apply eq_of_entries <;> simp only [add,scale,ident] <;> grind

/-- Iterating the upper-bound lift gives an explicit exponent at every
    higher modulus. This theorem concerns a sufficient return exponent. -/
theorem primePower_lift_iter {A : Mat2} {p r : Nat} (hr : 1≤r)
    (h : ModIdentity ((p:Int)^r) A) (k : Nat) :
    ModIdentity ((p:Int)^(r+k)) (power A (p^k)) := by
  induction k with
  | zero =>
    simpa [power,mul_ident] using h
  | succ k ih =>
    have ht := primePower_lift (p:=p) (r:=r+k) (by omega) ih
    rw [Nat.pow_succ,power_mul,Nat.add_succ]
    exact ht

/-- Direct upper bound for powers of an arbitrary integer matrix. -/
theorem period_lift_iter {T : Mat2} {p r u : Nat} (hr : 1≤r)
    (h : ModIdentity ((p:Int)^r) (power T u)) (k : Nat) :
    ModIdentity ((p:Int)^(r+k)) (power T (u*p^k)) := by
  rw [power_mul]
  exact primePower_lift_iter hr h k

theorem period_lift {T : Mat2} {p r u : Nat} (hr : 1≤r)
    (h : ModIdentity ((p:Int)^r) (power T u)) :
    ModIdentity ((p:Int)^(r+1)) (power T (u*p)) := by
  simpa only [Nat.pow_one] using period_lift_iter hr h 1

/-- The starting depth matters, even for an invertible matrix. -/
theorem depth_zero_failure :
    let T : Mat2 := ⟨-1,0,0,-1⟩
    ModIdentity (3^0:Int) (power T 1) ∧ ¬ ModIdentity (3^1:Int) (power T (1*3)) := by
  constructor
  · exact ⟨⟨-2,0,0,-2⟩,by decide⟩
  · rintro ⟨B,hB⟩
    have h := congrArg Mat2.a hB
    change (-1:Int)=1+3*B.a at h
    omega

end Mat2
end MatrixPowerLift

#print axioms MatrixPowerLift.Mat2.first_order
#print axioms MatrixPowerLift.Mat2.primePower_lift
#print axioms MatrixPowerLift.Mat2.primePower_lift_iter

#print axioms MatrixPowerLift.Mat2.period_lift
#print axioms MatrixPowerLift.Mat2.period_lift_iter
#print axioms MatrixPowerLift.Mat2.depth_zero_failure
