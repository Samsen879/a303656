import Controls

open SplitFive SplitFive.Controls

def main : IO Unit := do
  unless hist vecNorms == [9,4,4,4,4] &&
      vectors.countP (fun v => decide (v.norm=0 ∧ v≠zeroVec)) == 8 do
    throw (IO.userError "unexpected vector norm counts")
  IO.println "PASS vector norm fibers [9, 4, 4, 4, 4] with 8 nonzero isotropic vectors"
  let expected := [[81,16,16,16,16],[16,16,36,36,16],[16,36,16,16,36],
    [16,36,16,16,36],[16,16,36,36,16]]
  unless digits.map (fun d => hist (rawNorms d)) == expected &&
      digits.map (physical .odd 1 2) == [16,16,36,16,36] &&
      digits.map (physicalRankOne .odd 4) == [16,16,16,16,80] do
    throw (IO.userError "unexpected reduced determinant counts")
  IO.println "PASS unit fibers 36/36/16/16/16 and valuation-one fibers 80/16/16/16/16"
  unless nativeMatrix.det == 5 && nativeBase.det == 0 && nativeBase.frob == 0 &&
      nativeBase != zeroMatrix &&
      residueMatrix ⟨1,0,2,10⟩ == nativeBase &&
      deeperZero.det == 25 && deeperRankOne.det == 25 &&
      residueMatrix deeperZero == zeroMatrix && residueMatrix deeperRankOne != zeroMatrix do
    throw (IO.userError "unexpected native lifts")
  IO.println "PASS native n=24 isotropic pair and n=52 zero and rank-one reductions"
