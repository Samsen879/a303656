import Std

namespace D13TopCert

structure Row where
  n : Nat
  a : Nat
  b : Nat
  x : Nat
  y : Nat
  q : Nat
  rootBound : Nat
  deriving DecidableEq

abbrev Point := Option (Nat × Nat)

private def slope (n num den : Nat) : List Nat → Option (Nat × List Nat)
  | [] => none
  | inv::rest =>
      if inv < n && den*inv % n == 1 then some (num*inv % n, rest) else none

/-- Outer none means arithmetic failure. Inner none means the point at infinity. -/
private def add (n a : Nat) (p q : Point) (inverses : List Nat) :
    Option (Point × List Nat) := do
  match p, q with
  | none, q => pure (q, inverses)
  | p, none => pure (p, inverses)
  | some (x,y), some (u,v) =>
    if x = u ∧ (y+v)%n = 0 then
      pure (none, inverses)
    else
      let (s, rest) ←
        if x = u then
          if y = v then slope n (3*x*x+a) (2*y%n) inverses else none
        else
          slope n (v+n-y) ((u+n-x)%n) inverses
      let z := (s*s+2*n-x-u)%n
      let w := (s*(x+n-z)+n-y)%n
      pure (some (z,w), rest)

private def mulAux : Nat → Nat → Nat → Nat → Point → List Nat → Option (Point × List Nat)
  | 0, _, _, _, _, _ => none
  | fuel+1, n, a, k, p, inverses => do
    if k = 0 then
      pure (none, inverses)
    else
      let (half, rest) ← mulAux fuel n a (k/2) p inverses
      let (twice, rest) ← add n a half half rest
      if k%2 = 0 then pure (twice, rest) else add n a twice p rest

def checkRow (r : Row) (inverses : List Nat) : Bool :=
  1 < r.q && r.q < r.n && Nat.gcd r.n 6 == 1 &&
    r.n ≤ r.rootBound^4 && (r.rootBound+1)^2 < r.q &&
    r.x < r.n && r.y < r.n && Nat.gcd (4*r.a^3+27*r.b^2) r.n == 1 &&
    r.y^2 % r.n == (r.x^3+r.a*r.x+r.b) % r.n &&
    mulAux (Nat.log2 r.q+2) r.n r.a r.q (some (r.x,r.y)) inverses == some (none, [])

def checkChain : Nat → List Row → List (List Nat) → Nat → Bool
  | wanted, [], [], leaf => wanted == leaf
  | wanted, row::tail, inverses::suffix, leaf =>
    row.n == wanted && checkRow row inverses && checkChain row.q tail suffix leaf
  | _, _, _, _ => false

end D13TopCert
