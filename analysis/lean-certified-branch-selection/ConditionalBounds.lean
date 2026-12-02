import Std

namespace ConditionalBounds

/-- An exact finite model. Every list occurrence contributes its own weight. -/
structure Model (α : Type u) where
  atoms : List α
  weight : α → Rat

/-- Both rejection predicates may use some of the same clocks.
The conditioning predicates of different branches may also overlap. -/
structure Branch (α : Type u) where
  eligible : α → Bool
  rejectLeft : α → Bool
  rejectRight : α → Bool

def Model.mass (M : Model α) (test : α → Bool) : Rat :=
  M.atoms.foldr (fun a total => (if test a then M.weight a else 0) + total) 0

def Model.Nonnegative (M : Model α) : Prop :=
  ∀ a ∈ M.atoms, 0 ≤ M.weight a

def Model.checkNonnegative (M : Model α) : Bool :=
  M.atoms.all fun a => decide (0 ≤ M.weight a)

theorem Model.checkNonnegative_iff (M : Model α) :
    M.checkNonnegative = true ↔ M.Nonnegative := by
  simp only [Model.checkNonnegative, Model.Nonnegative, List.all_eq_true, decide_eq_true_eq]

def Branch.leftHit (B : Branch α) (a : α) : Bool := B.eligible a && B.rejectLeft a
def Branch.rightHit (B : Branch α) (a : α) : Bool := B.eligible a && B.rejectRight a
def Branch.bothHit (B : Branch α) (a : α) : Bool := B.leftHit a && B.rejectRight a
def Branch.survives (B : Branch α) (a : α) : Bool :=
  B.eligible a && !(B.rejectLeft a || B.rejectRight a)

structure Tally where
  eligible : Rat
  left : Rat
  right : Rat
  overlap : Rat
  deriving Repr, DecidableEq

def tally (M : Model α) (B : Branch α) : Tally :=
  ⟨M.mass B.eligible, M.mass B.leftHit, M.mass B.rightHit, M.mass B.bothHit⟩

/-- Inclusion-exclusion computes survivor mass while retaining the overlap. -/
def Tally.survivor (T : Tally) : Rat := T.eligible + T.overlap - (T.left + T.right)

private theorem addTwo (a b x y : Rat) : (a+x)+(b+y)=(a+b)+(x+y) := by
  simp only [Rat.add_assoc, Rat.add_left_comm]

private theorem addThree (a b c x y z : Rat) :
    (a+x)+(b+y)+(c+z)=(a+b+c)+(x+y+z) := by
  rw [addTwo a b x y, addTwo (a+b) c (x+y) z]

private theorem balance (atoms : List α) (w : α → Rat) (B : Branch α) :
    (Model.mk atoms w).mass B.survives + (Model.mk atoms w).mass B.leftHit +
      (Model.mk atoms w).mass B.rightHit =
      (Model.mk atoms w).mass B.eligible + (Model.mk atoms w).mass B.bothHit := by
  induction atoms with
  | nil => simp [Model.mass, Rat.zero_add]
  | cons a rest ih =>
    have cell :
        (if B.survives a then w a else 0) + (if B.leftHit a then w a else 0) +
          (if B.rightHit a then w a else 0) =
          (if B.eligible a then w a else 0) + (if B.bothHit a then w a else 0) := by
      cases he : B.eligible a <;> cases hl : B.rejectLeft a <;> cases hr : B.rejectRight a <;>
        simp [Branch.survives, Branch.leftHit, Branch.rightHit, Branch.bothHit, he, hl, hr,
          Rat.zero_add, Rat.add_zero]
    calc
      _ = ((if B.survives a then w a else 0) + (if B.leftHit a then w a else 0) +
          (if B.rightHit a then w a else 0)) +
          ((Model.mk rest w).mass B.survives + (Model.mk rest w).mass B.leftHit +
            (Model.mk rest w).mass B.rightHit) := addThree _ _ _ _ _ _
      _ = ((if B.eligible a then w a else 0) + (if B.bothHit a then w a else 0)) +
          ((Model.mk rest w).mass B.eligible + (Model.mk rest w).mass B.bothHit) := by
        rw [cell, ih]
      _ = _ := (addTwo _ _ _ _).symm

theorem weightedComplement (M : Model α) (B : Branch α) :
    M.mass B.survives + (tally M B).left + (tally M B).right =
      (tally M B).eligible + (tally M B).overlap := by
  cases M
  exact balance _ _ B

theorem tally_exact (M : Model α) (B : Branch α) :
    (tally M B).survivor = M.mass B.survives := by
  unfold Tally.survivor
  rw [← weightedComplement M B, Rat.add_assoc, Rat.sub_eq_add_neg, Rat.add_assoc,
    Rat.add_neg_cancel, Rat.add_zero]

/-- Defined as a rational ratio. The checker requires positive eligible mass. -/
def conditional (M : Model α) (B : Branch α) : Rat :=
  M.mass B.survives / M.mass B.eligible

structure Fraction where
  numerator : Int
  denominator : Nat
  deriving Repr, DecidableEq

def Fraction.value (x : Fraction) : Rat := (x.numerator : Rat) / (x.denominator : Rat)

structure Claim where
  index : Nat
  lower : Fraction
  upper : Fraction
  deriving Repr, DecidableEq

private def layout (c : Char) : Bool :=
  c == ' ' || c == '\t' || c == '\r' || c == '\n'

private def trim (cs : List Char) : List Char :=
  (((cs.dropWhile layout).reverse).dropWhile layout).reverse

private def splitAux (separator : Char) :
    List Char → List Char → List (List Char) → List (List Char)
  | [], field, fields => (field.reverse :: fields).reverse
  | c::rest, field, fields =>
    if c == separator then splitAux separator rest [] (field.reverse :: fields)
    else splitAux separator rest (c :: field) fields

