import SignedControls

open SignedSupport SignedSupport.Controls

def main : IO Unit := do
  let a := alpha 1 (5 / 2) 7 (41 / 2)
  let b := beta 1 (5 / 2) 7 (41 / 2)
  if moments sharp ≠ (1, 5 / 2, 7, 41 / 2) ||
      a ≠ 4 / 3 || b ≠ -1 / 3 ||
      support sharp ≠ 1 / 2 || declaredBound ≠ support sharp ||
      !sharp.all (fun t => Q a b t.height == indicator t.height) ||
      moments cauchy ≠ (1, 5 / 2, 25 / 4, 125 / 8) || support cauchy ≠ 2 / 5 ||
      moments largerFourth ≠ (1, 5 / 2, 7, 22) || support largerFourth ≠ 7 / 16 then
    throw (IO.userError "Signed support replay failed")
  IO.println s!"Three atoms attain support {support sharp} with alpha {a} and beta {b}."
  IO.println s!"Upper-third countercontrol has third {moment cauchy 3} and support {support cauchy}."
  IO.println s!"Lower-fourth countercontrol has fourth {moment largerFourth 4} and support {support largerFourth}."
