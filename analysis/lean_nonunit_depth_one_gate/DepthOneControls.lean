import Native17Data

namespace DepthOneControls

open ReceiverTable DepthOne

theorem square_cancel17 : PrimeSquareCancel 17 := by
  intro z hz
  apply Int.dvd_of_emod_eq_zero
  have h := Int.emod_eq_zero_of_dvd hz
  rw [Int.mul_emod z z] at h
  have hTable : (representatives 17).all (fun r => decide (r*r%17 = 0 → r = 0)) = true := by
    decide +kernel
  have hzMem : z%17 ∈ representatives 17 := mem_representatives.mpr
    ⟨Int.emod_nonneg _ (by decide), Int.emod_lt_of_pos _ (by decide)⟩
  exact (of_decide_eq_true (List.all_eq_true.mp hTable _ hzMem)) h

/-- An exact abstract square pair. This fixture is independent of the native receiver. -/
theorem actual_pair_fixture :
    SquareMod 17 298 ∧ SquareMod 17 (predictedUpper 1 1 0 1445 17 1 1) :=
  actual_squares_gate (p := 17) (w := 1) (e := 17) (N := 289) (N0 := 1)
    (k := 17) (i := 1) (g := 1) (h := 0) (sigma := 298) (C := 1445) (L := 3) (M := 34)
    (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
    square_cancel17 (by decide) (by decide)

/-- Same exact quotient and lower square. Clearing by the nonunit now
hides a nonsquare normalized upper residue. -/
theorem false_clearing_fixture :
    (289 : Int) = 17*17 ∧
    (3 : Int)*3 = radicand 298 (trace 1 0 17 17) ∧
    radicand 1156 (trace 1 0 17 17)/(17*17) = 3 ∧
    clearedGate 17 ⟨289,0,298,1156⟩ 17 ∧
    ¬ SquareMod 17 (predictedUpper 1 1 0 1156 17 1 1) := by
  refine ⟨by decide,by decide,by decide,⟨?_,?_⟩,?_⟩
  · exact (squareCheck_spec (by decide : 0 < 17)).mp (by decide +kernel)
  · exact (squareCheck_spec (by decide : 0 < 17)).mp (by decide +kernel)
  · intro h
    have hFalse := (squareCheck_spec (p := 17) (by decide)).mpr h
    simp only [show squareCheck 17 (predictedUpper 1 1 0 1156 17 1 1) = false by decide +kernel]
      at hFalse
    contradiction

end DepthOneControls

namespace Native17

open ReceiverTable

/-- Lower residual square at 17 and normalized upper square at 17.
The inverse is tested on w=(E/17)u. -/
def table (E : Int) : List Int :=
  (representatives 17).filter (fun u =>
    let w := (E/17)*u
    squareCheck 17 receiver.lower &&
      (representatives 17).any (fun i =>
        decide (Inverse 17 w i) &&
          squareCheck 17 (radicand receiver.upper (tableTrace receiver w i))))

def row (E u i : Int) : Int × Int :=
  (receiver.lower%17, radicand receiver.upper (tableTrace receiver ((E/17)*u) i)%17)

set_option maxRecDepth 8192
set_option maxHeartbeats 2000000

theorem published_tables :
    table E1 = expectedTable1 ∧ table E2 = expectedTable2 ∧
    expectedTable1.length = 10 ∧ expectedTable2.length = 10 := by
  decide +kernel

theorem published_samples :
    nMod17Cubed = 289 ∧ upperMod17Cubed = 289 ∧
    e1 = E1*u1 ∧ e2 = E2*u2 ∧ E1%17 = 0 ∧ E2%17 = 0 ∧
    e1%289 ≠ 0 ∧ e2%289 ≠ 0 ∧
    Inverse 17 ((E1/17)*u1) inv1 ∧ Inverse 17 ((E2/17)*u2) inv2 ∧
    row E1 u1 inv1 = expectedPair1 ∧ row E2 u2 inv2 = expectedPair2 ∧
    expectedPair1 = (9,2) ∧ expectedPair2 = (9,2) ∧
    0 < recordedRemainder1 ∧ recordedRemainder1 < e1 ∧
    0 < recordedRemainder2 ∧ recordedRemainder2 < e2 := by
  decide +kernel

end Native17

#print axioms DepthOne.normalized_quotient
#print axioms DepthOne.trace_factor
#print axioms DepthOne.normalized_trace_congr
#print axioms DepthOne.divided_trace_congr
#print axioms DepthOne.scaled_radicand
#print axioms DepthOne.divided_upper_exact
#print axioms DepthOne.square_of_scaled_square
#print axioms DepthOne.depth_one_residues
#print axioms DepthOne.actual_squares_gate
#print axioms DepthOneControls.square_cancel17
#print axioms DepthOneControls.actual_pair_fixture
#print axioms DepthOneControls.false_clearing_fixture
#print axioms Native17.published_tables
#print axioms Native17.published_samples
