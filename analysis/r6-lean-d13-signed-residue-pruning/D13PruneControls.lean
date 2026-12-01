import D13NativePrune

namespace D13PruneControls

open D13ResiduePrune

/-- The positive ordered pair retains both original orientations. The
swapped ordered factors have the same product and trace. -/
theorem signed_control :
    OriginalPhase 312625 60813 74220 3588 ∧
    ¬ OriginalPhase 60813 312625 74220 3588 ∧
    (338 : Int)∣phaseRead 19011664125 74220 (312625%338) ∧
    ¬ (338 : Int)∣phaseRead 19011664125 74220 (60813%338) := by
  unfold OriginalPhase phaseRead
  decide +kernel

theorem positive_norms :
    realNum (60813-312625) 74220 = 338*(-1090) ∧
    imagNum (60813-312625) 74220 = 338*10038 ∧
    realNum (60813-312625) (74220+52*3588) = 338*5534 ∧
    imagNum (60813-312625) (74220+52*3588) = 338*12798 ∧
    ¬ (7 : Int)∣normRead 19011664125 (10215^2) (312625%7) ∧
    ¬ (7 : Int)∣normRead 19011664125 (3447^2) (312625%7) := by
  unfold realNum imagNum normRead
  decide +kernel

/-- The small fixed integer axes (6,72,49,633) pass both endpoints. -/
theorem integer_positive :
    OriginalPhase 406773 410953 (-8220) 3822 ∧
    ¬ (7 : Int)∣31451^2-31449^2 ∧ ¬ (7 : Int)∣31451^2-30585^2 := by
  unfold OriginalPhase
  decide +kernel

/-- With integer axes (6,36,9,89), only the minus endpoint has
an inert factor of 7. Both Gaussian outputs are integral. -/
theorem minus_only :
    OriginalPhase 14005 14985 (-11844) 702 ∧
    (7 : Int)∣normRead 209864925 (1017^2) 5 ∧
    ¬ (7 : Int)∣normRead 209864925 (585^2) 5 ∧
    realNum 980 (-11844) = 338*(-406) ∧ imagNum 980 (-11844) = 338*(-210) ∧
    realNum 980 (-11844+52*702) = 338*890 ∧ imagNum 980 (-11844+52*702) = 338*330 := by
  unfold OriginalPhase normRead realNum imagNum
  decide +kernel

/-- With integer axes (1,15,30,348), the plus endpoint fails the
7-nondivisibility read. The minus endpoint survives. -/
theorem plus_only :
    OriginalPhase 121273 152325 300 390 ∧
    ¬ (7 : Int)∣normRead 18472909725 (10455^2) 5 ∧
    (7 : Int)∣normRead 18472909725 (10425^2) 5 ∧
    realNum 31052 300 = 338*470 ∧ imagNum 31052 300 = 338*(-1098) ∧
    realNum 31052 (300+52*390) = 338*1190 ∧ imagNum 31052 (300+52*390) = 338*(-798) := by
  unfold OriginalPhase normRead realNum imagNum
  decide +kernel

theorem exact_even_shell :
    (7 : Int)^2∣10523^2-10425^2 ∧ ¬ (7 : Int)^3∣10523^2-10425^2 := by
  apply (norm_shell (p := 7) (X := 121273) (Y := 152325) (r := 121273%343)
    (M := 18472909725) (U := 10523) (H := 10425^2) (j := 2)
    (by decide +kernel) (by decide) (by decide) (by decide) (by decide)
    (by decide) (by decide)).mp
  unfold normRead
  decide +kernel

/-- An actual false rejection if the unit hypothesis is dropped. The
gap read, which has no left-unit hypothesis, gives the correct answer. -/
theorem nonunit_control :
    OriginalPhase 94717 113985 19068 2184 ∧
    (7 : Int)∣normRead 10796317245 (7959^2) 0 ∧
    ¬ (7 : Int)∣8027^2-7959^2 := by
  refine ⟨by unfold OriginalPhase; decide +kernel, by unfold normRead; decide +kernel,?_⟩
  apply mt (gap_exact (m := 7) (X := 94717) (Y := 113985)
    (M := 10796317245) (g := 4) (by decide +kernel) (by decide) (by decide)
    (by decide)).mpr
  unfold gapRead
  decide +kernel

theorem excluded_native_class {X Y U : Int} (xy : X*Y=D13NativePrune.M)
    (trace : X+Y=26*U) (r : X%7=3) :
    ¬ (OriginalPhase X Y D13NativePrune.I 4056 ∧
      D13NativePrune.Panel 7 U ∧ D13NativePrune.Panel 11 U) := by
  intro h
  have z := (D13NativePrune.native_masks xy trace).mp h
  omega

end D13PruneControls

#print axioms D13PruneControls.signed_control
#print axioms D13PruneControls.minus_only
#print axioms D13PruneControls.plus_only
#print axioms D13PruneControls.exact_even_shell
#print axioms D13PruneControls.nonunit_control
#print axioms D13PruneControls.excluded_native_class

#print axioms D13PruneControls.integer_positive
