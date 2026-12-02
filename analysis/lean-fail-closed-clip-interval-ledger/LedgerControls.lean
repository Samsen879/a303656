import Ledger

namespace ClipLedger.Controls

/-- Synthetic clips at the actual prefix and whole-range endpoints. -/
def a : Clip := ⟨21, 0, 0, 4096⟩
def b : Clip := ⟨34, 0, 4096, 8472⟩
def c : Clip := ⟨21, 1, 8472, 12288⟩
def d : Clip := ⟨47, 0, 12288, 16001⟩

def original : List Clip := [a, c, b, d]
def full : List Clip := [d, b, c, a]
def prefixOriginal : List Clip := [a, b]
def prefixReport : List Clip := [b, a]

theorem ordered_full : ordered full = [a, b, c, d] := by
  simp [ordered, full, a, b, c, d, byStart, List.mergeSort]

theorem ordered_original : ordered original = [a, b, c, d] := by
  simp [ordered, original, a, b, c, d, byStart, List.mergeSort]

theorem ordered_prefix : ordered prefixReport = [a, b] := by
  simp [ordered, prefixReport, a, b, byStart, List.mergeSort]

theorem ordered_prefix_original : ordered prefixOriginal = [a, b] := by
  simp [ordered, prefixOriginal, a, b, byStart, List.mergeSort]

theorem full_accepted : wholeCertificate 16001 original full = true := by
  apply (whole_check_iff 16001 original full).mpr
  refine ⟨by decide +kernel, ordered_original.trans ordered_full.symm, ?_⟩
  rw [ordered_full]
  simp [Chain, a, b, c, d]

theorem prefix_accepted_for_prefix : wholeCertificate 8472 prefixOriginal prefixReport = true := by
  apply (whole_check_iff 8472 prefixOriginal prefixReport).mpr
  refine ⟨by decide +kernel, ordered_prefix_original.trans ordered_prefix.symm, ?_⟩
  rw [ordered_prefix]
  simp [Chain, a, b]

theorem prefix_coverage : checkCoverage 8472 prefixReport = true :=
  (check_chain_iff 0 8472 (ordered prefixReport)).mpr (whole_sound _ _ _ prefix_accepted_for_prefix).endpoints

theorem prefix_cannot_cover_full : checkCoverage 16001 prefixReport = false := by
  cases h : checkCoverage 16001 prefixReport
  · rfl
  · have he := coverage_end_unique prefixReport prefix_coverage h
    omega

theorem omission_rejected (manifest : List Clip) :
    wholeCertificate 16001 manifest prefixReport = false := by
  simp [wholeCertificate, prefix_cannot_cover_full]

theorem prefix_excludes_cut : ¬ ∃ clip ∈ prefixReport, clip.Covers 8472 := by
  intro h
  have hn := (coverage_sound 8472 prefixReport prefix_coverage 8472).mpr h
  omega

theorem full_contains_cut : ∃ clip ∈ full, clip.Covers 8472 ∧
    ∀ other ∈ full, other.Covers 8472 → other = clip :=
  every_index_exactly_once 16001 original full full_accepted 8472 (by decide)

def stretched : List Clip := [{ a with hi := b.hi }, c, d]

theorem stretched_geometry : checkCoverage 16001 stretched = true := by
  have he : ordered stretched = stretched := by
    simp [ordered, stretched, a, b, c, d, byStart, List.mergeSort]
  rw [checkCoverage, he]
  decide +kernel

theorem stretched_omission_rejected : wholeCertificate 16001 original stretched = false := by
  cases h : wholeCertificate 16001 original stretched
  · rfl
  · have hm := (every_clip 16001 original stretched h b).mp (by decide +kernel)
    exact False.elim ((by decide +kernel : b ∉ stretched) hm)

def overlap : List Clip := [a, { b with lo := 4095 }, c, d]
def gap : List Clip := [a, { b with lo := 4097 }, c, d]

theorem overlap_rejected : checkCoverage 16001 overlap = false := by
  have he : ordered overlap = overlap := by
    simp [ordered, overlap, a, b, c, d, byStart, List.mergeSort]
  rw [checkCoverage, he]
  decide +kernel

theorem gap_rejected : checkCoverage 16001 gap = false := by
  have he : ordered gap = gap := by
    simp [ordered, gap, a, b, c, d, byStart, List.mergeSort]
  rw [checkCoverage, he]
  decide +kernel

theorem empty_control : wholeCertificate 0 [] [] = true ∧ checkCoverage 1 [] = false := by
  decide +kernel

def duplicateKey : List Clip := [⟨7, 0, 0, 1⟩, ⟨7, 0, 1, 2⟩]

theorem duplicate_key_rejected : wholeCertificate 2 duplicateKey duplicateKey = false := by
  have hk : ¬(duplicateKey.map Clip.key).Nodup := by decide +kernel
  simp [wholeCertificate, hk]

end ClipLedger.Controls
