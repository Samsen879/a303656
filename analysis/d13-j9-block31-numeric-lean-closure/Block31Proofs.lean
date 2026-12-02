import Block31Data
import Retiling

namespace D13Block31Closure

open ClipLedger ReceiptFold SmallerFactor

abbrev branch : Progression := D13J9.branch .b31

def known : List Receipt := beforeShort ++ [shortened, farEnd]
def knownOmitted : List Receipt := beforeShort ++ [farEnd]
def initial (x : Nat) : Receipt := ⟨initialClip, x⟩
def full (x : Nat) : List Receipt := initial x :: known
def omitted (x : Nat) : List Receipt := initial x :: knownOmitted

def fullClips : List Clip := initialClip :: known.map Receipt.clip
def beforeGap : List Clip := initialClip :: beforeShort.map Receipt.clip
def afterGap : List Clip := [farEnd.clip]

def newFive : List Receipt := beforeShort.drop 8
def newSix : List Receipt := newFive ++ [shortened]
def folded (rs : List Receipt) : Nat := modProduct modulus (rs.map Receipt.residue)

set_option maxRecDepth 8192
set_option maxHeartbeats 1000000

theorem stock_size : 2 ^ 3634 ≤ modulus ∧ modulus < 2 ^ 3635 := by decide +kernel

theorem full_chain : Chain 0 branch.count fullClips :=
  (check_chain_iff _ _ _).mp (by decide +kernel)

theorem full_manifest : fullClips.length = 16 ∧ (fullClips.map Clip.key).Nodup := by
  decide +kernel

theorem covers_exactly_once {i : Nat} (hi : i < branch.count) :
    ∃ c ∈ fullClips, c.Covers i ∧ ∀ d ∈ fullClips, d.Covers i → d = c := by
  obtain ⟨c, hc, hcovers⟩ := (chain_coverage full_chain i).mp ⟨Nat.zero_le i, hi⟩
  exact ⟨c, hc, hcovers, fun d hd hdc => chain_unique full_chain i hd hc hdc hcovers⟩

theorem known_units :
    known.all (fun r => decide (r.residue < modulus ∧ Nat.gcd r.residue modulus = 1)) = true := by
  decide +kernel

theorem known_fold :
    folded known = expectedKnown ∧ Nat.gcd expectedKnown modulus = 1 := by
  decide +kernel

theorem known_omitted_fold :
    folded knownOmitted = expectedKnownOmitted ∧ Nat.gcd expectedKnownOmitted modulus = 1 := by
  decide +kernel

theorem published_new_folds :
    folded newSix = expectedNewSix ∧ Nat.gcd expectedNewSix modulus = 1 ∧
    folded newFive = expectedNewFive ∧ Nat.gcd expectedNewFive modulus = 1 := by
  decide +kernel

theorem shortened_shape :
    shortened.clip.lo = gapLo ∧ shortened.clip.hi = gapHi ∧ gapHi - gapLo = 251658223 ∧
    branch.term gapLo = 326479632059057 ∧ branch.term (gapHi - 1) = 349889886502385 ∧
    branch.term gapHi = 349889886595409 ∧
    (gapHi - gapLo) / 16384 = shortGroups ∧ (gapHi - gapLo) % 16384 = shortTail ∧
    (List.range 4).map (ProgressionRetiling.classLength (gapHi - gapLo) 4) = shortQuarterCounts := by
  decide +kernel

theorem shortened_retile_fold :
    modProduct modulus shortQuarterResidues = shortened.residue ∧
    shortQuarterResidues.all (fun x => decide (x < modulus ∧ Nat.gcd x modulus = 1)) = true := by
  decide +kernel

theorem exact_omission (i : Nat) :
    (∃ c ∈ beforeGap ++ afterGap, c.Covers i) ↔ i < gapLo ∨ gapHi ≤ i ∧ i < branch.count := by
  have hBefore : Chain 0 gapLo beforeGap := (check_chain_iff _ _ _).mp (by decide +kernel)
  have hAfter : Chain gapHi branch.count afterGap := (check_chain_iff _ _ _).mp (by decide +kernel)
  constructor
  · rintro ⟨c, hc, hi⟩
    rcases List.mem_append.mp hc with h | h
    · exact Or.inl ((chain_coverage hBefore i).mpr ⟨c, h, hi⟩).2
    · exact Or.inr ((chain_coverage hAfter i).mpr ⟨c, h, hi⟩)
  · rintro (h | h)
    · obtain ⟨c, hc, hi⟩ := (chain_coverage hBefore i).mp ⟨Nat.zero_le i, h⟩
      exact ⟨c, List.mem_append_left _ hc, hi⟩
    · obtain ⟨c, hc, hi⟩ := (chain_coverage hAfter i).mp h
      exact ⟨c, List.mem_append_right _ hc, hi⟩

