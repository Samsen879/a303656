import Std

namespace D13Ratio

def Shell (p : Int) (k : Nat) (n : Int) : Prop := p^k∣n ∧ ¬ p^(k+1)∣n

def Lower (g I : Int) : Int × Int := (5*g+12*I,-12*g+5*I)

def Upper (g I T : Int) : Int × Int := Lower g (I+52*T)

def Integral338 (z : Int × Int) : Prop := (338 : Int)∣z.1 ∧ (338 : Int)∣z.2

def PhysicalRows (P Q X Y D E L R : Int) : Prop :=
  P=D^2*L ∧ Q=E^2*R ∧ X=E^2*L ∧ Y=D^2*R

theorem square_products {P Q X Y D E L R : Int}
    (h : PhysicalRows P Q X Y D E L R) :
    P*X=(D*E*L)^2 ∧ Q*Y=(D*E*R)^2 ∧ X*Y=P*Q := by
  obtain ⟨p,q,x,y⟩ := h
  rw [p,q,x,y]
  constructor
  · grind only
  constructor <;> grind only

theorem square_strip {p z n : Int} {a : Nat} (pn : p≠0)
    (eq : z^2=(p^a)^2*n) : ∃ w : Int, w^2=n := by
  have d : (p^a)^2∣z^2 := ⟨n,eq⟩
  obtain ⟨w,e⟩ := (Int.pow_dvd_pow_iff (by decide : (2:Nat)≠0)).mp d
  have z2 : (p^a)^2*w^2=(p^a)^2*n := by rw [e] at eq; grind only
  exact ⟨w, Int.eq_of_mul_eq_mul_left (Int.pow_ne_zero (Int.pow_ne_zero pn)) z2⟩

theorem odd_square {p n : Int} (ker : ∀ z : Int, p∣z^2 → p∣z)
    (h : Shell p 1 n) : ¬ ∃ z : Int, z^2=n := by
  rintro ⟨z,rfl⟩
  have z1 := ker z (by simpa only [Int.pow_one] using h.1)
  exact h.2 ((Int.pow_dvd_pow_iff (by decide : (2:Nat)≠0)).mpr z1)

theorem quartic_identity {P Q X Y U : Int} (xy : X*Y=P*Q) (tr : X+Y=26*U) :
    (P*Q+X^2)^2=676*X^2*U^2 := by
  have e : P*Q+X^2=X*(26*U) := by grind only
  rw [e]
  grind only

theorem signed_output {g I T : Int} (t : (13 : Int)∣T) :
    Integral338 (Lower g I) ↔ Integral338 (Upper g I T) := by
  obtain ⟨k,hk⟩ := t
  unfold Integral338 Upper Lower
  constructor
  · rintro ⟨⟨a,ha⟩,⟨b,hb⟩⟩
    exact ⟨⟨a+24*k,by omega⟩,⟨b+10*k,by omega⟩⟩
  · rintro ⟨⟨a,ha⟩,⟨b,hb⟩⟩
    exact ⟨⟨a-24*k,by omega⟩,⟨b-10*k,by omega⟩⟩

theorem lift_product {p r s a b c M : Int} (pn : p≠0) (head : M=r*s+p*c) :
    (p^2∣(r+p*a)*(s+p*b)-M) ↔ (p∣r*b+s*a-c) := by
  have eq : (r+p*a)*(s+p*b)-M=p*(r*b+s*a-c)+p^2*(a*b) := by grind only
  have h : p^2∣p^2*(a*b) := Int.dvd_mul_of_dvd_left (Int.dvd_refl _)
  rw [eq]
  constructor
  · intro d
    have z := Int.dvd_sub d h
    rw [show p*(r*b+s*a-c)+p^2*(a*b)-p^2*(a*b)=p*(r*b+s*a-c) by omega,
      Int.pow_succ,Int.pow_one,Int.mul_dvd_mul_iff_left pn] at z
    exact z
  · intro d
    have z : p^2∣p*(r*b+s*a-c) := by
      rw [Int.pow_succ,Int.pow_one,Int.mul_dvd_mul_iff_left pn]
      exact d
    exact Int.dvd_add z h

theorem lift_square {p r a c n : Int} (pn : p≠0) (head : n=r^2+p*c) :
    (p^2∣(r+p*a)^2-n) ↔ (p∣2*r*a-c) := by
  have mulHead : n=r*r+p*c := by rw [head,Int.pow_succ,Int.pow_one]
  have d := lift_product (r := r) (s := r) (a := a) (b := a) pn mulHead
  rw [show r*a+r*a=2*r*a by grind only] at d
  simpa only [Int.pow_succ, Int.pow_zero, Int.one_mul] using d

