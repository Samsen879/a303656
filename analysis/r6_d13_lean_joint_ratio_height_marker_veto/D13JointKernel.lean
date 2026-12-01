import Std

namespace D13JointKernel
set_option maxRecDepth 3000
set_option maxHeartbeats 0

/-- Two shared exponent residues glue just when their parity agrees. -/
theorem exponentCRT : ∀ a : Fin 6, ∀ b : Fin 22,
    (∃ e : Fin 66, e.val%6=a.val ∧ e.val%22=b.val) ↔ a.val%2=b.val%2 := by
  decide +kernel

/-- The determinant increases once the selected factor increases and its
exact complementary factor decreases. -/
theorem material_tail {B x₂ x K₂ K d t U : Int}
    (xd : x₂≤x) (kd : K≤K₂) (dp : 0≤d) (tp : 0≤t)
    (z₂ : 0≤169*x₂*d-K₂*t)
    (head : 169*(2*B^2+25) < (13*B)^2+(169*x₂*d-K₂*t)^2)
    (ht : U^2≤2*B^2+25) :
    ¬ ∃ X Y : Int, X*Y=(13*B)^2+(169*x*d-K*t)^2 ∧ X+Y=26*U := by
  rintro ⟨X,Y,prod,tr⟩
  have dx := Int.mul_le_mul_of_nonneg_right xd dp
  have kx := Int.mul_le_mul_of_nonneg_right kd tp
  have zz : 169*x₂*d-K₂*t≤169*x*d-K*t := by
    have e : 169*x₂*d=169*(x₂*d) := by grind only
    have f : 169*x*d=169*(x*d) := by grind only
    omega
  have sq : (169*x₂*d-K₂*t)^2≤(169*x*d-K*t)^2 := by
    rw [Int.pow_succ,Int.pow_one,Int.pow_succ,Int.pow_one]
    exact Int.mul_le_mul zz zz z₂ (by omega)
  have h : 0≤(Y-X)^2 := Int.pow_nonneg_of_even (by decide)
  have e : (X+Y)^2=(Y-X)^2+4*(X*Y) := by grind only
  rw [prod,tr,show (26*U)^2=676*U^2 by grind only] at e
  have eB : (13*B)^2=169*B^2 := by grind only
  omega

end D13JointKernel

#print axioms D13JointKernel.exponentCRT
#print axioms D13JointKernel.material_tail
