import Proofs

open PrimewiseOrder NativeBlock31

def main : IO Unit := do
  let accepted := checkBinaryStock base modulus order factors full reductions
  let omitted := checkBinaryStock base modulus order factors full omitted19
  let altered := checkBinaryStock base modulus order factors full changedReductions
  let g2 := residueGcd modulus reduction2.residue
  let g17 := residueGcd modulus reduction17.residue
  let g19 := residueGcd modulus reduction19.residue
  let gAltered := residueGcd modulus changed17.residue
  IO.println s!"Block 31: base {base}, order {order}, factors {repr factors}, certificate {accepted}"
  IO.println s!"Full residue {powerByBits base modulus full.bits}, reduced gcds {repr [g2,g17,g19]}"
  IO.println s!"Omit q=19: {omitted}. Change q=17 residue by 1: gcd {gAltered}, certificate {altered}"
  unless accepted && !omitted && !altered && [g2,g17,g19] == [1,1,1] && gAltered == 1 do
    throw (IO.userError "unexpected block-31 primewise order results")
