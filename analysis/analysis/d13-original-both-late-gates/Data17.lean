-- Generated from the pinned original (1,1) inputs by extract_gate17.py.
import Native

namespace D13Gate17
open RouteKernel

def stockIds : List Nat := [29, 30, 31, 32, 33, 35]
def stockBlockResidues17 : List Nat := [1, 1, 1, 1, 11, 1]
def stockResidue17 : Nat := 11
def numeratorLift : Nat := 289
def rightLift : Nat := 289
def rawH17 : Nat := 1
def rawSigma17 : Nat := 9
def gate17 : Gate := ⟨17, 0, 13, 9, 0, [1, 9, 6, 13, 7, 3, 5, 15, 2, 12, 14, 10, 4, 11, 8, 16]⟩

def exponentModulus : Nat := 3^21
def signedExponent : Nat := 290568067681
def signedRoot : Nat := 8138531200
def signedSquare : Nat := 6486607204
def phaseH : Nat := 3930449806
def phaseSigma : Nat := 8830126408

-- index, residue of u, height, both reads, and ordinary gate decision
def nativeControls17 : List (Nat × Nat × Nat × Nat × Nat × Bool) :=
  [(0, 12, 14, 0, 8, true), (2, 9, 2, 5, 13, false), (8, 0, 0, 9, 0, false), (11, 4, 16, 8, 16, true)]

end D13Gate17
