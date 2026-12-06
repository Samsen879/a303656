import Secant

namespace D13AllDepth

open D13Gaussian.Native

set_option maxRecDepth 7000
set_option maxHeartbeats 5500000

def rowExponent (i : Nat) : Nat := F*(rowFirst+rowStep*i)

def RowControl (i r : Nat) : Prop :=
  let e := rowExponent i
  eLower≤e ∧ e≤upper ∧ e%rowStep=signedResidue ∧ e%96=1 ∧
    289∣e ∧ (e/289)%17=r ∧ ¬e∣originalN

theorem original_phase_addresses :
    RowControl 1385 3 ∧ RowControl 25950 3 ∧
      RowControl 243278 14 ∧ RowControl 502511 3 := by
  unfold RowControl
  decide +kernel

theorem native_control_reads :
    lowerRead (17^3) (rowExponent 1385/289)=3757 ∧
    lowerRead (17^3) (rowExponent 25950/289)=2941 ∧
    lowerRead (17^3) (rowExponent 243278/289)=3757 ∧
    lowerRead (17^2) (rowExponent 502511/289)=0 ∧
    lowerRead (17^3) (rowExponent 502511/289)=867 := by
  decide +kernel

private theorem square3757 : SquareAt 3 3757 :=
  (square_at_visible_valuation (v := 2) (d := 3) (u := 13) (by decide) (by decide)).mpr
    (by decide +kernel)

private theorem nonsquare2941 : ¬ SquareAt 3 2941 := by
  intro h
  exact (by decide : ¬ (1:Nat)%2=0)
    ((square_at_visible_valuation (v := 1) (d := 3) (u := 173) (by decide) (by decide)).mp h).1

private theorem nonsquare867 : ¬ SquareAt 3 867 := by
  intro h
  have hs := ((square_at_visible_valuation (v := 2) (d := 3) (u := 3)
    (by decide) (by decide)).mp h).2
  exact (by decide : ¬ D13Eligibility.square17 (3%17)=true) hs

/-- The previous controls are retained, with an actual positive
address on the other root branch at depth three. -/
theorem original_controls_at_depth_three :
    LocalMarkTwo 3 (rowExponent 1385/289) ∧
    ¬ LocalMarkTwo 3 (rowExponent 25950/289) ∧
    LocalMarkTwo 3 (rowExponent 243278/289) := by
  rw [native_mark_two_every_depth (by decide : 0<3)
    (by decide +kernel : (rowExponent 1385/289)%17≠0)]
  rw [native_mark_two_every_depth (by decide : 0<3)
    (by decide +kernel : (rowExponent 25950/289)%17≠0)]
  rw [native_mark_two_every_depth (by decide : 0<3)
    (by decide +kernel : (rowExponent 243278/289)%17≠0)]
  rw [native_control_reads.1,native_control_reads.2.1,native_control_reads.2.2.1]
  exact ⟨(square_gate_iff 3 3757).mp square3757,
    fun h => nonsquare2941 ((square_gate_iff 3 2941).mpr h),
    (square_gate_iff 3 3757).mp square3757⟩

/-- Same original sign and interval; the mark-two next digit passes,
but the even valuation has a nonsquare leading unit at depth three. -/
theorem new_third_digit_control :
    LocalMarkTwo 2 (rowExponent 502511/289) ∧ ¬ LocalMarkTwo 3 (rowExponent 502511/289) := by
  have hu : (rowExponent 502511/289)%17≠0 := by decide +kernel
  rw [native_mark_two_every_depth (by decide : 0<2) hu,
    native_mark_two_every_depth (by decide : 0<3) hu,
    native_control_reads.2.2.2.1,native_control_reads.2.2.2.2]
  exact ⟨(square_gate_iff 2 0).mp ⟨0,rfl⟩,fun h => nonsquare867 ((square_gate_iff 3 867).mpr h)⟩

/-- Both actual positive addresses survive every finite depth at 17.
Their global divisibility failures are recorded separately. -/
theorem both_positive_addresses_at_every_depth {d : Nat} (depth : 0<d) :
    LocalMarkTwo d (rowExponent 1385/289) ∧ LocalMarkTwo d (rowExponent 243278/289) :=
  ⟨every_local_depth_of_leading_read (v:=2) (u:=13) (by decide +kernel)
      (by decide) (by decide) (by decide) (by decide +kernel) native_control_reads.1 depth,
   every_local_depth_of_leading_read (v:=2) (u:=13) (by decide +kernel)
      (by decide) (by decide) (by decide) (by decide +kernel) native_control_reads.2.2.1 depth⟩

end D13AllDepth
