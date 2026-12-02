import H91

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

def main (args : List String) : IO UInt32 := do
  let some (q, cert) := parse args
    | IO.eprintln "Usage: check conic A B C s d TAG x y | check h91 a b TAG x y\nTAG: offset, norm, or integral. Rationals: n or n/d with d nonzero."
      return 2
  if check q cert then
    let (w,y) := decoded q cert
    IO.println s!"OK offset={w} ordinate={y} target={q.target}"
    return 0
  IO.eprintln "REJECT certificate"
  return 1