theorem omission_rejected (x : Nat) : reportUnit modulus branch (omitted x) = false := by
  have h : covered (r := branch) (omitted x) = false := by
    change checkChain 0 branch.count (beforeGap ++ afterGap) = false
    decide +kernel
  simp only [reportUnit, h, Bool.false_and]

theorem exact_fold (x : Nat) : folded (full x) = (x * expectedKnown) % modulus := by
  change modProduct modulus ([x] ++ known.map Receipt.residue) = _
  rw [modProduct_append, show modProduct modulus (known.map Receipt.residue) = expectedKnown
    from known_fold.1, modProduct_exact, exactProduct, exactProduct, Nat.mul_one, Nat.mod_mul_mod]

theorem exact_omitted_fold (x : Nat) : folded (omitted x) = (x * expectedKnownOmitted) % modulus := by
  change modProduct modulus ([x] ++ knownOmitted.map Receipt.residue) = _
  rw [modProduct_append, show modProduct modulus (knownOmitted.map Receipt.residue) = expectedKnownOmitted
    from known_omitted_fold.1, modProduct_exact, exactProduct, exactProduct, Nat.mul_one, Nat.mod_mul_mod]

/-- Exactly the missing numeric unit condition for the whole branch. -/
theorem full_gcd_iff_initial_gcd (x : Nat) :
    Nat.gcd (folded (full x)) modulus = 1 ↔ Nat.gcd x modulus = 1 := by
  rw [exact_fold, ← Nat.gcd_rec, Nat.gcd_comm]
  change Nat.Coprime (x * expectedKnown) modulus ↔ Nat.Coprime x modulus
  exact ⟨Nat.Coprime.coprime_mul_right, fun h => Nat.Coprime.mul_left h known_fold.2⟩

theorem full_gcd_of_initial_gcd {x : Nat} (h : Nat.gcd x modulus = 1) :
    Nat.gcd (folded (full x)) modulus = 1 :=
  (full_gcd_iff_initial_gcd x).mpr h

theorem omitted_gcd_of_initial_gcd {x : Nat} (h : Nat.gcd x modulus = 1) :
    Nat.gcd (folded (omitted x)) modulus = 1 := by
  rw [exact_omitted_fold, ← Nat.gcd_rec, Nat.gcd_comm]
  exact Nat.Coprime.mul_left h known_omitted_fold.2

theorem report_of_initial_gcd {x : Nat} (h : Nat.gcd x modulus = 1) :
    reportUnit modulus branch (full x) = true := by
  unfold reportUnit
  apply Bool.and_eq_true_iff.mpr
  exact ⟨(check_chain_iff _ _ _).mpr full_chain,
    decide_eq_true ⟨by decide +kernel, full_gcd_of_initial_gcd h⟩⟩

/-- A unit premise about the initial interval's exact progression product. -/
def InitialExactUnit : Prop :=
  Nat.gcd (modProduct modulus (branch.clipTerms initialClip)) modulus = 1

theorem no_block31_factor_of_initial {x : Nat}
    (hExact : x = modProduct modulus (branch.clipTerms initialClip))
    (hUnit : Nat.gcd x modulus = 1) (hKnown : Authentic modulus branch known)
    {i : Nat} (hi : i < branch.count) : ¬ (branch.term i ∣ modulus) := by
  have hAuth : Authentic modulus branch (full x) := by
    intro t ht
    change t ∈ initial x :: known at ht
    rcases List.mem_cons.mp ht with h | h
    · subst t
      exact hExact
    · exact hKnown t h
  have hTerm : 1 < branch.term i := by
    change 1 < 296728570193 + 93024 * i
    omega
  intro hDiv
  exact no_factor_of_reportUnit (report_of_initial_gcd hUnit) hAuth hi hTerm hDiv rfl

