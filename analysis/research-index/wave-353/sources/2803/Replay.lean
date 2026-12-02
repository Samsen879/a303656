import Controls

open CommonProjection CommonProjection.Controls RankOneLine RankTwoPivot

def main : IO Unit := do
  unless nativeWitness.val == (⟨⟨0,4⟩,⟨5,7⟩,⟨0,10⟩⟩ : Triple) &&
      parameters nativePivot nativeWitness.val.base truePoint == (-18,30) &&
      (fromOld (by decide +kernel) nativeWitness).val == nativeData &&
      decide (nativePivot.Full (-18) 30) do
    throw (IO.userError "native projection or inverse failed")
  IO.println "PASS native n=102 reconstructs both shift-28 labels with a=-18 and b=30"
  unless truePoint.norm == 3400 && falsePoint.norm == 3400 &&
      decide (InLattice nativeBasis truePoint) && !decide (InLattice nativeBasis falsePoint) do
    throw (IO.userError "native fixed-lattice contrast failed")
  IO.println "PASS (30,50) lifts and (30,-50) fails the lattice class on the same circle"
  unless (shear nativeBasis 1).C == 55 &&
      unproject (shear nativeBasis 1) truePoint == unproject nativeBasis truePoint &&
      decide ((shiftCompanion nativePivot 1).Full (-48) 30) do
    throw (IO.userError "companion-change control failed")
  IO.println "PASS shifted companion preserves the inverse and full signed parity"
