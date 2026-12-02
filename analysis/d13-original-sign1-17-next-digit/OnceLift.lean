import FirstSquare

namespace D13DigitLift

open D13Eligibility

set_option maxRecDepth 6500
set_option maxHeartbeats 5000000

def markedOnceUpperRead (a b : Nat) : Nat :=
  (18-(traceResidue ((13*a)%17) ((9*b)%17))^2%17)%17

private theorem once_reads_nonzero_checked :
    (List.range 17).all (fun a =>
      (List.range 17).all (fun b =>
        decide (acceptsOnce a b=true → markedOnceUpperRead a b ≠ 0))) = true := by
  decide +kernel

theorem once_accepted_upper_read_nonzero {a b : Nat}
    (ha : a<17) (hb : b<17) (accepted : acceptsOnce a b=true) :
    markedOnceUpperRead a b≠0 := by
  exact of_decide_eq_true (List.all_eq_true.mp
    (List.all_eq_true.mp once_reads_nonzero_checked a (List.mem_range.mpr ha))
    b (List.mem_range.mpr hb)) accepted

/-- At mark one the accepted first reads are units. Arbitrary next
digits of the two read values have local square roots. The upper value
is understood after division by 17². -/
theorem once_next_reads_lift {a b lower upper : Nat}
    (ha : a<17) (hb : b<17) (accepted : acceptsOnce a b=true)
    (hl : lower%17=9) (hu : upper%17=markedOnceUpperRead a b) :
    Square289 lower ∧ Square289 upper := by
  have hsq : square17 (markedOnceUpperRead a b)=true :=
    (Bool.and_eq_true_iff.mp accepted).2
  refine ⟨(square289_iff lower).mpr (Or.inr ?_), (square289_iff upper).mpr (Or.inr ?_)⟩
  · rw [hl]
    decide +kernel
  · rw [hu]
    exact ⟨once_accepted_upper_read_nonzero ha hb accepted,hsq⟩

end D13DigitLift
