import Endpoints

namespace EvenNorm.Controls

set_option maxRecDepth 12000
set_option maxHeartbeats 0

def sample : List Label := [⟨1,2⟩,⟨3,0⟩,⟨0,0⟩]

def view {labels : List Label} (w : Witness labels) : Nat × Nat × Nat × Nat :=
  (w.label.c,w.label.d,w.pair.a,w.pair.b)

def halfRows := enumerate sample .half 14 3
def wholeRows := enumerate sample .whole 28 5

theorem sampleBijection : (halfRows.map Witness.double).Perm wholeRows :=
  finite_bijection sample (by decide) (by decide)

theorem sampleRows :
    halfRows.map view = [(1,2,0,0),(3,0,0,0),(0,0,2,3)] ∧
    wholeRows.map view = [(1,2,0,0),(3,0,0,0),(0,0,1,5)] ∧
    (wholeRows.map Witness.half).map view = halfRows.map view := by
  decide +kernel

theorem sampleZeros :
    (wholeRows.filter (fun w => w.pair.norm == 0)).map view = [(1,2,0,0),(3,0,0,0)] ∧
    (halfRows.filter (fun w => w.pair.norm == 0)).map view = [(1,2,0,0),(3,0,0,0)] := by
  decide +kernel

theorem oddInverseControl :
    let p : Pair := ⟨0,1,by decide⟩
    ¬ 2 ∣ p.norm ∧ p.half.double ≠ p := by
  decide +kernel

def publishedLabels : List Label :=
  ((List.range 5).flatMap (fun c => (List.range 4).map (fun d => ⟨c,d⟩))).filter
    (fun l => decide (l.shift ≤ 53))

theorem publishedLabelsControl :
    publishedLabels.length = 12 ∧
      publishedLabels.filter (fun l => l.shift == 28) = [⟨1,2⟩,⟨3,0⟩] := by
  decide +kernel

theorem publishedZeroAtoms :
    ((enumerate publishedLabels .whole 28 5).filter (fun w => w.pair.norm == 0)).map view =
      [(1,2,0,0),(3,0,0,0)] := by
  decide +kernel

def indices : List Nat := halfWindow 107 4

def directEvenPhysical : List Nat :=
  (List.range 54).filter (fun n => decide (n % 2 = 0 ∧ 107 < 4*n ∧ 4*n ≤ 214))

theorem endpointControl :
    indices = List.range' 14 13 ∧ indices.map (2*·) = directEvenPhysical ∧
      directEvenPhysical = List.range' 28 13 2 := by
  decide +kernel

/-- The integral X=28 case also tests endpoint equality exactly. -/
theorem equalityEndpoints :
    14 ∉ halfWindow 28 1 ∧ 15 ∈ halfWindow 28 1 ∧
      28 ∈ halfWindow 28 1 ∧ 29 ∉ halfWindow 28 1 := by
  decide +kernel

def halfProfile : List Nat :=
  indices.map (fun m => (enumerate publishedLabels .half m 5).length)

def evenProfile : List Nat :=
  indices.map (fun m => (enumerate publishedLabels .whole (2*m) 7).length)

theorem finiteProfilesEqual : evenProfile = halfProfile := by
  apply List.map_congr_left
  intro m hm
  have hm' := (mem_halfWindow 107 4 m).mp hm
  have hm26 : m ≤ 26 := hm'.2
  have perm := finite_bijection publishedLabels (m := m) (small := 5) (wide := 7)
    (by omega) (by omega)
  simpa only [List.length_map] using perm.length_eq.symm

theorem halfProfileExact : halfProfile = [6,6,5,6,8,6,5,7,7,6,5,4,6] := by
  decide +kernel

def squareSum (xs : List Nat) : Nat := (xs.map (fun k => k*k)).sum

theorem publishedEvenMoment : squareSum evenProfile = 469 := by
  rw [finiteProfilesEqual,halfProfileExact]
  decide +kernel

end EvenNorm.Controls