theorem no_block31_factor (hInitial : InitialExactUnit)
    (hKnown : Authentic modulus branch known) {i : Nat} (hi : i < branch.count) :
    ¬ (branch.term i ∣ modulus) := by
  have hPrefix : ∃ x, x = modProduct modulus (branch.clipTerms initialClip) ∧ Nat.gcd x modulus = 1 :=
    Exists.intro (modProduct modulus (branch.clipTerms initialClip)) (And.intro (Eq.refl _) hInitial)
  obtain ⟨x, hExact, hUnit⟩ := hPrefix
  exact no_block31_factor_of_initial hExact hUnit hKnown hi

/-- Transfer to the native signed candidate when its block-31 factor is smaller. -/
theorem no_native_pivot_smaller {stock : D13J9.Block → Nat} {e p q : Nat} {s : D13J9.Neighbor}
    (hStock : stock .b31 = modulus) (hPair : D13J9.CandidatePair stock e p q s)
    (hCoprime : Nat.gcd (stock .b31) (stock s.block) = 1)
    (hInitial : InitialExactUnit) (hKnown : Authentic modulus branch known) : ¬ p < q := by
  intro hLt
  rcases D13J9.smaller_factor_branch hPair hCoprime with ⟨_, i, hi, he⟩ | ⟨hGt, _⟩
  · exact no_block31_factor hInitial hKnown hi (he ▸ hStock ▸ hPair.pStock)
  · omega

/-- The independently supplied, hash-bound initial residue is a reduced unit. -/
theorem seed_unit : seedResidue < modulus ∧ Nat.gcd seedResidue modulus = 1 := by
  decide +kernel

/-- Fold all 16 numeric residues and evaluate the gcd in the kernel. -/
theorem actual_full_fold :
    folded (full seedResidue) = expectedFull ∧ Nat.gcd expectedFull modulus = 1 := by
  decide +kernel

/-- The 15 numeric residues retained after the actual shortened-tile omission. -/
theorem actual_omitted_fold :
    folded (omitted seedResidue) = expectedFullOmitted ∧
    Nat.gcd expectedFullOmitted modulus = 1 := by
  decide +kernel

theorem actual_full_report : reportUnit modulus branch (full seedResidue) = true :=
  report_of_initial_gcd seed_unit.2

theorem actual_omission_rejected : reportUnit modulus branch (omitted seedResidue) = false :=
  omission_rejected seedResidue

/-- The compact replay supplies the unit and coverage checks. The stated
evaluation premise links the 16 supplied residues to the progression products. -/
theorem no_certified_block31_factor (hAuth : Authentic modulus branch (full seedResidue))
    {i : Nat} (hi : i < branch.count) : ¬ (branch.term i ∣ modulus) := by
  have hTerm : 1 < branch.term i := by
    change 1 < 296728570193 + 93024 * i
    omega
  intro hDiv
  exact no_factor_of_reportUnit actual_full_report hAuth hi hTerm hDiv rfl

end D13Block31Closure

#print axioms D13Block31Closure.stock_size
#print axioms D13Block31Closure.full_chain
#print axioms D13Block31Closure.full_manifest
#print axioms D13Block31Closure.covers_exactly_once
#print axioms D13Block31Closure.known_units
#print axioms D13Block31Closure.known_fold
#print axioms D13Block31Closure.known_omitted_fold
#print axioms D13Block31Closure.published_new_folds
#print axioms D13Block31Closure.shortened_shape
#print axioms D13Block31Closure.shortened_retile_fold
#print axioms D13Block31Closure.exact_omission
#print axioms D13Block31Closure.omission_rejected
#print axioms D13Block31Closure.exact_fold
#print axioms D13Block31Closure.exact_omitted_fold
#print axioms D13Block31Closure.full_gcd_iff_initial_gcd
#print axioms D13Block31Closure.full_gcd_of_initial_gcd
#print axioms D13Block31Closure.omitted_gcd_of_initial_gcd
#print axioms D13Block31Closure.report_of_initial_gcd
#print axioms D13Block31Closure.no_block31_factor_of_initial
#print axioms D13Block31Closure.no_block31_factor
#print axioms D13Block31Closure.no_native_pivot_smaller
#print axioms D13Block31Closure.seed_unit
#print axioms D13Block31Closure.actual_full_fold
#print axioms D13Block31Closure.actual_omitted_fold
#print axioms D13Block31Closure.actual_full_report
#print axioms D13Block31Closure.actual_omission_rejected
#print axioms D13Block31Closure.no_certified_block31_factor
