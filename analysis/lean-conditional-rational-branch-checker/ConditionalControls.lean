import ConditionalBounds

open ConditionalBounds

namespace ConditionalControls

structure Atom where
  row : Nat
  hits : List Nat
  weight : Rat

def model : Model Atom :=
  ⟨[⟨0,[0],1/5⟩, ⟨0,[2],1/10⟩, ⟨0,[1],3/10⟩, ⟨0,[],2/5⟩,
    ⟨1,[0],1/10⟩, ⟨1,[2],1/5⟩, ⟨1,[1],1/10⟩, ⟨1,[],1/5⟩], Atom.weight⟩

def rejects (clocks : List Nat) (a : Atom) : Bool :=
  clocks.any (fun id => a.hits.contains id)

def branch0 : Branch Atom := ⟨fun a => a.row == 0, rejects [0,1], rejects [1,2]⟩
def branch1 : Branch Atom := ⟨fun _ => true, rejects [0,1], rejects [1,2]⟩
def branches : List (Branch Atom) := [branch0,branch1]

def validText : String := "0:2/5:2/5\n1:3/8:3/8\n"
def forgedUpper : String := "0:1/3:399/1000\n1:3/8:3/8\n"
def forgedLower : String := "0:401/1000:1/2\n1:3/8:3/8\n"

def firstClaim : Claim := ⟨0,⟨2,5⟩,⟨2,5⟩⟩
def secondClaim : Claim := ⟨1,⟨3,8⟩,⟨3,8⟩⟩

theorem weightedOverlapControl :
    tally model branch0 = ⟨1,1/2,2/5,3/10⟩ ∧
    tally model branch1 = ⟨8/5,7/10,7/10,2/5⟩ ∧
    conditional model branch0 = 2/5 ∧ conditional model branch1 = 3/8 := by
  decide +kernel

theorem productWouldBeWrong :
    let t := tally model branch0
    let product := ((t.eligible-t.left)/t.eligible)*((t.eligible-t.right)/t.eligible)
    product = 3/10 ∧ conditional model branch0 ≠ product := by
  decide +kernel

theorem positiveControl :
    parseCertificate validText = some [firstClaim,secondClaim] ∧
    verifyCertificate model branches validText = true := by
  decide +kernel

/-- The forged upper interval parses and is ordered. Its upper endpoint
is precisely 1/1000 below the actual conditional survivor proportion. -/
theorem forgedUpperControl :
    parseCertificate forgedUpper = some [⟨0,⟨1,3⟩,⟨399,1000⟩⟩,secondClaim] ∧
    (1/3 : Rat) ≤ 399/1000 ∧ (399/1000 : Rat) < conditional model branch0 ∧
    conditional model branch0 - (399/1000 : Rat) = (1/1000 : Rat) ∧
    verifyCertificate model branches forgedUpper = false := by
  decide +kernel

theorem forgedLowerControl :
    parseCertificate forgedLower = some [⟨0,⟨401,1000⟩,⟨1,2⟩⟩,secondClaim] ∧
    (401/1000 : Rat) ≤ 1/2 ∧ conditional model branch0 < (401/1000 : Rat) ∧
    verifyCertificate model branches forgedLower = false := by
  decide +kernel

theorem signedNonreducedControl :
    verifyCertificate model branches "0:-1/2:4/10\n1:0/1:1/1" = true := by
  decide +kernel

theorem inputRejections :
    parseCertificate "0:2/5:2/5:extra" = none ∧
    verifyCertificate model branches "0:0/0:2/5\n1:3/8:3/8" = false ∧
    verifyCertificate model branches "0:2/5:2/5\n0:3/8:3/8" = false ∧
    verifyCertificate model branches "0:2/5:2/5" = false ∧
    verifyCertificate model [⟨fun _ => false, branch0.rejectLeft, branch0.rejectRight⟩]
      "0:0/1:1/1" = false ∧
    verifyCertificate {model with weight := fun _ => -1} branches validText = false := by
  decide +kernel

theorem exactBranch0Bound : firstClaim.Bounds model branch0 := by
  have h := (verifyCertificate_sound model branches validText positiveControl.2).2
  obtain ⟨cs, hp, hb⟩ := h
  rw [positiveControl.1] at hp
  have he := Option.some.inj hp
  subst cs
  exact (boundsAt model hb (i := 0) rfl rfl).2

end ConditionalControls

#print axioms ConditionalBounds.Model.checkNonnegative_iff
#print axioms ConditionalBounds.weightedComplement
#print axioms ConditionalBounds.tally_exact
#print axioms ConditionalBounds.checkBranch_iff
#print axioms ConditionalBounds.checkAll_iff
#print axioms ConditionalBounds.boundsAt
#print axioms ConditionalBounds.verifyCertificate_iff
#print axioms ConditionalBounds.verifyCertificate_sound
#print axioms ConditionalControls.weightedOverlapControl
#print axioms ConditionalControls.productWouldBeWrong
#print axioms ConditionalControls.positiveControl
#print axioms ConditionalControls.forgedUpperControl
#print axioms ConditionalControls.forgedLowerControl
#print axioms ConditionalControls.signedNonreducedControl
#print axioms ConditionalControls.inputRejections
#print axioms ConditionalControls.exactBranch0Bound
