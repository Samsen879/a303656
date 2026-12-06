import NativeData

namespace NativeD13Sign17

open RouteKernel

def allGates : List (Nat × List Nat) := (gates.map Gate.prime).zip expectedGates

def earlyGates : List (Nat × List Nat) := allGates.take 3

def earlyFiber (lane : Nat) : List Nat :=
  (List.range 1001).filter (fun t => gatesAt earlyGates firstU stepU (lane + 323*t))

end NativeD13Sign17
