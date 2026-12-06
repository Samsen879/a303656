import AffineTable
import AffineCycleChecks
import NativeRoots

namespace AffineTable.Checks

open AffineCycle AffineCycle.Quadratic NestedParity NativeRoots

def row : Row :=
  ⟨Native823.padded.A,Native823.padded.B-Native823.padded.A,Native823.padded.inverse,
   ⟨Native823.padded.lifted,Native823.padded.period*Native823.p⟩⟩

def first : Trace := ⟨Native823.padded.a,[row]⟩
def stopped : Trace := ⟨stoppedResidue,[]⟩
def table : PrimeTable := ⟨823,3,period,residues,[first,stopped]⟩
def missing : PrimeTable := {table with traces := [first]}

private def wrongChild : Class :=
  ⟨row.child.residue+table.period,row.child.period⟩

private def wrongRow : Row := {row with child := wrongChild}
private def wrongTrace : Trace := {first with rows := [wrongRow]}
def wrong : PrimeTable := {table with traces := [wrongTrace,stopped]}

theorem accepted_table : panelCheck [823] [table] = true := by
  decide +kernel

/-- The altered child remains nested, so a nesting-only check would accept it. -/
theorem rejects_missing_and_wrong :
    panelCheck [823] [missing] = false ∧
    Nested (table.root first.residue) [wrongChild] ∧ panelCheck [823] [wrong] = false ∧
    panelCheck [823] [] = false := by
  decide +kernel

theorem native_addresses :
    period = Native823.padded.period ∧ stoppedAddress%period = stoppedResidue ∧
    (table.decode first).verdict Native823.padded.address = .exact 3 ∧
    (table.decode stopped).verdict stoppedAddress = .unresolved := by
  decide +kernel

/-- A deletion of both the trace and its declared root is ruled out by the original threshold seal. -/
theorem rejects_deleting_both {v : Int → Nat} (hOriginal : RootSource v table) :
    ¬ RootSource v {missing with roots := [first.residue]} := by
  have hLower := (hOriginal.onResidues stoppedResidue (by decide) (by decide)).mpr (by decide)
  exact missing_root_breaks_source (r := stoppedResidue) (by decide) (by decide) hLower (by decide)

theorem first_child_misses_padded {x : Int}
    (h : InWindow Native823.paddedL Native823.paddedU x) : ¬ row.child.contains x := by
  intro hx
  have hExists : ∃ k, Native823.paddedL ≤ k ∧ k ≤ Native823.paddedU ∧
      Congr row.child.period k row.child.residue := ⟨x,h.1,h.2,hx⟩
  have hCut := (interval_class_iff (by decide : 0 < row.child.period)).mp hExists
  exact (by decide +kernel : ¬ lower row.child.period row.child.residue Native823.paddedL ≤
    upper row.child.period row.child.residue Native823.paddedU) hCut

/-- External link from the physical next valuation threshold to the raw Pell quantity. -/
def RawChildSource (v : Int → Nat) (o : Int → Pair) : Prop :=
  ∀ j, 4 ≤ v (stepAt (table.root first.residue) j) ↔
    Congr (Native823.modulus Native823.padded) (W (o j).y) 0

/-- The inherited signed affine theorem supplies the narrowed residue-periodicity interface. -/
theorem native_row_source {v : Int → Nat} {o : Int → Pair}
    (hOrbit : Native823.OrbitMatches Native823.padded o) (hRaw : RawChildSource v o) :
    StepSource v table.prime table.depth (table.root first.residue) row := by
  apply step_source_of_affine
  intro j
  have hAffine := observable_from_samples (by decide) hOrbit
    ((W_congr (hOrbit 0).2).trans Native823.padded_samples.2.1)
    ((W_congr (hOrbit 1).2).trans Native823.padded_samples.2.2.1) j
  have hZero :
      Congr (Native823.modulus Native823.padded) (W (o j).y) 0 ↔
      Congr (Native823.modulus Native823.padded)
        (Native823.depthScale Native823.padded*(row.intercept+j*row.slope)) 0 :=
    ⟨fun h => hAffine.symm.trans h,fun h => hAffine.trans h⟩
  have hCancel :
      Congr (Native823.modulus Native823.padded)
        (Native823.depthScale Native823.padded*(row.intercept+j*row.slope)) 0 ↔
      Congr table.prime (row.intercept+j*row.slope) 0 := by
    simp only [congr_iff_dvd,Int.sub_zero]
    unfold Native823.modulus
    rw [Int.mul_comm,Int.mul_dvd_mul_iff_left (by decide : Native823.depthScale Native823.padded ≠ 0)]
    rfl
  exact (hRaw j).trans (hZero.trans hCancel)

theorem native_table_source {v : Int → Nat} {allowed : Int → Prop} {o : Int → Pair}
    (hRoots : RootSource v table) (hOrbit : Native823.OrbitMatches Native823.padded o)
    (hRaw : RawChildSource v o) (hShallow : ∀ x, allowed x → v x < 3 → v x%2 = 0) :
    TableSource v allowed table := by
  refine ⟨hRoots,?_,hShallow⟩
  intro tr ht
  simp only [table,List.mem_cons,List.not_mem_nil,or_false] at ht
  rcases ht with rfl | rfl
  · exact ⟨native_row_source hOrbit hRaw,True.intro⟩
  · exact True.intro

