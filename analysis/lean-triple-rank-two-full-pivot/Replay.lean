import Controls

open RankTwoPivot RankTwoPivot.Controls RankOneLine

def main : IO Unit := do
  unless at10.val == ⟨⟨1,1⟩,⟨0,2⟩,⟨2,2⟩⟩ &&
      signed.v₀ 1 (-2) == -1 &&
      (fromWitness (by decide +kernel) (by decide +kernel) at10).val == 1 &&
      decide (signed.Active 0 (-2)) && !decide (signed.Full 0 (-2)) do
    throw (IO.userError "signed modulus or parity control failed")
  IO.println "PASS native b=-2 has a=1 with signed quotient -1 and rejects reduced root a=0"
  unless labelControls == [((1,1),(0,2),(1,2),28),((1,1),(0,2),(3,0),28)] &&
      closedCut.low == 0 && closedCut.high == 0 && openCut.low == 1 && openCut.high == 0 &&
      at28.val == ⟨zero,⟨1,1⟩,⟨2,4⟩⟩ &&
      (fromWitness (by decide +kernel) (by decide +kernel) at28).val == 2 do
    throw (IO.userError "labeled endpoint control failed")
  IO.println "PASS both shift-28 labels at the included endpoint and the empty open cut"
