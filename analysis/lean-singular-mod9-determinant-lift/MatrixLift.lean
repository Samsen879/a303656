import Affine

namespace SingularLift

structure Matrix where
  a : Int
  b : Int
  c : Int
  d : Int
  deriving Repr, DecidableEq

theorem Matrix.ext {m n : Matrix} (ha : m.a=n.a) (hb : m.b=n.b)
    (hc : m.c=n.c) (hd : m.d=n.d) : m=n := by
  cases m
  cases n
  cases ha
  cases hb
  cases hc
  cases hd
  rfl

def zero : Matrix := ⟨0,0,0,0⟩

def Matrix.det (m : Matrix) := m.a*m.d-m.b*m.c

def Matrix.frob (m : Matrix) := m.a*m.a+m.b*m.b+m.c*m.c+m.d*m.d

def inRange (n x : Int) : Prop := 0≤x ∧ x<n

def Matrix.canonical (n : Int) (m : Matrix) : Prop :=
  inRange n m.a ∧ inRange n m.b ∧ inRange n m.c ∧ inRange n m.d

def Matrix.reduce3 (m : Matrix) : Matrix := ⟨m.a%3,m.b%3,m.c%3,m.d%3⟩

def Matrix.highDigits (m : Matrix) : Matrix := ⟨m.a/3,m.b/3,m.c/3,m.d/3⟩

def lift (b e : Matrix) : Matrix := ⟨b.a+3*e.a,b.b+3*e.b,b.c+3*e.c,b.d+3*e.d⟩

def derivative (b e : Matrix) : Int := b.d*e.a-b.c*e.b-b.b*e.c+b.a*e.d

theorem determinant_expansion (b e : Matrix) :
    (lift b e).det = b.det+3*derivative b e+9*e.det := by
  simp only [Matrix.det,lift,derivative,Int.add_mul,Int.mul_add,Int.mul_sub,Int.mul_assoc]
  have a : e.a*b.d=b.d*e.a := Int.mul_comm _ _
  have b' : e.b*b.c=b.c*e.b := Int.mul_comm _ _
  have c : b.a*(3*e.d)=3*(b.a*e.d) := Int.mul_left_comm _ _ _
  have d : b.b*(3*e.c)=3*(b.b*e.c) := Int.mul_left_comm _ _ _
  have e₁ : e.a*(3*e.d)=3*(e.a*e.d) := Int.mul_left_comm _ _ _
  have e₂ : e.b*(3*e.c)=3*(e.b*e.c) := Int.mul_left_comm _ _ _
  rw [a,b',c,d,e₁,e₂]
  omega

theorem lift_reduce {b e : Matrix} (h : b.canonical 3) : (lift b e).reduce3=b := by
  obtain ⟨⟨a0,a3⟩,⟨b0,b3⟩,⟨c0,c3⟩,⟨d0,d3⟩⟩ := h
  apply Matrix.ext <;> simp only [Matrix.reduce3,lift] <;> omega

theorem lift_high {b e : Matrix} (h : b.canonical 3) : (lift b e).highDigits=e := by
  obtain ⟨⟨a0,a3⟩,⟨b0,b3⟩,⟨c0,c3⟩,⟨d0,d3⟩⟩ := h
  apply Matrix.ext <;> simp only [Matrix.highDigits,lift] <;> omega

theorem lift_split (m : Matrix) : lift m.reduce3 m.highDigits=m :=
  Matrix.ext (Int.emod_add_mul_ediv m.a 3) (Int.emod_add_mul_ediv m.b 3)
    (Int.emod_add_mul_ediv m.c 3) (Int.emod_add_mul_ediv m.d 3)

theorem lift_bounded {b e : Matrix} (hb : b.canonical 3) (he : e.canonical 3) :
    (lift b e).canonical 9 := by
  obtain ⟨⟨ba0,ba3⟩,⟨bb0,bb3⟩,⟨bc0,bc3⟩,⟨bd0,bd3⟩⟩ := hb
  obtain ⟨⟨ea0,ea3⟩,⟨eb0,eb3⟩,⟨ec0,ec3⟩,⟨ed0,ed3⟩⟩ := he
  simp only [Matrix.canonical,inRange,lift]
  exact ⟨⟨by omega,by omega⟩,⟨by omega,by omega⟩,⟨by omega,by omega⟩,⟨by omega,by omega⟩⟩

theorem high_bounded {m : Matrix} (h : m.canonical 9) : m.highDigits.canonical 3 := by
  obtain ⟨⟨a0,a9⟩,⟨b0,b9⟩,⟨c0,c9⟩,⟨d0,d9⟩⟩ := h
  simp only [Matrix.canonical,inRange,Matrix.highDigits]
  exact ⟨⟨by omega,by omega⟩,⟨by omega,by omega⟩,⟨by omega,by omega⟩,⟨by omega,by omega⟩⟩

def liftTarget (b : Matrix) (H : Int) := H/3-b.det/3

theorem lift_congruence (b e : Matrix) (H : Int) (hb : b.det%3=0) (hH : H%3=0) :
    (lift b e).det%9=H%9 ↔ (derivative b e)%3=(liftTarget b H)%3 := by
  rw [determinant_expansion]
  unfold liftTarget
  omega

theorem zero_det_exclusion {m : Matrix} (hz : m.reduce3=zero) : m.det%9=0 := by
  have eq := determinant_expansion m.reduce3 m.highDigits
  rw [lift_split,hz] at eq
  have zd : zero.det=0 := rfl
  have zδ : derivative zero m.highDigits=0 := by simp [derivative,zero]
  rw [zd,zδ] at eq
  omega

abbrev Fiber (b : Matrix) (H : Int) :=
  {m : Matrix // m.canonical 9 ∧ m.reduce3=b ∧ m.det%9=H%9}

theorem zero_cannot_lift {H : Int} (h : H%9≠0) (w : Fiber zero H) : False :=
  h (w.property.2.2.symm.trans (zero_det_exclusion w.property.2.1))

theorem zero_cannot_lift_3 (w : Fiber zero 3) : False := zero_cannot_lift (by decide) w

theorem zero_cannot_lift_6 (w : Fiber zero 6) : False := zero_cannot_lift (by decide) w

end SingularLift
