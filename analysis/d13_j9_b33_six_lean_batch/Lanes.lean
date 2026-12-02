import SignedProjection

namespace D13Block33

open D13J9 SmallerFactor ProjectionArithmetic

def laneStride : Nat := 17 * outerStride
def rawFirst (l : Lane) : Nat := roundUp hullLo (row l).residue laneStride
def cofactorCap (l : Lane) : Nat := roundDown (signedHi / rawFirst l) cofactorResidue cofactorStride
def lowerCut (l : Lane) : Nat := max (rawFirst l) (ceilDiv signedLo (cofactorCap l))
def upperCut : Nat := min hullHi (signedHi / cofactorFloor)
def laneProgression (l : Lane) : Progression := ⟨(row l).first, (row l).step, (row l).count⟩

theorem row_geometry (l : Lane) :
    (row l).residue % outerStride = 1 ∧ (row l).residue % 17 = (row l).gate ∧
    (row l).step = laneStride ∧ (row l).residue < laneStride ∧
    (row l).cofactorUpper = cofactorCap l ∧
    (row l).first = roundUp (lowerCut l) (row l).residue laneStride ∧
    (row l).last = roundDown upperCut (row l).residue laneStride ∧
    (row l).last = (laneProgression l).term ((row l).count-1) ∧
    (row l).count = 1 + ((row l).last-(row l).first)/laneStride := by
  cases l <;> decide +kernel

theorem exact_lane (l : Lane) :
    ExactWindow (laneProgression l) (lowerCut l) upperCut (row l).residue := by
  cases l <;> exact ⟨by decide +kernel, by decide +kernel, by decide +kernel,
    by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel⟩

def OnLane (l : Lane) (x : Nat) : Prop := ∃ i < (laneProgression l).count, x = (laneProgression l).term i

theorem lane_iff {l : Lane} {x : Nat} :
    OnLane l x ↔ lowerCut l ≤ x ∧ x ≤ upperCut ∧ x % (row l).step = (row l).residue :=
  (exact_lane l).address_iff.symm

private theorem lane_of_gate {x : Nat} (h : x % 17 ∈ gates17) :
    ∃ l : Lane, x % 17 = (row l).gate := by
  simp only [gates17, List.mem_cons, List.not_mem_nil, or_false] at h
  rcases h with h | h | h | h | h | h | h | h
  · exact ⟨.r2, h⟩
  · exact ⟨.r3, h⟩
  · exact ⟨.r4, h⟩
  · exact ⟨.r5, h⟩
  · exact ⟨.r12, h⟩
  · exact ⟨.r13, h⟩
  · exact ⟨.r14, h⟩
  · exact ⟨.r15, h⟩

theorem lane_crt {l : Lane} {x : Nat} (ho : x % outerStride = 1)
    (hGate : x % 17 = (row l).gate) : x % laneStride = (row l).residue := by
  obtain ⟨hOuter, h17, _, hLess, _⟩ := row_geometry l
  have hc := mod_lcm_eq_of_mod_eq (ho.trans hOuter.symm) (hGate.trans h17.symm)
  change x % laneStride = (row l).residue % laneStride at hc
  rwa [Nat.mod_eq_of_lt hLess] at hc

/-- The direction of each rounding follows from the product bounds and class constraints. -/
theorem projected_lane_bounds {l : Lane} {x y : Nat}
    (hx : hullLo ≤ x ∧ x ≤ hullHi) (hMod : x % laneStride = (row l).residue)
    (hyLo : cofactorFloor ≤ y) (hyMod : y % cofactorStride = cofactorResidue)
    (hProd : signedLo ≤ x*y ∧ x*y ≤ signedHi) :
    lowerCut l ≤ x ∧ x ≤ upperCut ∧ y ≤ cofactorCap l := by
  have hRaw : rawFirst l ≤ x :=
    (roundUp_le_iff (by decide +kernel : 0 < laneStride) hMod).mpr hx.1
  have hRawPos : 0 < rawFirst l := by cases l <;> decide +kernel
  have hYDiv : y ≤ signedHi / rawFirst l := by
    apply (Nat.le_div_iff_mul_le hRawPos).mpr
    calc
      y * rawFirst l ≤ y*x := Nat.mul_le_mul_left _ hRaw
      _ = x*y := Nat.mul_comm ..
      _ ≤ signedHi := hProd.2
  have hCF : cofactorResidue ≤ signedHi / rawFirst l := by cases l <;> decide +kernel
  have hYCap : y ≤ cofactorCap l :=
    (le_roundDown_iff (by decide +kernel : 0 < cofactorStride) hCF hyMod).mpr hYDiv
  have hPos : 0 < cofactorCap l := by cases l <;> decide +kernel
  have hLow : ceilDiv signedLo (cofactorCap l) ≤ x :=
    (ceilDiv_le_iff hPos).mpr (Nat.le_trans hProd.1 (Nat.mul_le_mul_left _ hYCap))
  have hHigh : x ≤ signedHi / cofactorFloor :=
    (Nat.le_div_iff_mul_le (by decide +kernel : 0 < cofactorFloor)).mpr
      (Nat.le_trans (Nat.mul_le_mul_left _ hyLo) hProd.2)
  exact ⟨Nat.max_le.mpr ⟨hRaw, hLow⟩, Nat.le_min.mpr ⟨hx.2, hHigh⟩, hYCap⟩