private theorem modSquare (a m : Int) : a^2%m=(a%m)^2%m := by
  rw [Int.pow_succ,Int.pow_one,Int.pow_succ,Int.pow_one]
  exact Int.mul_emod a a m

private theorem sq73 :
    ∀ r w : Fin 73,
      (((35+(r.val:Int)^2)^2-676*(r.val:Int)^2)%73=0) →
      (69*(r.val:Int))%73≠(w.val:Int)^2%73 := by
  decide +kernel

/-- This local square-ratio obstruction accepts any signed orientation and
uses no denominator search or coprimality hypothesis. -/
theorem ratio73 {P Q X Y U Z : Int}
    (p : P%73=69) (q : Q%73=46) (pair : X*Y=P*Q) (trace : X+Y=26*U)
    (hit : U^2%73=1) (sq : P*X=Z^2) : False := by
  let r : Fin 73 := ⟨(X%73).toNat,by omega⟩
  let w : Fin 73 := ⟨(Z%73).toNat,by omega⟩
  have rr : (r.val:Int)=X%73 := Int.toNat_of_nonneg (by omega)
  have ww : (w.val:Int)=Z%73 := Int.toNat_of_nonneg (by omega)
  have m0 : (P*Q)%73=35 := by rw [Int.mul_emod,p,q]; decide
  have z0 := quartic_identity pair trace
  have lhs : ((P*Q+X^2)^2)%73=(35+(X%73)^2)^2%73 := by
    rw [modSquare,Int.add_emod,m0,modSquare X]
    rw [Int.add_emod_emod]
    exact (modSquare _ _).symm
  have rhs : (676*X^2*U^2)%73=(676*(X%73)^2)%73 := by
    rw [Int.mul_emod _ (U^2),hit,Int.mul_one,Int.emod_emod,
      Int.mul_emod,modSquare X,← Int.mul_emod]
  have probe : ((35+(X%73)^2)^2-676*(X%73)^2)%73=0 := by
    have same := congrArg (fun z : Int => z%73) z0
    change ((P*Q+X^2)^2)%73=(676*X^2*U^2)%73 at same
    rw [lhs,rhs] at same
    exact Int.emod_eq_emod_iff_emod_sub_eq_zero.mp same
  have v : (69*(X%73))%73=(Z%73)^2%73 := by
    have s := congrArg (fun z : Int => z%73) sq
    change (P*X)%73=Z^2%73 at s
    rw [Int.mul_emod P X,p,modSquare Z] at s
    exact s
  exact sq73 r w (by rwa [rr]) (by rwa [rr,ww])

theorem reject_rows73 {P Q X Y U D E L R : Int}
    (p : P%73=69) (q : Q%73=46) (trace : X+Y=26*U) (hit : U^2%73=1) :
    ¬ PhysicalRows P Q X Y D E L R := by
  intro h
  obtain ⟨sx,_,xy⟩ := square_products h
  exact ratio73 p q xy trace hit sx

private theorem kernel53Table : ∀ r : Fin 53, (r.val:Int)^2%53=0 → r.val=0 := by
  decide +kernel

theorem kernel53 (z : Int) (d : (53 : Int)∣z^2) : (53 : Int)∣z := by
  let r : Fin 53 := ⟨(z%53).toNat,by omega⟩
  have h : (r.val:Int)=z%53 := Int.toNat_of_nonneg (by omega)
  have k := kernel53Table r (by rw [h,← modSquare]; exact Int.emod_eq_zero_of_dvd d)
  rw [Int.dvd_iff_emod_eq_zero]
  omega

/-- Exact valuation one of the left square product is an independent
rejection, including if the trace marker and an unnormalized square mod p pass. -/
theorem reject_nonunit53 {P Q X Y D E L R : Int} (h : Shell 53 1 (P*X)) :
    ¬ PhysicalRows P Q X Y D E L R := by
  intro row
  exact odd_square kernel53 h ⟨D*E*L,(square_products row).1.symm⟩

end D13Ratio

#print axioms D13Ratio.square_products
#print axioms D13Ratio.square_strip
#print axioms D13Ratio.signed_output
#print axioms D13Ratio.reject_rows73
#print axioms D13Ratio.reject_nonunit53

#print axioms D13Ratio.lift_product

#print axioms D13Ratio.lift_square
