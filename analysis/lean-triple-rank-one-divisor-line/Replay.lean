import Controls

open RankOneLine RankOneLine.Controls

private def checkWindow (c : Window) (v : Vec) : Bool :=
  let n := c.D*(c.t+v.norm)
  c.L<n && n≤c.U

def main : IO Unit := do
  unless [(0,0),(1,1),(2,0)].map shift == [2,8,10] &&
      nativeTriple.val == ⟨⟨3,3⟩,⟨2,4⟩,⟨1,5⟩⟩ &&
      (decode (by decide +kernel) nativeTriple).val == 3 do
    throw (IO.userError "rank-one inverse failed at the native point")
  IO.println "PASS shifts 2, 8, 10 with the n=28 ray witness and inverse z=3"
  unless (atom.at 0).base == zero &&
      checkWindow includes10 (atom.at 0).base &&
      !checkWindow excludes10 (atom.at 0).base &&
      checkWindow ⟨27,28,1,28⟩ zero28.base &&
      !checkWindow ⟨28,29,1,28⟩ zero28.base do
    throw (IO.userError "half-open contrast failed")
  IO.println "PASS zero atoms at n=10 and n=28 with closed-right and open-left cuts"
