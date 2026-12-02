import WheelFixtures
import Native3038Data

namespace Native3038

open SparseWheel

def u (i : Nat) : Nat := first + stride*i

def accepts (tests : List (Nat × List Nat)) (i : Nat) : Bool :=
  tests.all (fun (p, residues) => decide (s*u i % p ∈ residues))

def indices : List Nat := List.range' sampleLo (sampleStop-sampleLo)
def leftLocal : List Nat := indices.filter (accepts gateLEFT)
def rightLocal : List Nat := indices.filter (accepts gateRIGHT)

def nativeJoin : List Nat :=
  inclusiveJoin m q inv sampleLo (sampleStop-1) leftLocal rightLocal

def secondary (i : Nat) : Bool :=
  accepts gateSECOND i && decide (u i%17 ∈ gate17 ∧ u i%29 ∈ gate29 ∧ u i%53 ∈ gate53)

theorem band_endpoints :
    s = 951473 ∧ sign = 1 ∧ bandTag = 58 ∧
    0 < bandCount ∧ uLo ≤ first ∧ u (bandCount-1) = last ∧ last ≤ uHi ∧ uHi < u bandCount ∧
    first < uLo + stride ∧ bandCount ≤ m*q := by
  decide +kernel

theorem exact_band_height (i : Nat) : (uLo ≤ u i ∧ u i ≤ uHi) ↔ i < bandCount := by
  obtain ⟨_, _, _, hn, hl, he, hlast, hnext, _, _⟩ := band_endpoints
  exact band_height_iff hn hl (show u (bandCount-1) ≤ uHi by rwa [he]) hnext

theorem wheel_inverse :
    m = 34757393 ∧ q = 6900259 ∧ m*inv%q = 1 ∧
    sampleStop-sampleLo = 512 ∧ sampleStop ≤ bandCount := by
  decide +kernel

set_option maxRecDepth 8192
set_option maxHeartbeats 2500000

theorem local_tables :
    leftLocal = [431457] ∧ rightLocal = [431351, 431457, 431476, 431538, 431599, 431635] := by
  decide +kernel

/-- The local tables are clipped to the sample, whose indices are below both moduli. -/
theorem exact_local_join (i : Nat) :
    i ∈ nativeJoin ↔ sampleLo ≤ i ∧ i < sampleStop ∧
      accepts gateLEFT i = true ∧ accepts gateRIGHT i = true := by
  have bounds (j : Nat) : j ∈ indices ↔ sampleLo ≤ j ∧ j < sampleStop := by
    simp only [indices, List.mem_range'_1,
      show sampleLo+(sampleStop-sampleLo)=sampleStop by decide]
  have hl : Canonical m leftLocal := by
    intro j hj
    exact Nat.lt_trans ((bounds j).mp (List.mem_filter.mp hj).1).2 (by decide)
  have hr : Canonical q rightLocal := by
    intro j hj
    exact Nat.lt_trans ((bounds j).mp (List.mem_filter.mp hj).1).2 (by decide)
  rw [nativeJoin, mem_inclusiveJoin_iff (by decide) (by decide) wheel_inverse.2.2.1
    (by decide) hl hr]
  constructor
  · rintro ⟨hlo, hhi, hL, hR⟩
    have hs : i < sampleStop := Nat.lt_of_le_of_lt hhi (by decide)
    have hm : i<m := Nat.lt_trans hs (by decide)
    have hq : i<q := Nat.lt_trans hs (by decide)
    rw [Nat.mod_eq_of_lt hm] at hL
    rw [Nat.mod_eq_of_lt hq] at hR
    exact ⟨hlo, hs, (List.mem_filter.mp hL).2, (List.mem_filter.mp hR).2⟩
  · rintro ⟨hlo, hhi, hL, hR⟩
    have hm : i<m := Nat.lt_trans hhi (by decide)
    have hq : i<q := Nat.lt_trans hhi (by decide)
    refine ⟨hlo, by omega, ?_, ?_⟩
    · rw [Nat.mod_eq_of_lt hm]
      exact List.mem_filter.mpr ⟨(bounds i).mpr ⟨hlo,hhi⟩, hL⟩
    · rw [Nat.mod_eq_of_lt hq]
      exact List.mem_filter.mpr ⟨(bounds i).mpr ⟨hlo,hhi⟩, hR⟩

theorem published_local_control :
    nativeJoin = [witnessIndex] ∧ nativeJoin.filter secondary = expected ∧
    expected = [431457] ∧ nativeJoin.Nodup := by
  have h : nativeJoin = [witnessIndex] := by
    rw [nativeJoin, local_tables.1, local_tables.2]
    have hSorted : sortedScaling q inv
        (translate q sampleLo [431351, 431457, 431476, 431538, 431599, 431635]) =
          [1157318, 1313673, 1592811, 3070033, 3209602, 5858530] :=
      scaling_eq_of_sorted_perm (by decide +kernel) (by decide +kernel)
    simp only [inclusiveJoin, join, hSorted]
    decide +kernel
  rw [h]
  decide +kernel

theorem native_witness :
    sampleLo ≤ witnessIndex ∧ witnessIndex < sampleStop ∧ u witnessIndex = witnessU ∧
    uLo ≤ witnessU ∧ witnessU ≤ uHi ∧ witnessU % 323 = bandTag ∧
    signedScale*witnessU = witnessE ∧ eLo ≤ witnessE ∧ witnessE ≤ eHi ∧
    witnessE % 32 = sign ∧ witnessE % (3^19) = root3 ∧
    witnessU % 29 ∈ gate29 ∧ witnessU % 53 ∈ gate53 := by
  decide +kernel

end Native3038

#print axioms SparseWheel.rotate_distance
#print axioms SparseWheel.distance_rotate
#print axioms SparseWheel.scale_back
#print axioms SparseWheel.scale_row
#print axioms SparseWheel.mem_slice
#print axioms SparseWheel.mem_cyclic
#print axioms SparseWheel.cyclic_nodup
#print axioms SparseWheel.scaling_eq_of_sorted_perm
#print axioms SparseWheel.scaling_nodup
#print axioms SparseWheel.mem_row_iff
#print axioms SparseWheel.mem_join_iff
#print axioms SparseWheel.join_nodup
#print axioms SparseWheel.mem_inclusiveJoin_iff
#print axioms SparseWheel.inclusiveJoin_nodup
#print axioms SparseWheel.band_height_iff
#print axioms WheelFixtures.one_wrap
#print axioms WheelFixtures.nonwrap
#print axioms WheelFixtures.inclusive_control
#print axioms WheelFixtures.duplicate_input_control
#print axioms Native3038.band_endpoints
#print axioms Native3038.exact_band_height
#print axioms Native3038.wheel_inverse
#print axioms Native3038.local_tables
#print axioms Native3038.exact_local_join
#print axioms Native3038.published_local_control
#print axioms Native3038.native_witness