theorem native_resolved_and_stopped {v : Int → Nat} {allowed : Int → Prop}
    (h : TableSource v allowed table) :
    v Native823.padded.address = 3 ∧ 3 ≤ v stoppedAddress := by
  have hTable : tableCheck table = true := by decide +kernel
  have hFirst := checked_trace hTable h (by simp [table] : first ∈ table.traces)
  have hStop := checked_trace hTable h (by simp [table] : stopped ∈ table.traces)
  exact ⟨(verdict_correct hFirst.2).2.1 3 native_addresses.2.2.1,
    (verdict_correct hStop.2).2.2 native_addresses.2.2.2⟩

end AffineTable.Checks

namespace AffineTable.FiniteControl

open AffineCycle NestedParity

private def sampleRow : Row := ⟨1,1,1,⟨5,6⟩⟩
private def sampleTrace : Trace := ⟨1,[sampleRow]⟩
private def sampleTable : PrimeTable := ⟨3,1,2,[1],[sampleTrace]⟩
private def candidates : List Int := [-2,-1,0,1,2,3]

-- A small independent valuation model certifies the source contract symbolically.
private def value (x : Int) : Nat :=
  if x%6 = 5 then 2 else if x%2 = 1 then 1 else 0

private theorem root_threshold (x : Int) : 1 ≤ value x ↔ x%2 = 1 := by
  unfold value
  split
  · omega
  · split <;> omega

private theorem child_threshold (j : Int) :
    2 ≤ value (stepAt (sampleTable.root sampleTrace.residue) j) ↔ Congr 3 (sampleRow.intercept+j*sampleRow.slope) 0 := by
  change 2 ≤ value (1+2*j) ↔ (1+j*1)%3 = (0 : Int)%3
  rw [Int.mul_one,show (0 : Int)%3 = 0 by decide]
  unfold value
  split
  · omega
  · split <;> omega

private theorem source : TableSource value (fun _ => True) sampleTable := by
  refine ⟨⟨?_,?_⟩, ?_, ?_⟩
  · intro x
    change 1 ≤ value x ↔ 1 ≤ value (x%2)
    rw [root_threshold,root_threshold,Int.emod_emod]
  · intro r h0 hi
    change 1 ≤ value r ↔ r ∈ ([1] : List Int)
    rw [root_threshold,Int.emod_eq_of_lt h0 (show r < (2 : Int) from hi), List.mem_singleton]
  · intro tr ht
    have he : tr = sampleTrace := by simpa [sampleTable] using ht
    subst tr
    exact ⟨step_source_of_affine child_threshold,True.intro⟩
  · intro x _ hx
    change value x < 1 at hx
    have he : value x = 0 := by omega
    rw [he]

theorem checked_example :
    let bs := decode [sampleTable]
    let v : Nat → Int → Nat := fun _ => value
    oddUnion candidates bs = [1,3] ∧ unresolvedOnly candidates bs = [-1] ∧
      (candidates.filter (literal v [3])).length = 4 ∧
      candidates.length-(oddUnion candidates bs).length-(unresolvedOnly candidates bs).length ≤
        (candidates.filter (literal v [3])).length ∧
      (candidates.filter (literal v [3])).length ≤ candidates.length-(oddUnion candidates bs).length := by
  have hSource (t : PrimeTable) (h : t ∈ [sampleTable]) : TableSource value (fun _ => True) t := by
    obtain rfl := List.mem_singleton.mp h
    exact source
  have hBounds := checked_count (v := fun _ => value)
    (by decide : panelCheck [3] [sampleTable] = true) hSource
    (fun _ _ => True.intro : ∀ x ∈ candidates, True)
  exact ⟨by decide +kernel,by decide +kernel,by decide +kernel,hBounds⟩

end AffineTable.FiniteControl

#print axioms AffineTable.step_source_iff
#print axioms AffineTable.step_source_of_affine
#print axioms AffineTable.checked_row
#print axioms AffineTable.checked_rows
#print axioms AffineTable.checked_stop
#print axioms AffineTable.table_check_spec
#print axioms AffineTable.root_source_iff
#print axioms AffineTable.missing_root_breaks_source
#print axioms AffineTable.checked_trace
#print axioms AffineTable.checked_table_covers
#print axioms AffineTable.panel_check_spec
#print axioms AffineTable.checked_panel
#print axioms AffineTable.checked_count
#print axioms AffineTable.Checks.accepted_table
#print axioms AffineTable.Checks.rejects_missing_and_wrong
#print axioms AffineTable.Checks.native_addresses
#print axioms AffineTable.Checks.rejects_deleting_both
#print axioms AffineTable.Checks.first_child_misses_padded
#print axioms AffineTable.Checks.native_row_source
#print axioms AffineTable.Checks.native_table_source
#print axioms AffineTable.Checks.native_resolved_and_stopped
#print axioms AffineTable.FiniteControl.checked_example
