import Certificate

namespace PrimewiseOrder

def digit (b : Bool) : Nat := if b then 1 else 0

def appendDigit (e : Nat) (b : Bool) : Nat := 2*e + digit b

def exponentOf (bits : List Bool) : Nat := bits.foldl appendDigit 0

def squareStep (a m r : Nat) (b : Bool) : Nat :=
  let square := r*r % m
  if b then (square * (a % m)) % m else square

def powerByBits (a m : Nat) (bits : List Bool) : Nat :=
  bits.foldl (squareStep a m) (1 % m)

theorem square_step_exact (a m e : Nat) (b : Bool) :
    squareStep a m (a^e % m) b = a^(appendDigit e b) % m := by
  cases b
  · simp only [squareStep, Bool.false_eq_true, if_false, appendDigit, digit, Nat.add_zero,
      Nat.two_mul, Nat.pow_add]
    exact (Nat.mul_mod (a^e) (a^e) m).symm
  · simp only [squareStep, if_true, appendDigit, digit, Nat.two_mul, Nat.pow_add_one, Nat.pow_add]
    rw [← Nat.mul_mod (a^e) (a^e) m, ← Nat.mul_mod (a^e*a^e) a m]

private theorem bit_fold_exact (a m : Nat) (bits : List Bool) (e : Nat) :
    bits.foldl (squareStep a m) (a^e % m) = a^(bits.foldl appendDigit e) % m := by
  induction bits generalizing e with
  | nil => rfl
  | cons b bs ih =>
    simp only [List.foldl_cons, square_step_exact]
    exact ih (appendDigit e b)

theorem power_by_bits_exact (a m : Nat) (bits : List Bool) :
    powerByBits a m bits = a^(exponentOf bits) % m := by
  simpa only [powerByBits, exponentOf, Nat.pow_zero] using bit_fold_exact a m bits 0

structure PowerRow where
  bits : List Bool
  residue : Nat

def checkPower (a m e : Nat) (row : PowerRow) : Bool :=
  (exponentOf row.bits == e) && (powerByBits a m row.bits == row.residue)

theorem check_power_sound {a m e : Nat} {row : PowerRow}
    (h : checkPower a m e row = true) : a^e % m = row.residue := by
  simp only [checkPower, Bool.and_eq_true_iff, beq_iff_eq] at h
  rw [power_by_bits_exact, h.1] at h
  exact h.2

def residueGcd (m residue : Nat) : Nat := Nat.gcd ((residue + (m-1)) % m) m

def checkReduction (a m k q : Nat) (row : PowerRow) : Bool :=
  checkPower a m (k/q) row && (residueGcd m row.residue == 1)

theorem check_reduction_sound {a m k q : Nat} {row : PowerRow}
    (ha : 0 < a) (hm : 0 < m) (h : checkReduction a m k q row = true) :
    Nat.gcd (a^(k/q)-1) m = 1 := by
  have ⟨hPow, hGcd⟩ := Bool.and_eq_true_iff.mp h
  have hRow : row.residue = powMod a (k/q) m :=
    (check_power_sound hPow).symm.trans (powMod_exact _ _ _).symm
  have hNorm : residueGcd m row.residue = Nat.gcd (a^(k/q)-1) m := by
    rw [residueGcd, hRow]
    exact gcd_normalized_minus_one hm (Nat.pow_pos ha)
  exact hNorm.symm.trans (beq_iff_eq.mp hGcd)

/-- Modulus and exponent are fixed by the caller. Listed factor multiplicities must be complete. -/
def checkBinaryStock (a m k : Nat) (factors : List Nat) (full : PowerRow)
    (reductions : List (Nat × PowerRow)) : Bool :=
  decide (0 < a ∧ 1 < m ∧ 0 < k) &&
    checkFactorization k factors &&
    checkPower a m k full && (full.residue == 1) &&
    factors.all (fun q => reductions.any (fun (q', row) => (q' == q) && checkReduction a m k q row))

theorem check_binary_stock_sound {a m k p : Nat} {factors : List Nat} {full : PowerRow}
    {reductions : List (Nat × PowerRow)}
    (h : checkBinaryStock a m k factors full reductions = true)
    (hp : IsPrime p) (hpDvd : p ∣ m) : ExactOrder a p k := by
  simp only [checkBinaryStock, Bool.and_eq_true_iff, decide_eq_true_eq, beq_iff_eq] at h
  obtain ⟨⟨⟨⟨⟨ha, hm, hk⟩, hFactors⟩, hPower⟩, hOne⟩, hSteps⟩ := h
  refine exact_order_of_stock hk ((check_power_sound hPower).trans hOne) ?_ hp hpDvd
  intro q hq hqDvd
  have hMem := checked_factorization_support hFactors hq hqDvd
  obtain ⟨⟨q', row⟩, _, hOk⟩ := List.any_eq_true.mp (List.all_eq_true.mp hSteps q hMem)
  have hCheck : checkReduction a m k q row = true := (Bool.and_eq_true_iff.mp hOk).2
  exact check_reduction_sound ha (Nat.lt_trans (by decide : 0 < 1) hm) hCheck

end PrimewiseOrder
