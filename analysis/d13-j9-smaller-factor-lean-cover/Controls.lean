import D13J9

namespace SmallerFactorControls

open SmallerFactor

def toyProgression : D13J9.Block → Progression
  | .b30 => ⟨5, 2, 3⟩
  | .b31 => ⟨5, 4, 2⟩
  | .b33 => ⟨7, 3, 2⟩

def toyResidue : D13J9.Block → Nat
  | .b30 | .b31 | .b33 => 1

def toyStock : D13J9.Block → Nat
  | .b30 => 13
  | .b31 => 17
  | .b33 => 19

def packet (m : Nat) (r : Progression) (plan lo hi : Nat) : Receipt :=
  let clip : ClipLedger.Clip := ⟨plan, 0, lo, hi⟩
  ⟨clip, ReceiptFold.modProduct m (r.clipTerms clip)⟩

def full (m : Nat) (r : Progression) : List Receipt :=
  [packet m r 100 0 1, packet m r 200 1 r.count]

theorem full_authentic (m : Nat) (r : Progression) : Authentic m r (full m r) := by
  intro t ht
  simp only [full, List.mem_cons, List.not_mem_nil, or_false] at ht
  rcases ht with rfl | rfl <;> rfl

theorem toy_windows (b : D13J9.Block) : ExactWindow (toyProgression b) 5 10 (toyResidue b) := by
  cases b <;> exact ⟨by decide, by decide, by decide, by decide, by decide, by decide, by decide⟩

theorem toy_all_unit (b : D13J9.Block) :
    reportUnit (toyStock b) (toyProgression b) (full (toyStock b) (toyProgression b)) = true := by
  cases b <;> decide

/-- Independently check the full certificate on either allocation in the toy model. -/
theorem toy_excluded (s : D13J9.Neighbor) {p q : Nat}
    (hpf : 5 ≤ p) (hqf : 5 ≤ q) (hCut : p * q ≤ 120)
    (hp : p ∣ toyStock .b31) (hq : q ∣ toyStock s.block)
    (hpMod : p % (toyProgression .b31).step = 1)
    (hqMod : q % (toyProgression s.block).step = toyResidue s.block) : False := by
  refine exclude_pair (toy_windows .b31) (toy_windows s.block) (by omega) (by omega)
    hpf hqf hp hq (by cases s <;> decide) hCut (by decide) hpMod hqMod
    (toy_all_unit .b31) (toy_all_unit s.block) (full_authentic _ _) (full_authentic _ _)

def omittedFirst : List Receipt := [packet 5 (toyProgression .b31) 200 1 2]

theorem omitted_authentic : Authentic 5 (toyProgression .b31) omittedFirst := by
  intro t ht
  have he : t = packet 5 (toyProgression .b31) 200 1 2 := by
    simpa only [omittedFirst, List.mem_singleton] using ht
  subst t
  rfl

/-- Block 31's changed toy stock 5 admits the exact pair (5, 13).
The omitted first term is the divisor that the nonunit test detects when restored. -/
theorem omitted_factor_witness :
    (5 : Nat) ∣ 5 ∧ (13 : Nat) ∣ toyStock .b30 ∧ Nat.gcd 5 (toyStock .b30) = 1 ∧
    5 * 13 ≤ 120 ∧ 5 % (toyProgression .b31).step = 1 ∧
    13 % (toyProgression .b30).step = 1 ∧
    5 = (toyProgression .b31).term 0 := by decide

theorem omitted_unit_but_incomplete :
    Nat.gcd (ReceiptFold.modProduct 5 (omittedFirst.map Receipt.residue)) 5 = 1 ∧
    reportUnit 5 (toyProgression .b31) omittedFirst = false := by decide

theorem restored_complete_but_nonunit :
    covered (r := toyProgression .b31) (full 5 (toyProgression .b31)) = true ∧
    Nat.gcd (ReceiptFold.modProduct 5 ((full 5 (toyProgression .b31)).map Receipt.residue)) 5 = 5 ∧
    reportUnit 5 (toyProgression .b31) (full 5 (toyProgression .b31)) = false := by decide

theorem native_endpoints :
    (D13J9.branch .b30).term 68288037380 = 373968869095009 ∧
    (D13J9.branch .b31).term 4016943375 = 373968869086193 ∧
    (D13J9.branch .b33).term 22762679126 = 373968869089537 ∧
    (D13J9.branch .b31).term 16777232 = 1857413799761 ∧
    (D13J9.branch .b31).term 16777233 = 1857413892785 := by decide

/-- The actual published number of block-31 terms is insufficient even with any claimed residue. -/
theorem native_prefix_rejected (stock r : Nat) :
    reportUnit stock (D13J9.branch .b31) [⟨⟨0, 0, 0, 16777233⟩, r⟩] = false := by
  have h : covered (r := D13J9.branch .b31) [⟨⟨0, 0, 0, 16777233⟩, r⟩] = false := by rfl
  simp only [reportUnit, h, Bool.false_and]

theorem native_prefix_blocks_reportAll (stock : D13J9.Block → Nat)
    (receipts : D13J9.Block → List Receipt) (r : Nat)
    (h : receipts .b31 = [⟨⟨0, 0, 0, 16777233⟩, r⟩]) :
    D13J9.reportAll stock receipts = false := by
  simp [D13J9.reportAll, h, native_prefix_rejected]

end SmallerFactorControls

#print axioms SmallerFactor.ExactWindow.address_iff
#print axioms SmallerFactor.smaller_address
#print axioms SmallerFactor.term_mem_clip
#print axioms SmallerFactor.no_factor_of_reportUnit
#print axioms SmallerFactor.distinct_of_coprime_blocks
#print axioms SmallerFactor.exclude_pair
#print axioms D13J9.signed_root_of_archived_root
#print axioms D13J9.branch_window
#print axioms D13J9.cap_arithmetic
#print axioms D13J9.cut_to_quotient
#print axioms D13J9.quotient_cut_iff
#print axioms D13J9.mod_lcm_eq_of_mod_eq
#print axioms D13J9.pivot_crt
#print axioms D13J9.signed_progressions
#print axioms D13J9.smaller_factor_branch
#print axioms D13J9.reportAll_iff
#print axioms D13J9.exclude_original
#print axioms SmallerFactorControls.toy_excluded
#print axioms SmallerFactorControls.omitted_authentic
#print axioms SmallerFactorControls.omitted_factor_witness
#print axioms SmallerFactorControls.omitted_unit_but_incomplete
#print axioms SmallerFactorControls.restored_complete_but_nonunit
#print axioms SmallerFactorControls.native_endpoints
#print axioms SmallerFactorControls.native_prefix_rejected
#print axioms SmallerFactorControls.native_prefix_blocks_reportAll
