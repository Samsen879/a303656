import Ordinary

namespace ValuationProduct.Ordinary

def divisorScale (m : Nat) : Rat :=
  if m%2=1 then 1/16 else if m%4=0 then 3/8 else 0

def divisorWeight (m : Nat) : Rat := divisorScale m/(m : Rat)

/-- Odd factors preserve both the odd and the multiple-of-four branches of a_m. -/
theorem divisorScale_odd (q m : Nat) (h : m%2=1) : divisorScale (q*m)=divisorScale q := by
  have modTwo : (q*m)%2=q%2 := by rw [Nat.mul_mod q m,h]; omega
  have residues : m%4=1 ∨ m%4=3 := by omega
  have modFour : (q*m)%4=0 ↔ q%4=0 := by
    rw [Nat.mul_mod q m]
    rcases residues with e | e <;> rw [e] <;> omega
  simp only [divisorScale,modTwo,modFour]

theorem divisorWeight_odd (q m : Nat) (h : m%2=1) :
    divisorWeight (q*m)=divisorWeight q/(m : Rat) := by
  rw [divisorWeight,divisorScale_odd q m h,divisorWeight,Rat.natCast_mul]
  simp only [Rat.div_def,Rat.inv_mul_rev]
  grind

private theorem odd_powers (p : Nat) (h : p%2=1) (i : Nat) : p^i%2=1 := by
  induction i with
  | zero => rfl
  | succ i ih => rw [Nat.pow_succ,Nat.mul_mod (p^i) p,ih,h]

private theorem inverse_power (r : Rat) (i : Nat) : (r^i)⁻¹=(r⁻¹)^i := by
  induction i with
  | zero => simp only [Rat.pow_zero]; decide +kernel
  | succ i ih => rw [Rat.pow_succ,Rat.inv_mul_rev,ih,Rat.pow_succ,Rat.mul_comm]

theorem divisor_split (q i k : Nat) :
    divisorWeight (q*3^i*5^k)=divisorWeight q*(3 : Rat)⁻¹^i*(5 : Rat)⁻¹^k := by
  rw [divisorWeight_odd _ _ (odd_powers 5 (by decide) k),
    divisorWeight_odd _ _ (odd_powers 3 (by decide) i)]
  simp only [Rat.natCast_pow,Rat.div_def,inverse_power]
  rfl

/-- The reciprocal powers in the local terms are exactly those in a_m. -/
theorem divisor_term (q i k : Nat) (f3 f5 : Factor)
    (h3 : f3.prime=3) (h5 : f5.prime=5) :
    divisorWeight (q*3^i*5^k)*f3.multiplier i*f5.multiplier k =
      divisorWeight q*(f3.coeff i*f5.coeff k) := by
  rw [divisor_split,coeff_as_multiplier f3,coeff_as_multiplier f5,Factor.recip,h3,Factor.recip,h5]
  grind

end ValuationProduct.Ordinary
