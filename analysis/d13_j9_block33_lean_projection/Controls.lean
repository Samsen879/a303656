import Lanes

namespace D13Block33

open D13J9 SmallerFactor ProjectionArithmetic

theorem lanes_listed (l : Lane) : l ∈ lanes := by
  cases l <;> decide +kernel

theorem exact_counts :
    lanes.length = 8 ∧ lanes.Nodup ∧
    1+(hullHi-hullLo)/outerStride = oldCount ∧ oldCount = 22762636759 ∧
    (lanes.map (fun l => (row l).count)).sum = publishedTotal ∧
    publishedTotal = 10711829063 ∧ oldCount-publishedTotal = publishedRemoved ∧
    publishedRemoved = 12050807696 := by decide +kernel

theorem source_numeric_identity :
    scale = sourceScale ∧ physicalLow = sourcePhysicalLo ∧ physicalHigh = sourcePhysicalHi ∧
    quotientLow = sourceRawLo ∧ quotientHigh = sourceRawHi ∧
    (branch .b31).step = sourcePivotStride ∧ residue .b31 = sourcePivotResidue := by
  decide +kernel

theorem native_constants :
    nativeStride = 32*3^19 ∧ nativeResidue = 30776412785 ∧
    cofactorStride = 279072 ∧ cofactorResidue = 242897 ∧
    cofactorFloor = 373968869365265 ∧ laneStride = 279072 := by decide +kernel

theorem wrong_lower_cofactor :
    oldPivotFloor % 93024 = 56849 ∧ oldPivotFloor % 27 ≠ 5 ∧
    (cofactorFloor-cofactorStride) % cofactorStride = cofactorResidue ∧
    cofactorFloor-cofactorStride < oldPivotFloor := by decide +kernel

/-- The last lane's next term is the ceiling at the upper cut and is illegal. -/
theorem upper_rounding_adverse :
    (row .r14).last = 373968173313793 ∧
    roundUp upperCut (row .r14).residue laneStride = 373968173592865 ∧
    upperCut < 373968173592865 ∧ ¬ OnLane .r14 373968173592865 := by
  refine ⟨by decide +kernel, by decide +kernel, by decide +kernel, ?_⟩
  intro hx
  exact (by decide +kernel : ¬ 373968173592865 ≤ upperCut) (lane_iff.mp hx).2.1

theorem real_lane_endpoints :
    OnLane .r2 296728557121 ∧ OnLane .r14 373968173313793 := by
  exact ⟨⟨0, by decide +kernel, by decide +kernel⟩,
    ⟨1338978631, by decide +kernel, by decide +kernel⟩⟩

theorem hull_gate_reject :
    hullLo ≤ 296728589953 ∧ 296728589953 ≤ hullHi ∧
    296728589953 % outerStride = 1 ∧ ∀ l, ¬ OnLane l 296728589953 := by
  refine ⟨by decide +kernel, by decide +kernel, by decide +kernel, ?_⟩
  intro l hl
  have h := lane_label hl
  cases l <;> simp [row] at h

/-- The compact source's wrong-j exponent passes the physical bounds and sign mod
32, but fails the full j=9 signed quotient phase. -/
theorem wrong_phase_control :
    physicalLow ≤ wrongPhaseExponent ∧ wrongPhaseExponent ≤ physicalHigh ∧
    wrongPhaseExponent % scale = 0 ∧ wrongPhaseExponent % 32 = 17 ∧
    (wrongPhaseExponent / scale) % nativeStride ≠ nativeResidue := by decide +kernel

end D13Block33

#print axioms ProjectionArithmetic.ceilDiv_le_iff
#print axioms ProjectionArithmetic.roundUp_le_iff
#print axioms ProjectionArithmetic.le_roundDown_iff
#print axioms ProjectionArithmetic.quotient_from_stock
#print axioms D13Block33.signed_window
#print axioms D13Block33.signed_residue
#print axioms D13Block33.signed_quotient_box
#print axioms D13Block33.prior_pivot_window
#print axioms D13Block33.past_closed_pivot
#print axioms D13Block33.cofactor_class
#print axioms D13Block33.tightened_cofactor_floor
#print axioms D13Block33.cofactor_and_gates
#print axioms D13Block33.row_geometry
#print axioms D13Block33.exact_lane
#print axioms D13Block33.lane_iff
#print axioms D13Block33.lane_crt
#print axioms D13Block33.projected_lane_bounds
#print axioms D13Block33.lane_label
#print axioms D13Block33.lanes_disjoint
#print axioms D13Block33.unique_address
#print axioms D13Block33.lane_cover
#print axioms D13Block33.remaining_candidate_projection
#print axioms D13Block33.lanes_listed
#print axioms D13Block33.exact_counts
#print axioms D13Block33.source_numeric_identity
#print axioms D13Block33.native_constants
#print axioms D13Block33.wrong_lower_cofactor
#print axioms D13Block33.upper_rounding_adverse
#print axioms D13Block33.real_lane_endpoints
#print axioms D13Block33.hull_gate_reject
#print axioms D13Block33.wrong_phase_control
