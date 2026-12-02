import IntervalChain

namespace ClipLedger

def byStart (c d : Clip) : Bool := decide (c.lo ≤ d.lo)

def ordered (clips : List Clip) : List Clip := clips.mergeSort byStart

theorem ordered_perm (clips : List Clip) : (ordered clips).Perm clips :=
  List.mergeSort_perm clips byStart

/-- For the supplied end, check exact geometric coverage of the reported intervals. -/
def checkCoverage (n : Nat) (reported : List Clip) : Bool :=
  checkChain 0 n (ordered reported)

/-- Whole coverage also requires the authoritative clip manifest, including plan and clip keys. -/
def wholeCertificate (n : Nat) (original reported : List Clip) : Bool :=
  decide ((original.map Clip.key).Nodup) &&
    decide (ordered original = ordered reported) && checkCoverage n reported

theorem whole_check_iff (n : Nat) (original reported : List Clip) :
    wholeCertificate n original reported = true ↔
      (original.map Clip.key).Nodup ∧ ordered original = ordered reported ∧
        Chain 0 n (ordered reported) := by
  simp [wholeCertificate, checkCoverage, check_chain_iff, and_assoc]

theorem coverage_sound (n : Nat) (reported : List Clip) (h : checkCoverage n reported = true) :
    ∀ i, i < n ↔ ∃ c ∈ reported, c.Covers i := by
  have hc := (check_chain_iff 0 n (ordered reported)).mp h
  have hp := ordered_perm reported
  intro i
  simpa only [Nat.zero_le, true_and, hp.mem_iff] using chain_coverage hc i

theorem coverage_end_unique (reported : List Clip) {n m : Nat}
    (hn : checkCoverage n reported = true) (hm : checkCoverage m reported = true) : n = m := by
  have hnm := (coverage_sound m reported hm n).trans (coverage_sound n reported hn n).symm
  have hmn := (coverage_sound n reported hn m).trans (coverage_sound m reported hm m).symm
  omega

structure Whole (n : Nat) (original reported : List Clip) : Prop where
  matched : reported.Perm original
  keys : (reported.map Clip.key).Nodup
  endpoints : Chain 0 n (ordered reported)
  sortedDisjoint : (ordered reported).Pairwise (fun c d => c.hi ≤ d.lo)
  coverage : ∀ i, i < n ↔ ∃ c ∈ reported, c.Covers i
  unique : ∀ i c d, c ∈ reported → d ∈ reported → c.Covers i → d.Covers i → c = d

/-- Every expected report is present with the same plan, clip identity, and endpoints. -/
theorem whole_sound (n : Nat) (original reported : List Clip)
    (h : wholeCertificate n original reported = true) : Whole n original reported := by
  obtain ⟨hk, heq, hc⟩ := (whole_check_iff n original reported).mp h
  have hr := ordered_perm reported
  have hMatch : reported.Perm original :=
    hr.symm.trans ((List.Perm.of_eq heq.symm).trans (ordered_perm original))
  have hh : checkCoverage n reported = true := (check_chain_iff 0 n (ordered reported)).mpr hc
  exact ⟨hMatch, (hMatch.symm.map Clip.key).nodup hk, hc, chain_ordered_disjoint hc, coverage_sound n reported hh,
    fun i c d hcm hdm hi hj => chain_unique hc i
      (hr.mem_iff.mpr hcm) (hr.mem_iff.mpr hdm) hi hj⟩

theorem every_clip (n : Nat) (original reported : List Clip)
    (h : wholeCertificate n original reported = true) (c : Clip) :
    c ∈ original ↔ c ∈ reported :=
  (whole_sound n original reported h).matched.mem_iff.symm

theorem every_index_exactly_once (n : Nat) (original reported : List Clip)
    (h : wholeCertificate n original reported = true) (i : Nat) (hi : i < n) :
    ∃ c ∈ reported, c.Covers i ∧ ∀ d ∈ reported, d.Covers i → d = c := by
  have hs := whole_sound n original reported h
  obtain ⟨c, hc, hit⟩ := (hs.coverage i).mp hi
  exact ⟨c, hc, hit, fun d hd hhit => hs.unique i d c hd hc hhit hit⟩

end ClipLedger