private def split (separator : Char) (cs : List Char) : List (List Char) :=
  splitAux separator cs [] []

private def decimal (cs : List Char) : Option Nat :=
  match cs with
  | [] => none
  | _ :: _ =>
    cs.foldlM (fun n c =>
      let v := c.toNat
      if 48 ≤ v ∧ v ≤ 57 then some (10*n+(v-48)) else none) 0

private def signedDecimal (cs : List Char) : Option Int :=
  match cs with
  | [] => none
  | c::rest =>
    if c == '-' then (decimal rest).map (fun n => -(n : Int))
    else (decimal cs).map Int.ofNat

def parseFraction (cs : List Char) : Option Fraction :=
  match split '/' cs with
  | [a, b] => do
    let n ← signedDecimal (trim a)
    let d ← decimal (trim b)
    pure ⟨n,d⟩
  | _ => none

def parseClaim (cs : List Char) : Option Claim :=
  match split ':' cs with
  | [i, lo, hi] => do
    let index ← decimal (trim i)
    let lower ← parseFraction lo
    let upper ← parseFraction hi
    pure ⟨index, lower, upper⟩
  | _ => none

/-- One line per branch, with positional indices starting at zero. The
parser is structural on characters, so closed controls reduce in the kernel. -/
def parseCertificate (input : String) : Option (List Claim) :=
  match trim input.toList with
  | [] => some []
  | c::rest => (split '\n' (c::rest)).mapM parseClaim

def Claim.Bounds (C : Claim) (M : Model α) (B : Branch α) : Prop :=
  0 < C.lower.denominator ∧ 0 < C.upper.denominator ∧ 0 < M.mass B.eligible ∧
    C.lower.value ≤ conditional M B ∧ conditional M B ≤ C.upper.value

def checkBranch (M : Model α) (B : Branch α) (C : Claim) : Bool :=
  let T := tally M B
  let v := T.survivor / T.eligible
  decide (0 < C.lower.denominator) && decide (0 < C.upper.denominator) &&
    decide (0 < T.eligible) && decide (C.lower.value ≤ v) && decide (v ≤ C.upper.value)

theorem checkBranch_iff (M : Model α) (B : Branch α) (C : Claim) :
    checkBranch M B C = true ↔ C.Bounds M B := by
  simp only [checkBranch, Bool.and_eq_true, decide_eq_true_eq, tally_exact,
    Claim.Bounds, conditional, and_assoc]
  rfl

def checkAll (M : Model α) (index : Nat) : List (Branch α) → List Claim → Bool
  | [], [] => true
  | B::bs, C::cs => (C.index == index) && checkBranch M B C && checkAll M (index+1) bs cs
  | _, _ => false

def AllBounds (M : Model α) (index : Nat) : List (Branch α) → List Claim → Prop
  | [], [] => True
  | B::bs, C::cs => C.index = index ∧ C.Bounds M B ∧ AllBounds M (index+1) bs cs
  | _, _ => False

theorem checkAll_iff (M : Model α) (index : Nat) (bs : List (Branch α)) (cs : List Claim) :
    checkAll M index bs cs = true ↔ AllBounds M index bs cs := by
  induction bs generalizing index cs with
  | nil => cases cs <;> simp [checkAll, AllBounds]
  | cons B rest ih =>
    cases cs with
    | nil => simp [checkAll, AllBounds]
    | cons C tail =>
      simp only [checkAll, AllBounds, Bool.and_eq_true, beq_iff_eq, checkBranch_iff, ih, and_assoc]


/-- Retrieve the certified bound for the branch at a given list index. -/
theorem boundsAt (M : Model α) {start i : Nat} {bs : List (Branch α)} {cs : List Claim}
    (all : AllBounds M start bs cs) {B : Branch α} {C : Claim}
    (branch : bs[i]? = some B) (claim : cs[i]? = some C) :
    C.index = start+i ∧ C.Bounds M B := by
  induction i generalizing start bs cs with
  | zero =>
    cases bs <;> cases cs <;> simp_all [AllBounds]
  | succ i ih =>
    cases bs with
    | nil => simp at branch
    | cons b tail =>
      cases cs with
      | nil => simp at claim
      | cons c more =>
        have ⟨_, _, h⟩ := all
        simpa only [Nat.succ_eq_add_one, Nat.add_right_comm] using
          ih h (by simpa only [List.getElem?_cons_succ] using branch)
            (by simpa only [List.getElem?_cons_succ] using claim)

def verifyCertificate (M : Model α) (bs : List (Branch α)) (input : String) : Bool :=
  M.checkNonnegative &&
    match parseCertificate input with
    | none => false
    | some claims => checkAll M 0 bs claims

/-- Acceptance certifies exact indexing, positive denominators and the actual
conditional survivor inequalities for each branch of the supplied model. -/
theorem verifyCertificate_iff (M : Model α) (bs : List (Branch α)) (input : String) :
    verifyCertificate M bs input = true ↔
      M.Nonnegative ∧ ∃ claims, parseCertificate input = some claims ∧ AllBounds M 0 bs claims := by
  simp only [verifyCertificate, Bool.and_eq_true, Model.checkNonnegative_iff]
  cases h : parseCertificate input with
  | none => simp
  | some claims => simp [checkAll_iff]

theorem verifyCertificate_sound (M : Model α) (bs : List (Branch α)) (input : String)
    (accepted : verifyCertificate M bs input = true) :
    M.Nonnegative ∧ ∃ claims, parseCertificate input = some claims ∧ AllBounds M 0 bs claims :=
  (verifyCertificate_iff M bs input).mp accepted

end ConditionalBounds
