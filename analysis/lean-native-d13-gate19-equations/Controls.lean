import Native

namespace D13Gate19

open RouteKernel

/-- Replay the physical inverse, signed height residue and two reads directly. -/
def checkNativeRead (c : Nat × Nat × Nat × Nat × Nat × Nat) : Bool :=
  let (x, u, invE, t, left, right) := c
  let e := nativeF * (firstU + stepU*x)
  let linear := 13 * rawH * (e % 19) % 19
  let sq := t*t % 19
  ((firstU + stepU*x) % 19 == u) && (e*invE % 19 == 1) &&
    ((rawG*rawN*invE % 19 + 19 - linear) % 19 == t) &&
    ((rawSigma + 19 - sq) % 19 == left) &&
    ((rawSigma + 52*rawA + 19 - sq) % 19 == right)

theorem original_control_reads :
    nativeControls.all checkNativeRead = true ∧
    (gate19.residues.contains 1 && !(gate19.residues.contains 16)) = true := by
  decide +kernel

theorem original_index_zero_rejected :
    previousResidues19.contains (firstU % 19) = false := by decide +kernel

theorem original_index_zero_cannot_satisfy {G N H sigma A k T L M : Nat}
    (h : RawResidues G N H sigma A) :
    ¬ Equations nativeF G N H sigma A firstU k T L M := by
  intro he
  have hPass := native_progression_passes19 (x := 0) h (by simpa using he)
  simp only [Nat.mul_zero, Nat.add_zero, original_index_zero_rejected] at hPass
  cases hPass

def syntheticGate : Gate :=
  {gate19 with invCoeff := 15, linearCoeff := 7, leftConstant := 1, rightConstant := 15}

theorem synthetic_true_equations : Equations 2 81 6 1 153 1 3 1 3 12 14 := by
  constructor <;> decide +kernel

theorem synthetic_true_case : 3 % 19 ∈ syntheticGate.residues :=
  accepts_of_equations (invF := 10) (invU := 13)
    (by constructor <;> decide +kernel) (by decide +kernel) (by decide +kernel)
    synthetic_true_equations

/-- Increasing sigma by 19 preserves the whole descriptor and acceptance. -/
theorem synthetic_false_direction :
    Coefficients syntheticGate 2 10 81 6 1 172 1 ∧
    3 % 19 ∈ syntheticGate.residues ∧
    ¬ ∃ k T L M, Equations 2 81 6 1 172 1 3 k T L M := by
  refine ⟨by constructor <;> decide +kernel, synthetic_true_case, ?_⟩
  rintro ⟨k,T,L,M,he⟩
  have hk : k*6 = 6 := he.quotient
  have hheight : T + 78 = 81*k := he.height
  have ht : T = 3 := by omega
  have hL := he.leftSquare
  rw [ht] at hL
  change L*L + 9 = 172 at hL
  by_cases hlo : L ≤ 12
  · have hsq : L*L ≤ 12*12 := Nat.mul_le_mul hlo hlo
    omega
  · have h13 : 13 ≤ L := by omega
    have hsq : 13*13 ≤ L*L := Nat.mul_le_mul h13 h13
    omega

end D13Gate19
