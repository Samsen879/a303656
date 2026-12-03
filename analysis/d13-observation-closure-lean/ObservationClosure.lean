import ObservationPowerset

namespace ObservationClosure

open ObservationPowerset

variable {α ν : Type}

abbrev Pool (α : Type) := List (State α)
abbrev Certificate (α : Type) := List (Pool α)

def Same (p q : Pool α) : Prop := ∀ s, s ∈ p ↔ s ∈ q
def Safe (p : Pool α) : Prop := ∀ s ∈ p, bad s = false

def checkRow [DecidableEq α] (expected got : Pool α) : Bool :=
  got.all (fun s => decide (s ∈ expected) && !bad s) &&
  expected.all (fun s => decide (s ∈ got))

theorem row_iff [DecidableEq α] {expected got : Pool α} :
    checkRow expected got = true ↔ Same got expected ∧ Safe got := by
  simp only [checkRow,Bool.and_eq_true,List.all_eq_true,decide_eq_true_eq,Bool.not_eq_true']
  constructor
  · rintro ⟨hl,hr⟩
    exact ⟨fun s => ⟨fun h => (hl s h).1,hr s⟩,fun s h => (hl s h).2⟩
  · rintro ⟨he,hs⟩
    exact ⟨fun s h => ⟨(he s).mp h,hs s h⟩,fun s => (he s).mpr⟩

private theorem frontier_same [DecidableEq α] [DecidableEq ν]
    {p q : Pool α} (h : Same p q) (gs : List (Layer α ν)) :
    Same (frontier p gs) (frontier q gs) := by
  intro s
  rw [frontier_iff,frontier_iff]
  constructor
  · rintro ⟨a,ha,v,hv⟩
    exact ⟨a,(h a).mp ha,v,hv⟩
  · rintro ⟨a,ha,v,hv⟩
    exact ⟨a,(h a).mpr ha,v,hv⟩

private def checkRows [DecidableEq α] [DecidableEq ν] (expected : Pool α) :
    List (Layer α ν) → Certificate α → Bool
  | [], [row] => checkRow expected row
  | g::gs, row::rows => checkRow expected row && checkRows (next g row) gs rows
  | _, _ => false

/-- Successor rows must be exact: every letter is checked and every
listed endpoint-set pair has a predecessor. The requested bound is
explicit, so a truncated certificate cannot shorten the claim. -/
def verify [DecidableEq α] [DecidableEq ν] (start : State α)
    (gs : List (Layer α ν)) (bound : Nat) (cert : Certificate α) : Bool :=
  decide (bound ≤ gs.length) && checkRows [start] (gs.take bound) cert

private theorem checked_rows [DecidableEq α] [DecidableEq ν] {expected : Pool α}
    {gs : List (Layer α ν)} {cert : Certificate α}
    (h : checkRows expected gs cert = true) :
    cert.length = gs.length+1 ∧
      ∀ i ≤ gs.length, ∃ row, cert[i]? = some row ∧
        Same row (frontier expected (gs.take i)) ∧ Safe row := by
  induction gs generalizing expected cert with
  | nil =>
    cases cert with
    | nil => cases h
    | cons row rows =>
      cases rows with
      | nil =>
        obtain ⟨he,hs⟩ := row_iff.mp h
        refine ⟨rfl,fun i hi => ?_⟩
        have h0 : i = 0 := by simpa using hi
        subst i
        exact ⟨row,rfl,he,hs⟩
      | cons another rows => cases h
  | cons g gs ih =>
    cases cert with
    | nil => cases h
    | cons row cert =>
      simp only [checkRows,Bool.and_eq_true] at h
      obtain ⟨he,hs⟩ := row_iff.mp h.1
      obtain ⟨hlen,readback⟩ := ih h.2
      refine ⟨by simp [hlen],fun i hi => ?_⟩
      cases i with
      | zero => exact ⟨row,rfl,he,hs⟩
      | succ i =>
        obtain ⟨r,hr,hmem,hSafe⟩ := readback i (Nat.le_of_succ_le_succ hi)
        have eq := frontier_same (gs := (g::gs).take (i+1)) he
        exact ⟨r,hr,fun s => (hmem s).trans (eq s),hSafe⟩

theorem exact_readback [DecidableEq α] [DecidableEq ν] {start : State α}
    {gs : List (Layer α ν)} {bound : Nat} {cert : Certificate α}
    (h : verify start gs bound cert = true) :
    bound ≤ gs.length ∧ cert.length = bound+1 ∧
      ∀ i ≤ bound, ∃ row, cert[i]? = some row ∧
        Same row (frontier [start] (gs.take i)) ∧ Safe row := by
  simp only [verify,Bool.and_eq_true,decide_eq_true_eq] at h
  obtain ⟨hlen,readback⟩ := checked_rows h.2
  have hi : (gs.take bound).length = bound := by
    rw [List.length_take,Nat.min_eq_left h.1]
  refine ⟨h.1,by simpa only [hi] using hlen,fun i hi' => ?_⟩
  obtain ⟨r,hr,he,hs⟩ := readback i (by rwa [hi])
  rw [List.take_take,Nat.min_eq_left hi'] at he
  exact ⟨r,hr,he,hs⟩

def NoMissing [DecidableEq ν] (start : State α)
    (gs : List (Layer α ν)) (bound : Nat) : Prop :=
  ∀ word : List ν, word.length ≤ bound → ¬ Missing start gs word

theorem noMissing_iff [DecidableEq α] [DecidableEq ν]
    {start : State α} {gs : List (Layer α ν)} {bound : Nat} :
    NoMissing start gs bound ↔ ∀ i ≤ bound, Safe (frontier [start] (gs.take i)) := by
  constructor
  · intro h i hi s hs
    obtain ⟨a,ha,w,hw⟩ := frontier_iff.mp hs
    have ha' : a = start := by simpa using ha
    subst a
    have hd := drive_length hw
    have hLen : w.length ≤ i := hd.symm ▸ List.length_take_le _ _
    have hTake : gs.take w.length = gs.take i := by
      calc
        gs.take w.length = (gs.take i).take w.length := by
          rw [List.take_take,Nat.min_eq_left hLen]
        _ = gs.take i := by rw [← hd,List.take_length]
    cases hb : bad s
    · rfl
    · exact (h w (Nat.le_trans hLen hi) ⟨s,by rwa [hTake],hb⟩).elim
  · rintro h w hw ⟨s,hd,hb⟩
    have hm : s ∈ frontier [start] (gs.take w.length) :=
      frontier_iff.mpr ⟨start,List.mem_cons_self,w,hd⟩
    rw [h w.length hw s hm] at hb
    contradiction

theorem verify_sound [DecidableEq α] [DecidableEq ν] {start : State α}
    {gs : List (Layer α ν)} {bound : Nat} {cert : Certificate α}
    (h : verify start gs bound cert = true) : NoMissing start gs bound := by
  apply noMissing_iff.mpr
  intro i hi s hs
  obtain ⟨row,_,hSame,hSafe⟩ := (exact_readback h).2.2 i hi
  exact hSafe s ((hSame s).mpr hs)

private def buildRows [DecidableEq α] [DecidableEq ν] (front : Pool α) :
    List (Layer α ν) → Certificate α
  | [] => [front]
  | g::gs => front :: buildRows (next g front) gs

def build [DecidableEq α] [DecidableEq ν] (start : State α)
    (gs : List (Layer α ν)) (bound : Nat) : Certificate α :=
  buildRows [start] (gs.take bound)

private theorem build_checked [DecidableEq α] [DecidableEq ν]
    (front : Pool α) (gs : List (Layer α ν))
    (h : ∀ i ≤ gs.length, Safe (frontier front (gs.take i))) :
    checkRows front gs (buildRows front gs) = true := by
  induction gs generalizing front with
  | nil => exact row_iff.mpr ⟨fun _ => Iff.rfl,h 0 (Nat.zero_le _)⟩
  | cons g gs ih =>
    change (checkRow front front && checkRows (next g front) gs (buildRows (next g front) gs)) = true
    rw [Bool.and_eq_true]
    exact ⟨row_iff.mpr ⟨fun _ => Iff.rfl,h 0 (Nat.zero_le _)⟩,
      ih (next g front) (fun i hi => h (i+1) (Nat.succ_le_succ hi))⟩

/-- The canonical certificate is accepted exactly when no missing word
exists in the requested in-range prefix. -/
theorem build_iff [DecidableEq α] [DecidableEq ν] {start : State α}
    {gs : List (Layer α ν)} {bound : Nat} (hbound : bound ≤ gs.length) :
    verify start gs bound (build start gs bound) = true ↔ NoMissing start gs bound := by
  constructor
  · exact verify_sound
  · intro h
    unfold verify build
    rw [Bool.and_eq_true]
    refine ⟨decide_eq_true_eq.mpr hbound,build_checked _ _ ?_⟩
    intro i hi
    rw [List.length_take,Nat.min_eq_left hbound] at hi
    rw [List.take_take,Nat.min_eq_left hi]
    exact noMissing_iff.mp h i hi

theorem certificate_exists_iff [DecidableEq α] [DecidableEq ν] {start : State α}
    {gs : List (Layer α ν)} {bound : Nat} :
    (∃ cert, verify start gs bound cert = true) ↔
      bound ≤ gs.length ∧ NoMissing start gs bound := by
  constructor
  · rintro ⟨_,h⟩
    exact ⟨(exact_readback h).1,verify_sound h⟩
  · rintro ⟨h,hs⟩
    exact ⟨build start gs bound,(build_iff h).mpr hs⟩

/-- A verified closure proves that any valid driven word with a reference
path has a target path. The conclusion supplies existence, not a chosen
predecessor history. -/
theorem verified_language_inclusion [DecidableEq α] [DecidableEq ν]
    {start finish : State α} {gs : List (Layer α ν)} {bound : Nat} {cert : Certificate α}
    {word : List ν} (h : verify start gs bound cert = true) (hlen : word.length ≤ bound)
    (hd : drive start (gs.take word.length) word = some finish)
    (href : ∃ a ∈ start.1, ∃ b, Path a ((gs.take word.length).map Layer.ref) word b) :
    ∃ a ∈ start.2, ∃ b, Path a ((gs.take word.length).map Layer.target) word b := by
  apply Classical.byContradiction
  intro hNo
  have hb := (bad_is_concrete hd).mpr ⟨href,hNo⟩
  exact verify_sound h word hlen ⟨finish,hd,hb⟩

theorem verified_seek_none [DecidableEq α] [DecidableEq ν] {start : State α}
    {gs : List (Layer α ν)} {bound : Nat} {cert : Certificate α}
    (h : verify start gs bound cert = true) : seek start (gs.take bound) = none := by
  cases hx : seek start (gs.take bound) with
  | none => rfl
  | some w =>
    obtain ⟨finish,hd,hb⟩ := (seek_sound hx).1
    have hw : w.length ≤ (gs.take bound).length := by
      rw [← drive_length hd,List.length_take]
      exact Nat.min_le_right _ _
    have hn := Nat.le_trans hw (List.length_take_le _ _)
    rw [List.take_take,Nat.min_eq_left hn] at hd
    exact (verify_sound h w hn ⟨finish,hd,hb⟩).elim

end ObservationClosure

#print axioms ObservationClosure.row_iff
#print axioms ObservationClosure.exact_readback
#print axioms ObservationClosure.noMissing_iff
#print axioms ObservationClosure.verify_sound
#print axioms ObservationClosure.build_iff
#print axioms ObservationClosure.certificate_exists_iff
#print axioms ObservationClosure.verified_language_inclusion
#print axioms ObservationClosure.verified_seek_none
