import NativeData

namespace NativeBlock31

open PrimewiseOrder

set_option maxRecDepth 4000

def reductions : List (Nat × PowerRow) :=
  [(2, reduction2), (17, reduction17), (19, reduction19)]

theorem exact_inputs :
    2^3634 ≤ modulus ∧ modulus < 2^3635 ∧ base = 3 ∧ order = 5168 ∧
      factors = [2, 2, 2, 2, 17, 19] ∧ checkFactorization order factors = true := by
  decide +kernel

theorem exact_power_rows :
    checkPower base modulus order full = true ∧ full.residue = 1 ∧
      checkReduction base modulus order 2 reduction2 = true ∧
      checkReduction base modulus order 17 reduction17 = true ∧
      checkReduction base modulus order 19 reduction19 = true := by
  decide +kernel

theorem block31_accepted :
    checkBinaryStock base modulus order factors full reductions = true := by
  decide +kernel

theorem block31_primewise_order {p : Nat} (hp : IsPrime p) (hDiv : p ∣ modulus) :
    ExactOrder 3 p 5168 :=
  check_binary_stock_sound block31_accepted hp hDiv

def omitted19 : List (Nat × PowerRow) := [(2, reduction2), (17, reduction17)]

theorem omitted_prime_rejected :
    checkBinaryStock base modulus order factors full omitted19 = false ∧
    checkFactorization order [2, 2, 2, 2, 17] = false := by
  decide +kernel

def changed17 : PowerRow := { reduction17 with residue := reduction17.residue + 1 }

def changedReductions : List (Nat × PowerRow) :=
  [(2, reduction2), (17, changed17), (19, reduction19)]

/-- The gcd alone cannot detect this +1 alteration of the canonical residue. -/
theorem changed_residue_rejected :
    changed17.residue < modulus ∧ residueGcd modulus changed17.residue = 1 ∧
      checkPower base modulus (order/17) changed17 = false ∧
      checkBinaryStock base modulus order factors full changedReductions = false := by
  decide +kernel

end NativeBlock31
