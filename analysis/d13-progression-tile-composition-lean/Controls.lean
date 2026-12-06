import Tile

namespace TileCompositionControls

open TileComposition

def stock : Nat := 221

def ifacs (i : Nat) : Int := ([1, 1, 111] : List Int)[i]?.getD 0

def firstRight : ShiftTrace :=
  ⟨166, ifacs, fun i => ([147, 1, 177, 172] : List Int)[i]?.getD 0,
    [32340, 8011, 38993, 47221, 9116]⟩

def firstLeft : ShiftTrace :=
  ⟨1, ifacs, fun i => ([1, 111] : List Int)[i]?.getD 0, [220, 24473, 5883]⟩

def finalRight : ShiftTrace :=
  ⟨166, ifacs, fun i => ([184, 110, 111, 37, 199] : List Int)[i]?.getD 0,
    [1288, 7762, 6245, 5247, 3576, 7821, 1393]⟩

def model : TileTrace :=
  ⟨fun r => if r = 0 then firstRight else finalRight, fun _ => firstLeft⟩

/-- Width four, 13 terms, a one-term tail, and an extra left shift at level one. -/
theorem composite_trace_passes :
    stock = 13*17 ∧ checkTile stock 1 13 2 3 model = true := by decide +kernel

theorem composite_tile :
    tileResult stock 1 13 2 13 model = ProgressionRetiling.product stock 1 13 13 :=
  tile_correct (by decide +kernel) (checkTile_sound composite_trace_passes.2)

theorem composite_values :
    (List.range 3).map (value stock 1 13 2 3 model 2) = [92, 66, 1] ∧
    tileResult stock 1 13 2 13 model = 131 ∧
    ProgressionRetiling.product stock 1 13 13 = 131 := by decide +kernel

def corruptFinalRight : ShiftTrace :=
  { finalRight with words := [1288, 7762, 6246, 5247, 3576, 7821, 1393] }

def corrupted : TileTrace :=
  { model with right := fun r => if r = 0 then firstRight else corruptFinalRight }

/-- One changed packed coefficient preserves the length and destroys the export equality. -/
theorem corrupt_buffer :
    corruptFinalRight.words.length = finalRight.words.length ∧
    checkTile stock 1 13 2 3 corrupted = false ∧
    tileResult stock 1 13 2 13 corrupted ≠ ProgressionRetiling.product stock 1 13 13 := by
  decide +kernel

end TileCompositionControls

#print axioms TileComposition.residue_cast
#print axioms TileComposition.residue_lt
#print axioms TileComposition.residue_cong
#print axioms TileComposition.residue_eq_of_cong
#print axioms TileComposition.checkShift_sound
#print axioms TileComposition.diagonal_shift
#print axioms TileComposition.packedShift_correct
#print axioms TileComposition.slice_bounds
#print axioms TileComposition.padded_slice_length
#print axioms TileComposition.checkTile_sound
#print axioms TileComposition.schedule_matches_engine
#print axioms TileComposition.stage_correct
#print axioms TileComposition.residue_progression
#print axioms TileComposition.tile_correct
#print axioms TileComposition.tiled_residue_retile
#print axioms TileComposition.clip_product_from_tile
#print axioms TileCompositionControls.composite_trace_passes
#print axioms TileCompositionControls.composite_tile
#print axioms TileCompositionControls.composite_values
#print axioms TileCompositionControls.corrupt_buffer
