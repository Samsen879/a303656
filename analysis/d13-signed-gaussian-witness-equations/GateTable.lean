import Std

-- Gate and gatesAt copied verbatim from the prior route certificate.
namespace RouteKernel

structure Gate where
  prime : Nat
  invCoeff : Nat
  linearCoeff : Nat
  leftConstant : Nat
  rightConstant : Nat
  inverses : List Nat

def Gate.entries (g : Gate) : List (Nat × Nat) :=
  (List.range' 1 (g.prime - 1)).zip g.inverses

def Gate.checkInverses (g : Gate) : Bool :=
  (g.inverses.length == g.prime - 1) &&
    g.entries.all (fun (u, inv) => (u * inv) % g.prime == 1)

def Gate.residues (g : Gate) : List Nat :=
  let p := g.prime
  let squares := (List.range p).map fun v => v*v % p
  (g.entries.filter fun (u, inv) =>
    let t := (g.invCoeff * inv % p + p - g.linearCoeff * u % p) % p
    let sq := t*t % p
    squares.contains ((g.leftConstant + p - sq) % p) &&
      squares.contains ((g.rightConstant + p - sq) % p)).map Prod.fst

def gatesAt (gates : List (Nat × List Nat)) (a b x : Nat) : Bool :=
  gates.all fun (m, residues) => residues.contains ((a + b*x) % m)

end RouteKernel
