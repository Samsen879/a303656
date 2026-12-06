import ConditionalTree

open ConditionalBounds

namespace A303656.NativeOverlap

def sourceHead := "a962fdba303747689836ced0a79daef45cc52710"
def width : Nat := 1584
def j₀ : Nat := 0
def n₀ : Nat := 31
def rows : List Nat := [7,1]
def commonPeriod : Nat := 182
def shared : Nat := 7

structure OriginalClock where
  prime : Nat
  modulus : Nat
  slope : Nat
  labels : List Nat
  deriving Repr, DecidableEq

structure Clock where
  prime : Nat
  modulus : Nat
  slope : Nat
  labels : List (Nat × Rat)
  deriving Repr, DecidableEq

/-- Original orbit labels from the pinned native export. -/
def original223 : OriginalClock := ⟨223,224,123,[31,81,143,193]⟩
def original727 : OriginalClock := ⟨727,728,318,[31,333,395,697]⟩
def oddWeight (p : Nat) : Rat := (p : Rat) / ((p+1 : Nat) : Rat)

def originalWeight (g : OriginalClock) (u v : Nat) : Rat :=
  if g.labels.contains ((g.slope*(j₀+width*u)+(n₀+width*v))%g.modulus)
    then oddWeight g.prime else 0

def project (g : OriginalClock) (inverse : Nat) : Clock :=
  let common := Nat.gcd width g.modulus
  let q := g.modulus/common
  ⟨g.prime, q, g.slope%q, g.labels.filterMap fun r =>
    if r%common == n₀%common then
      some ((((r-n₀)/common)*inverse)%q, oddWeight g.prime)
    else none⟩

def projected223 : Clock := project original223 1
def projected727 : Clock := project original727 74

def Clock.labelWeight (g : Clock) (label : Nat) : Rat :=
  ((g.labels.find? (fun p => p.1 == label)).map Prod.snd).getD 0

def Clock.at (g : Clock) (u v : Nat) : Rat := g.labelWeight ((g.slope*u+v)%g.modulus)

def mean (indices : List Nat) (f : Nat → Rat) : Rat :=
  indices.foldr (fun k sum => f k + sum) 0 / (indices.length : Rat)

def reduce (g : Clock) : Clock :=
  ⟨g.prime, shared, g.slope%shared, (List.range shared).filterMap fun r =>
    let wt := mean (List.range (g.modulus/shared)) (fun k => g.labelWeight (r+shared*k))
    if wt = 0 then none else some (r, wt)⟩

def reduced223 : Clock := reduce projected223
def reduced727 : Clock := reduce projected727

theorem literalProjection :
    projected223 = ⟨223,14,11,[(0,223/224),(7,223/224)]⟩ ∧
    projected727 = ⟨727,91,45,[(0,727/728)]⟩ ∧
    (width / Nat.gcd width original223.modulus*1)%projected223.modulus = 1 ∧
    (width / Nat.gcd width original727.modulus*74)%projected727.modulus = 1 := by
  decide +kernel

theorem literalReduction :
    reduced223 = ⟨223,7,4,[(0,223/224)]⟩ ∧
    reduced727 = ⟨727,7,3,[(0,727/9464)]⟩ := by
  decide +kernel

def selectedRow (c : Bool) : Nat := if c then 7 else 1

set_option maxRecDepth 12000 in
set_option maxHeartbeats 0 in
theorem projectionOnNativeBlock :
    ∀ c : Bool, ∀ v : Fin commonPeriod,
      projected223.at (selectedRow c) v.val = originalWeight original223 (selectedRow c) v.val ∧
      projected727.at (selectedRow c) v.val = originalWeight original727 (selectedRow c) v.val := by
  decide +kernel

set_option maxRecDepth 12000 in
set_option maxHeartbeats 0 in
/-- Match each shared phase by its two marginal moments and joint moment.
This checks the private-digit reduction against the original labels. -/
theorem reductionOnEachPhase :
    ∀ c : Bool, ∀ r : Fin shared,
      let u := selectedRow c
      let vs := (List.range (commonPeriod/shared)).map (fun k => r.val + shared*k)
      mean vs (originalWeight original223 u) = reduced223.at u r.val ∧
      mean vs (originalWeight original727 u) = reduced727.at u r.val ∧
      mean vs (fun v => originalWeight original223 u v * originalWeight original727 u v) =
        reduced223.at u r.val * reduced727.at u r.val := by
  decide +kernel

def OriginalClock.words (g : OriginalClock) : List String :=
  ["original", toString g.prime, toString g.modulus, toString g.slope] ++ g.labels.map toString

def Clock.words (tag : String) (g : Clock) : List String :=
  [tag, toString g.prime, toString g.modulus, toString g.slope] ++
    g.labels.map (fun (r,w) => s!"{r}:{w}")

