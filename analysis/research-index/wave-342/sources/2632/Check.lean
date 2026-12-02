import H91TwoSquares

open MovingOffset

private def parseRat (s : String) : Option Rat :=
  match s.splitOn "/" with
  | [n] => (fun x : Int => (x : Rat)) <$> n.toInt?
  | [n,d] => do
      let x ← n.toInt?
      let z ← d.toInt?
      if z = 0 then none else some ((x : Rat) / (z : Rat))
  | _ => none

private def parseCert (tag x y : String) : Option Certificate :=
  match tag with
  | "offset" => Certificate.offset <$> parseRat x <*> parseRat y
  | "norm" => Certificate.norm <$> parseRat x <*> parseRat y
  | "integral" => Certificate.integral <$> x.toInt? <*> y.toInt?
  | _ => none

private def parse (args : List String) : Option (Conic × Certificate) :=
  match args with
  | ["conic", a,b,c,s,d, tag,x,y] => do
      let q ← Conic.mk <$> parseRat a <*> parseRat b <*> parseRat c <*> parseRat s <*> parseRat d
      return (q, ← parseCert tag x y)
  | ["h91", a,b, tag,x,y] => do
      let q ← h91 <$> a.toInt? <*> b.toInt?
      return (q, ← parseCert tag x y)
  | _ => none

private def usage : IO UInt32 := do
  IO.eprintln "Usage: check conic A B C s d TAG x y | check h91 a b TAG x y\nTAG: offset, norm, or integral. Rationals: n or n/d with d nonzero.\nFor H91, check h91 a b two-squares r s uses integer inputs."
  return 2

private def reject : IO UInt32 := do
  IO.eprintln "REJECT certificate"
  return 1

private def parseSquares (a b r s : String) : Option (Int × Int × Int × Int) := do
  let a ← a.toInt?
  let b ← b.toInt?
  let r ← r.toInt?
  let s ← s.toInt?
  return (a,b,r,s)

def main (args : List String) : IO UInt32 := do
  if let ["h91", a,b,"two-squares",r,s] := args then
    let some (a,b,r,s) := parseSquares a b r s | usage
    if h91TwoSquareCheck a b r s then
      let (w,y) := h91OffsetFromSquares a b r s
      IO.println s!"OK offset={w} ordinate={y} V={h91V (h91D a b) b}"
      return 0
    reject
  else
    let some (q, cert) := parse args | usage
    if check q cert then
      let (w,y) := decoded q cert
      IO.println s!"OK offset={w} ordinate={y} target={q.target}"
      return 0
    reject
