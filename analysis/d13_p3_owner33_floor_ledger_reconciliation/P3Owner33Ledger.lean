import Std

namespace P3Owner33Ledger

/-- Once one labeled factor has the raised floor, two common-floor factors
suffice to contradict the upper e cut. Additional copies can only increase
the product. The divisor and stock premises must supply the raised floor. -/
theorem one_raised_floor_excludes {p3 cutoff B R cap s a b c : Nat}
    (hcap : cap < p3*(cutoff+1)*(R*B*B))
    (hs : cutoff < s) (ha : R ≤ a) (hb : B ≤ b) (hc : B ≤ c)
    (he : p3*s*(a*b*c) ≤ cap) : False := by
  have hf := Nat.mul_le_mul_left p3 (by omega : cutoff+1 ≤ s)
  have hp := Nat.mul_le_mul (Nat.mul_le_mul ha hb) hc
  exact (Nat.not_le_of_lt hcap) (Nat.le_trans (Nat.mul_le_mul hf hp) he)

def eMax : Nat := 6182504721181719864649965336131991909024182184542026695705
def p3 : Nat := 55432752090077377
def common : Nat := 296728550909
def raised : Nat := 800000008705
def cutoff : Nat := 1588372

theorem native_quotient : eMax / (p3*raised*common*common) = 1583395 := by decide

theorem native_threshold :
    p3*(cutoff+1)*(797492942687*common*common) ≤ eMax ∧
    eMax < p3*(cutoff+1)*(797492942688*common*common) := by decide

theorem native_owner33 {s a b c : Nat}
    (hs : cutoff < s) (ha : raised ≤ a) (hb : common ≤ b) (hc : common ≤ c)
    (he : p3*s*(a*b*c) ≤ eMax) : False :=
  one_raised_floor_excludes (by decide) hs ha hb hc he

end P3Owner33Ledger

#print axioms P3Owner33Ledger.one_raised_floor_excludes
#print axioms P3Owner33Ledger.native_quotient
#print axioms P3Owner33Ledger.native_threshold
#print axioms P3Owner33Ledger.native_owner33
