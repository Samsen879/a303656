import Witnesses

namespace EvenNorm

/-- For X = numerator / denominator and n = 2*m,
the left side tests X < n ≤ 2*X by crossing the positive denominator. -/
theorem physical_window (numerator denominator m : Nat) (positive : 0 < denominator) :
    (numerator < denominator*(2*m) ∧ denominator*(2*m) ≤ 2*numerator) ↔
      numerator/(2*denominator) < m ∧ m ≤ numerator/denominator := by
  rw [Nat.div_lt_iff_lt_mul (by omega : 0 < 2*denominator),Nat.le_div_iff_mul_le positive]
  have left : denominator*(2*m) = 2*(m*denominator) := by
    simp [Nat.mul_comm,Nat.mul_assoc]
  have right : m*(2*denominator) = 2*(m*denominator) := by
    simp [Nat.mul_comm,Nat.mul_assoc,Nat.mul_left_comm]
  rw [left,right]
  omega

/-- The corresponding initial interval is 1 ≤ n ≤ X. -/
theorem initial_window (numerator denominator m : Nat) (positive : 0 < denominator) :
    (0 < 2*m ∧ denominator*(2*m) ≤ numerator) ↔
      0 < m ∧ m ≤ numerator/(2*denominator) := by
  rw [Nat.le_div_iff_mul_le (by omega : 0 < 2*denominator)]
  have eq : denominator*(2*m) = m*(2*denominator) := by
    simp [Nat.mul_comm,Nat.mul_left_comm]
  rw [eq]
  omega

def halfWindow (numerator denominator : Nat) : List Nat :=
  List.range' (numerator/(2*denominator)+1) (numerator/denominator-numerator/(2*denominator))

theorem mem_halfWindow (numerator denominator m : Nat) :
    m ∈ halfWindow numerator denominator ↔
      numerator/(2*denominator) < m ∧ m ≤ numerator/denominator := by
  rw [halfWindow,List.mem_range'_1]
  omega

theorem physical_membership (numerator denominator m : Nat) (positive : 0 < denominator) :
    m ∈ halfWindow numerator denominator ↔
      numerator < denominator*(2*m) ∧ denominator*(2*m) ≤ 2*numerator :=
  (mem_halfWindow numerator denominator m).trans (physical_window numerator denominator m positive).symm

end EvenNorm