/-- The expected token stream is generated from the typed pinned label tables. -/
def modelWords (leftRaw : OriginalClock) : List String :=
  let left := project leftRaw 1
  ["head",sourceHead,"cell",toString width,toString j₀,toString n₀,"rows"] ++
    rows.map toString ++ leftRaw.words ++ left.words "projected" ++ original727.words ++
    projected727.words "projected" ++ (reduce left).words "reduced" ++ reduced727.words "reduced"

private def separator (c : Char) : Bool :=
  c == ' ' || c == '\t' || c == '\r' || c == '\n'

private def wordLoop : List Char → List Char → List (List Char) → List (List Char)
  | [], token, done => (if token.isEmpty then done else token.reverse::done).reverse
  | c::rest, token, done =>
    if separator c then
      wordLoop rest [] (if token.isEmpty then done else token.reverse::done)
    else wordLoop rest (c::token) done

def words (payload : String) : List (List Char) := wordLoop payload.toList [] []

def pinnedWords : List (List Char) := (modelWords original223).map String.toList

structure Atom where
  row : Nat
  phase : Nat
  left : Bool
  right : Bool
  deriving Repr, DecidableEq

def atomWeight (a : Atom) : Rat :=
  let left := reduced223.at a.row a.phase
  let right := reduced727.at a.row a.phase
  (if a.left then left else 1-left) * (if a.right then right else 1-right)

def model : Model Atom :=
  ⟨rows.flatMap (fun u => (List.range shared).flatMap (fun phase =>
    [false,true].flatMap (fun l => [false,true].map (fun r => ⟨u,phase,l,r⟩)))), atomWeight⟩

def parent : Branch Atom := ⟨fun _ => true, Atom.left, Atom.right⟩
def rowPick (a : Atom) : Bool := a.row == 7
def branch7 : Branch Atom := restrict parent rowPick
def branch1 : Branch Atom := restrict parent (fun a => !(rowPick a))
def branches : List (Branch Atom) := [branch7,branch1,parent]

theorem branchUnion (a : Atom) :
    (branch7.eligible a || branch1.eligible a) = parent.eligible a ∧
      (branch7.eligible a && branch1.eligible a) = false := by
  change (rowPick a || !rowPick a) = true ∧ (rowPick a && !rowPick a) = false
  cases rowPick a <;> decide

theorem rowMembership :
    model.atoms.all (fun a => (a.row==7 || a.row==1) &&
      (branch7.eligible a == (a.row==7)) && (branch1.eligible a == (a.row==1))) = true := by
  decide +kernel

def originalSurvival (u : Nat) : Rat :=
  mean (List.range commonPeriod) (fun v =>
    (1-originalWeight original223 u v)*(1-originalWeight original727 u v))

def value7 : Rat := 12728353/14839552
def value1 : Rat := 224397/264992
def unionValue : Rat := 25294585/29679104

set_option maxRecDepth 12000 in
set_option maxHeartbeats 0 in
theorem sourceAgreement :
    conditional model branch7 = originalSurvival 7 ∧ conditional model branch1 = originalSurvival 1 := by
  decide +kernel

theorem nativeBranchValues :
    conditional model branch7 = value7 ∧ conditional model branch1 = value1 ∧
      1-conditional model branch7 = 2111199/14839552 ∧
      1-conditional model branch1 = 40595/264992 := by
  decide +kernel

theorem nativeBranchUnionMass :
    model.mass parent.eligible = 14 ∧ model.mass branch7.eligible = 7 ∧
      model.mass branch1.eligible = 7 := by
  decide +kernel

theorem nativeUnionByRecombination :
    conditional model parent = unionValue := by
  have hp7 : 0 < model.mass branch7.eligible := by rw [nativeBranchUnionMass.2.1]; decide
  have hp1 : 0 < model.mass branch1.eligible := by rw [nativeBranchUnionMass.2.2]; decide
  have h := conditionalRecombine model parent rowPick hp7 hp1
  change conditional model parent =
    (model.mass branch7.eligible*conditional model branch7 +
      model.mass branch1.eligible*conditional model branch1) / model.mass parent.eligible at h
  rw [nativeBranchUnionMass.1, nativeBranchUnionMass.2.1, nativeBranchUnionMass.2.2,
    nativeBranchValues.1, nativeBranchValues.2.1] at h
  exact h.trans (by decide +kernel)

theorem nativeUnionExclusion : 1-conditional model parent = 4384519/29679104 := by
  rw [nativeUnionByRecombination]
  decide +kernel

def modelMatches (payload : String) : Bool := words payload == pinnedWords

def verifyNative (payload cert : String) : Bool :=
  modelMatches payload && verifyCertificate model branches cert

theorem verifyNative_sound (payload cert : String) (ok : verifyNative payload cert = true) :
    words payload = pinnedWords ∧ model.Nonnegative ∧
      ∃ cs, parseCertificate cert = some cs ∧ AllBounds model 0 branches cs := by
  simp only [verifyNative, modelMatches, Bool.and_eq_true, beq_iff_eq] at ok
  exact ⟨ok.1, verifyCertificate_sound model branches cert ok.2⟩

end A303656.NativeOverlap
