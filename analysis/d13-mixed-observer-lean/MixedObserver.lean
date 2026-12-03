import ObservationClosure
import StationaryObserver

namespace MixedObserver

open ObservationPowerset

variable {α ν : Type}

/-- One post-fixed pool serves every state at the seam. Checking the first
entry checks closure and safety once. The other entries need membership. -/
def seam [DecidableEq α] [DecidableEq ν] (tail : Layer α ν)
    (pool : StationaryObserver.Pool α) : List (State α) → Bool
  | [] => true
  | p::ps => StationaryObserver.check tail p pool && ps.all (fun s => decide (s ∈ pool))

theorem seam_iff [DecidableEq α] [DecidableEq ν] {tail : Layer α ν}
    {pool : StationaryObserver.Pool α} {front : List (State α)} :
    seam tail pool front = true ↔ ∀ s ∈ front, StationaryObserver.check tail s pool = true := by
  cases front with
  | nil => simp [seam]
  | cons p ps =>
    simp only [seam,Bool.and_eq_true,List.all_eq_true,decide_eq_true_eq,List.mem_cons]
    constructor
    · rintro ⟨hp,hs⟩ s (rfl | hm)
      · exact hp
      · exact StationaryObserver.check_iff.mpr ⟨hs s hm,(StationaryObserver.check_iff.mp hp).2⟩
    · intro h
      exact ⟨h p (Or.inl rfl),fun s hm => (StationaryObserver.check_iff.mp (h s (Or.inr hm))).1⟩

/-- Check the finite trace of exact frontiers, then verify that every
reachable entry to the stationary tail is covered. -/
def verify [DecidableEq α] [DecidableEq ν] (start : State α) (pre : List (Layer α ν))
    (tail : Layer α ν) (rows : ObservationClosure.Certificate α)
    (pool : StationaryObserver.Pool α) : Bool :=
  ObservationClosure.verify start pre pre.length rows &&
    (rows[pre.length]?).any (seam tail pool)

theorem boundary_checked [DecidableEq α] [DecidableEq ν]
    {start finish : State α} {pre : List (Layer α ν)} {tail : Layer α ν}
    {rows : ObservationClosure.Certificate α} {pool : StationaryObserver.Pool α} {word : List ν}
    (h : verify start pre tail rows pool = true) (hd : drive start pre word = some finish) :
    StationaryObserver.check tail finish pool = true := by
  simp only [verify,Bool.and_eq_true] at h
  obtain ⟨r,hr,hExact,_⟩ :=
    (ObservationClosure.exact_readback h.1).2.2 pre.length (Nat.le_refl _)
  rw [hr] at h
  have hs : seam tail pool r = true := h.2
  apply seam_iff.mp hs
  apply (hExact finish).mpr
  rw [List.take_length]
  exact frontier_iff.mpr ⟨start,List.mem_cons_self,word,hd⟩

/-- Concatenation at an exact phase boundary. -/
theorem drive_append [DecidableEq ν] (start : State α) {pre : List (Layer α ν)}
    {w : List ν} (hlen : w.length = pre.length) (rest : List (Layer α ν)) (v : List ν) :
    drive start (pre++rest) (w++v) = (drive start pre w).bind (fun p => drive p rest v) := by
  induction pre generalizing start w with
  | nil =>
    have hw : w = [] := List.length_eq_zero_iff.mp hlen
    subst w
    rfl
  | cons g gs ih =>
    cases w with
    | nil => simp at hlen
    | cons a as =>
      have hl : as.length = gs.length := Nat.succ.inj hlen
      by_cases ha : a ∈ g.alphabet
      · simpa only [List.cons_append,drive,if_pos ha] using ih (move g start a) hl
      · simp [drive,ha]

/-- Read the finite schedule once, then stay at the specified tail layer. -/
def schedule (pre : List (Layer α ν)) (tail : Layer α ν) (n : Nat) : List (Layer α ν) :=
  pre.take n ++ List.replicate (n-pre.length) tail

theorem verified_mixed_run [DecidableEq α] [DecidableEq ν]
    {start finish : State α} {pre : List (Layer α ν)} {tail : Layer α ν}
    {rows : ObservationClosure.Certificate α} {pool : StationaryObserver.Pool α} {word : List ν}
    (h : verify start pre tail rows pool = true)
    (hr : drive start (schedule pre tail word.length) word = some finish) :
    bad finish = false := by
  by_cases hs : word.length ≤ pre.length
  · have hf : ObservationClosure.verify start pre pre.length rows = true :=
      (by simpa only [verify,Bool.and_eq_true] using h : _ ∧ _).1
    have hn := ObservationClosure.verify_sound hf word hs
    cases hb : bad finish
    · rfl
    · apply (hn ⟨finish,?_ ,hb⟩).elim
      simpa [schedule,Nat.sub_eq_zero_of_le hs] using hr
  · have hn : pre.length ≤ word.length := by omega
    let w := word.take pre.length
    let v := word.drop pre.length
    have hw : w.length = pre.length := by simp [w,List.length_take,Nat.min_eq_left hn]
    have hv : v.length = word.length-pre.length := by simp [v]
    have hword : w++v = word := List.take_append_drop _ _
    have hh : drive start (pre++List.replicate v.length tail) (w++v) = some finish := by
      rw [hv,hword]
      simpa [schedule,List.take_of_length_le hn] using hr
    rw [drive_append start hw] at hh
    cases hpre : drive start pre w with
    | none => simp [hpre] at hh
    | some p =>
      have ht : StationaryObserver.run tail p v = some finish := by
        simpa [hpre,StationaryObserver.run] using hh
      exact (StationaryObserver.verified_run (boundary_checked h hpre) ht).2

theorem language_inclusion [DecidableEq α] [DecidableEq ν]
    {start finish : State α} {pre : List (Layer α ν)} {tail : Layer α ν}
    {rows : ObservationClosure.Certificate α} {pool : StationaryObserver.Pool α} {word : List ν}
    (h : verify start pre tail rows pool = true)
    (hr : drive start (schedule pre tail word.length) word = some finish)
    (href : ∃ a ∈ start.1, ∃ b, Path a ((schedule pre tail word.length).map Layer.ref) word b) :
    ∃ a ∈ start.2, ∃ b, Path a ((schedule pre tail word.length).map Layer.target) word b := by
  apply Classical.byContradiction
  intro hNo
  have hb := (bad_is_concrete hr).mpr ⟨href,hNo⟩
  rw [verified_mixed_run h hr] at hb
  contradiction

end MixedObserver

#print axioms MixedObserver.seam_iff
#print axioms MixedObserver.boundary_checked
#print axioms MixedObserver.drive_append
#print axioms MixedObserver.verified_mixed_run
#print axioms MixedObserver.language_inclusion
