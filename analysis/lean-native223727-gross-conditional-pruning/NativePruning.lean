import NativeOverlapControls
import CertifiedPruning

open ConditionalBounds ConditioningSelection
open A303656.NativeOverlap NativeOverlapControls

namespace A303656.NativePruning

inductive Mode where
  | conditional
  | gross
  deriving Repr, DecidableEq

structure Entry where
  branch : Branch Atom
  claim : Claim

def entries (bs : List (Branch Atom)) (cs : List Claim) : List Entry :=
  List.zipWith Entry.mk bs cs

def Entry.index (e : Entry) := e.claim.index
def Entry.eligible (_ : Entry) : Bool := true

def grossMass : Rat := model.mass parent.eligible

theorem grossMass_pos : 0 < grossMass := by
  change 0 < model.mass parent.eligible
  rw [nativeBranchUnionMass.1]
  decide

def exactScore (mode : Mode) (e : Entry) : Rat :=
  match mode with
  | .conditional => conditional model e.branch
  | .gross => model.mass e.branch.survives / grossMass

def scale (mode : Mode) (e : Entry) : Rat :=
  match mode with
  | .conditional => 1
  | .gross => model.mass e.branch.eligible / grossMass

def band (mode : Mode) (e : Entry) : Interval :=
  ⟨e.claim.lower.value * scale mode e, e.claim.upper.value * scale mode e⟩

theorem conditional_to_gross {e : Entry} (h : 0 < model.mass e.branch.eligible) :
    conditional model e.branch * scale .gross e = exactScore .gross e := by
  change (model.mass e.branch.survives / model.mass e.branch.eligible) *
    (model.mass e.branch.eligible / grossMass) = model.mass e.branch.survives / grossMass
  rw [Rat.div_def (model.mass e.branch.eligible) grossMass, ← Rat.mul_assoc,
    Rat.div_mul_cancel (Rat.ne_of_gt h), ← Rat.div_def]

theorem band_sound {mode : Mode} {e : Entry} (h : e.claim.Bounds model e.branch) :
    (band mode e).Contains (exactScore mode e) := by
  have hlo := h.2.2.2.1
  have hhi := h.2.2.2.2
  cases mode with
  | conditional =>
    simpa only [band, scale, exactScore, Interval.Contains, Rat.mul_one] using And.intro hlo hhi
  | gross =>
    have nonneg : 0 ≤ scale .gross e := by
      unfold scale
      rw [Rat.div_def]
      exact Rat.mul_nonneg (Rat.le_of_lt h.2.2.1)
        (Rat.le_of_lt (Rat.inv_pos.mpr grossMass_pos))
    rw [← conditional_to_gross h.2.2.1]
    exact ⟨Rat.mul_le_mul_of_nonneg_right hlo nonneg,Rat.mul_le_mul_of_nonneg_right hhi nonneg⟩

theorem entries_sound {bs : List (Branch Atom)} {cs : List Claim} {start : Nat}
    (valid : AllBounds model start bs cs) (mode : Mode) :
    ∀ e ∈ entries bs cs, (band mode e).Contains (exactScore mode e) := by
  induction bs generalizing cs start with
  | nil => simp [entries]
  | cons b tail ih =>
    cases cs with
    | nil => simp [entries]
    | cons c rest =>
      intro e he
      rcases List.mem_cons.mp he with eq | next
      · subst e
        exact band_sound valid.2.1
      · exact ih valid.2.2 e next

def pool (cs : List Claim) : List Entry := entries branches cs

def retained (mode : Mode) (cs : List Claim) : List Entry :=
  CertifiedPruning.prune Entry.eligible (band mode) (pool cs)

def winners (mode : Mode) (cs : List Claim) : List Nat := (retained mode cs).map Entry.index

def exactSource (payload : String) : Bool := payload.toList == upstreamPayload.toList

theorem exactSource_sound {payload : String} (h : exactSource payload = true) :
    payload.toList = upstreamPayload.toList ∧ words payload = pinnedWords := by
  have eq : payload.toList = upstreamPayload.toList := beq_iff_eq.mp h
  refine ⟨eq,?_⟩
  have eq' : payload = upstreamPayload := by simpa only [String.toList_inj] using eq
  rw [eq']
  exact exportIdentity

def verify (mode : Mode) (payload cert : String) : Option (List Nat) := do
  if !exactSource payload || !verifyNative payload cert then none
  else
    let cs ← parseCertificate cert
    return winners mode cs

theorem keepPossible {mode : Mode} {cs : List Claim} (values : Entry → Rat)
    (h : ∀ e ∈ pool cs, (band mode e).Contains (values e))
    {e : Entry} (mem : e ∈ pool cs)
    (maximal : ∀ b ∈ pool cs, values b ≤ values e) :
    e.index ∈ winners mode cs := by
  have he : e ∈ retained mode cs :=
    CertifiedPruning.preservesPossibleMax values (fun b hb _ => h b hb)
      mem rfl (fun b hb _ => maximal b hb)
  exact List.mem_map.mpr ⟨e,he,rfl⟩

/-- Acceptance fixes the complete native source bytes and gives sound
bounds and maximizer protection for the selected normalization. -/
theorem verify_sound {mode : Mode} {payload cert : String} {out : List Nat}
    (ok : verify mode payload cert = some out) :
    payload.toList = upstreamPayload.toList ∧ words payload = pinnedWords ∧
    ∃ cs, parseCertificate cert = some cs ∧ AllBounds model 0 branches cs ∧
      out = winners mode cs ∧
      (∀ e ∈ pool cs, (band mode e).Contains (exactScore mode e)) ∧
      (∀ e ∈ pool cs, (∀ b ∈ pool cs, exactScore mode b ≤ exactScore mode e) → e.index ∈ out) := by
  have hv : exactSource payload = true ∧ verifyNative payload cert = true := by
    cases hx : exactSource payload <;> cases hy : verifyNative payload cert <;>
      simp_all [verify]
  obtain ⟨bytes, tokens⟩ := exactSource_sound hv.1
  obtain ⟨_,_,cs,parse,valid⟩ := verifyNative_sound payload cert hv.2
  have eq : out = winners mode cs := by
    simpa [verify, hv.1, hv.2, parse] using ok.symm
  refine ⟨bytes,tokens,cs,parse,valid,eq,entries_sound valid mode,?_⟩
  intro e mem maximum
  rw [eq]
  exact keepPossible _ (entries_sound valid mode) mem maximum

end A303656.NativePruning