theorem lane_label {x : Nat} {l : Lane} (h : OnLane l x) : x % 17 = (row l).gate := by
  have hm := (lane_iff.mp h).2.2
  have hs : 17 ∣ (row l).step := by cases l <;> decide +kernel
  rw [← Nat.mod_mod_of_dvd x hs, hm]
  exact (row_geometry l).2.1

theorem lanes_disjoint {x : Nat} {l r : Lane} (hl : OnLane l x) (hr : OnLane r x) : l = r := by
  have h : (row l).gate = (row r).gate := (lane_label hl).symm.trans (lane_label hr)
  cases l <;> cases r <;> simp [row] at h ⊢

theorem unique_address {l r : Lane} {i j : Nat}
    (hi : i < (laneProgression l).count) (hj : j < (laneProgression r).count)
    (he : (laneProgression l).term i = (laneProgression r).term j) : l = r ∧ i = j := by
  have hLane : l = r := lanes_disjoint ⟨i, hi, rfl⟩ ⟨j, hj, he⟩
  subst r
  refine ⟨rfl, Nat.mul_left_cancel (exact_lane l).step_pos ?_⟩
  exact Nat.add_left_cancel he

/-- The eight progressions exhaust the necessary projection, with disjoint lane tags. -/
theorem lane_cover {x y : Nat} (hxMod : x % outerStride = 1)
    (hx : hullLo ≤ x ∧ x ≤ hullHi) (hGate : (x*y) % 17 ∈ gates17)
    (hyLo : cofactorFloor ≤ y) (hyMod : y % cofactorStride = cofactorResidue)
    (hProd : signedLo ≤ x*y ∧ x*y ≤ signedHi) :
    ∃ l : Lane, OnLane l x ∧ y ≤ (row l).cofactorUpper ∧ ∀ r, OnLane r x → r = l := by
  rw [(cofactor_and_gates hxMod hyMod).1] at hGate
  obtain ⟨l, hl⟩ := lane_of_gate hGate
  have hMod := lane_crt hxMod hl
  obtain ⟨hLo, hHi, hY⟩ := projected_lane_bounds hx hMod hyLo hyMod hProd
  have hRow := row_geometry l
  have hOn := lane_iff.mpr ⟨hLo, hHi, by simpa only [hRow.2.2.1] using hMod⟩
  refine ⟨l, hOn, ?_, fun r hr => lanes_disjoint hr hOn⟩
  rwa [hRow.2.2.2.2.1]

/-- Stock identities and receipts are source premises. The original integer quotient
is kept literal, together with the prior aligned upper hull and the gate at 17. -/
theorem remaining_candidate_projection {stock : Block → Nat} {N e k x y : Nat}
    (hPair : CandidatePair stock e y x .b33)
    (hExact : e*k = N) (hStock : scale * stock .b31 * stock .b33 ∣ N)
    (hClosed : ClosedPivot (stock .b31)) (hOldUpper : x ≤ hullHi)
    (hGate : (x*y) % 17 ∈ gates17) :
    e*k = N ∧
    k = (N/(scale * stock .b31 * stock .b33)) * (stock .b31/y) * (stock .b33/x) ∧
    y % cofactorStride = cofactorResidue ∧ cofactorFloor ≤ y ∧ x < y ∧
    (x*y) % 19 ∈ gates19 ∧
    ∃ l : Lane, OnLane l x ∧ y ≤ (row l).cofactorUpper ∧ ∀ r, OnLane r x → r = l := by
  obtain ⟨hYMod, hXMod⟩ := signed_progressions hPair
  have hZ : e = scale*(x*y) := by rw [Nat.mul_comm x y]; exact hPair.factorization
  have ⟨hL, hU, hSigned⟩ := signed_quotient_box hZ hPair.physical hPair.sign32 hPair.root
  have hOld := past_closed_pivot hClosed hPair.pFloor hPair.pStock hYMod
  have hY := cofactor_class hXMod hYMod hSigned
  have hYFloor := tightened_cofactor_floor hOld hY
  have hLower : hullLo ≤ x := by
    rw [show hullLo = roundUp floor 1 outerStride by decide +kernel]
    exact (roundUp_le_iff (by decide +kernel) hXMod).mpr hPair.qFloor
  have hGate19 := (cofactor_and_gates hXMod hY).2
  have hQuot := quotient_from_stock hPair.qStock hPair.pStock hStock
  have hePos : 0 < e := Nat.lt_of_lt_of_le (by decide +kernel : 0 < physicalLow) hPair.physical.1
  refine ⟨hExact, Nat.mul_left_cancel hePos (hExact.trans (hZ ▸ hQuot).symm),
    hY, hYFloor,
    Nat.lt_of_le_of_lt hOldUpper (Nat.lt_of_lt_of_le (by decide +kernel : hullHi < cofactorFloor) hYFloor),
    ?_, lane_cover hXMod ⟨hLower, hOldUpper⟩ hGate hYFloor hY ⟨hL, hU⟩⟩
  rw [hGate19]
  decide +kernel

end D13Block33
