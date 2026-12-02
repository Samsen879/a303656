import D13Original

namespace D13FiniteControl

open D13Finite

/-- This predicate illustrates the API. The original caller can include
the full marker conjunction without changing the completeness proof. -/
def heads (_ _ : Nat) (U : Int) : Prop := U%64=27 ∧ U%3=2

theorem toy_ceiling : ceiling 31449 44475 := by
  unfold ceiling
  decide +kernel

theorem toy_columns : Columns 6 637 72 633 1 1 31451 406773 410953 :=
  from_original_trace (a := 6) (s := 72) (d := 49) (t := 633)
    (by decide) (by decide) (by decide +kernel) (by decide +kernel)
    (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel) (by decide +kernel)

theorem toy_is_physical : headHeight 31449 31451 ∧ heads 1 1 31451 := by
  unfold headHeight heads
  decide +kernel

theorem toy_budget :
    (1 : Int)^2+3^2≤26*44475 ∧ (3 : Int)≤13*44475 := by
  have r := weighted_caps (l := 3) (r := 1) toy_columns (by decide : (31451 : Int)≤44475)
    (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
    (by decide) (by decide)
  simpa only [Int.natCast_one,Int.one_mul,Int.mul_one] using r

theorem toy_bad_complete :
    ∀ (D E : Nat) (U L R : Int), Columns 24 13 18 31017 D E U L R → ¬ headHeight 31449 U := by
  apply reject_all (A := 432) (S := 31017) (V := 44475)
  · decide
  · decide
  · exact toy_ceiling
  · decide +kernel

theorem toy_clip_pass : determinantPass 432 31017 6 637 72 633 44475=true := by
  exact (product_clip (A := 432) (S := 31017) (V := 44475) (delta := 1015431145)
    (x := 6) (J := 637) (K := 72) (Y := 633) (by decide) (by decide) (by decide)
    (by decide) (by decide +kernel) (by decide +kernel)).mpr (by decide +kernel)

theorem toy_finite :
    determinantPass 432 31017 6 637 72 633 44475=true ∧
    ∃ D E : Nat, ∃ U L R : Int, (D : Int)^2<26*44475 ∧ (E : Int)^2<26*44475 ∧
      Columns 6 637 72 633 D E U L R ∧ headHeight 31449 U ∧ heads D E U := by
  exact (finite_complete (A := 432) (S := 31017) (V := 44475)
    (by decide) (by decide) (by decide) (by decide) toy_ceiling heads).mp
    ⟨1,1,31451,406773,410953,toy_columns,toy_is_physical⟩

#print axioms toy_columns
#print axioms toy_bad_complete
#print axioms toy_clip_pass
#print axioms toy_finite

end D13FiniteControl
