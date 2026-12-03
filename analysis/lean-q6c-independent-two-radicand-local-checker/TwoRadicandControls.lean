import TwoRadicand
import NativeF36

namespace TwoRadicandControls

open TwoRadicand
open NativeF34Data (A sigma L0 L1)

set_option maxHeartbeats 2000000
set_option maxRecDepth 2048
set_option exponentiation.threshold 100000

theorem f34_report :
    report 31 A sigma NativeF34Data.T = some ⟨11,29,false,false⟩ := by decide

theorem f36_report :
    report 37 A sigma NativeF36.T = some ⟨8,8,false,false⟩ := by decide

theorem original_integer_obstructions :
    (¬ ∃ L : Int, L*L = lower sigma NativeF34Data.T) ∧
    (¬ ∃ M : Int, M*M = upper A sigma NativeF34Data.T) ∧
    (¬ ∃ L : Int, L*L = lower sigma NativeF36.T) ∧
    (¬ ∃ M : Int, M*M = upper A sigma NativeF36.T) := by
  obtain ⟨h34L,h34M⟩ := report_integer_obstructions f34_report
  obtain ⟨h36L,h36M⟩ := report_integer_obstructions f36_report
  exact ⟨h34L rfl,h34M rfl,h36L rfl,h36M rfl⟩

theorem native_false_local_pass :
    report 3 A sigma NativeF34Data.T = some ⟨1,1,true,true⟩ ∧
    report 3 A sigma NativeF36.T = some ⟨1,1,true,true⟩ ∧
    ¬ASide A sigma NativeF34Data.T L0 L1 ∧ ¬ASide A sigma NativeF36.T L0 L1 := by
  exact ⟨by decide,by decide,report_rules_out_ASide f34_report (Or.inl rfl),
    report_rules_out_ASide f36_report (Or.inr rfl)⟩

/-- Include one passing bit on either side, including the zero square residue. -/
theorem one_sided_and_higher_precision :
    report 3 1 2 1 = some ⟨1,2,true,false⟩ ∧
    report 3 1 3 1 = some ⟨2,0,false,true⟩ ∧
    report 3 1 4 1 = some ⟨0,1,true,true⟩ ∧
    report 9 1 4 1 = some ⟨3,1,false,true⟩ ∧
    report 0 1 4 1 = none := by decide

theorem exact_positive :
    ASide 2 122 1 (-11) (-11) ∧ report 3 2 122 1 = some ⟨1,0,true,true⟩ :=
  ⟨⟨by decide,1,2,by decide,by decide,by decide,by decide,by decide,by decide,by decide⟩,
    by decide⟩

/-- Even exact squares can fail the original inverse divisibility. -/
theorem exact_squares_fail_inverse :
    (-2:Int)*(-2) = lower 5 1 ∧ (28:Int)*28 = upper 15 5 1 ∧
    ¬ASide 15 5 1 (-2) (-2) := by
  refine ⟨by decide,by decide,?_⟩
  intro hw
  obtain ⟨_,L,M,hlo,hhi,_,hMpos,_,_,hMsq,h26,_⟩ :=
    (aSide_iff_signedInverse ..).mp hw
  have hLe : L = -2 := by omega
  have hMprod : (M-28)*(M+28) = 0 := by
    have hMsq' : M*M = 784 := hMsq
    calc
      (M-28)*(M+28) = M*M-784 := by grind
      _ = 0 := by omega
  have hMe : M = 28 := by
    rcases Int.mul_eq_zero.mp hMprod with h | h <;> omega
  rw [hLe,hMe] at h26
  exact (by decide : ¬(26:Int) ∣ 28-(-2)) h26

end TwoRadicandControls

#print axioms TwoRadicandControls.f34_report
#print axioms TwoRadicandControls.f36_report
#print axioms TwoRadicandControls.original_integer_obstructions
#print axioms TwoRadicandControls.native_false_local_pass
#print axioms TwoRadicandControls.one_sided_and_higher_precision
#print axioms TwoRadicandControls.exact_positive
#print axioms TwoRadicandControls.exact_squares_fail_inverse
