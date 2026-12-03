import Std

namespace ObservationPowerset

variable {α ν : Type}

structure Side (α ν : Type) where
  rows : List α
  observe : α → ν
  edge : α → α → Bool

structure Layer (α ν : Type) where
  alphabet : List ν
  ref : Side α ν
  target : Side α ν

def post [DecidableEq ν] (g : Side α ν) (front : List α) (letter : ν) : List α :=
  g.rows.filter fun b => decide (g.observe b = letter) && front.any (g.edge · b)

theorem post_iff [DecidableEq ν] {g : Side α ν} {front : List α} {letter : ν} {b : α} :
    b ∈ post g front letter ↔
      b ∈ g.rows ∧ g.observe b = letter ∧ ∃ a ∈ front, g.edge a b = true := by
  simp [post,List.any_eq_true,Bool.and_eq_true]

inductive Path : α → List (Side α ν) → List ν → α → Prop where
  | stop : Path a [] [] a
  | next : b ∈ g.rows → g.observe b = letter → g.edge a b = true →
      Path b gs word c → Path a (g::gs) (letter::word) c

def follow [DecidableEq ν] (front : List α) : List (Side α ν) → List ν → List α
  | [], [] => front
  | g::gs, a::as => follow (post g front a) gs as
  | _, _ => []

theorem follow_iff [DecidableEq ν] {front : List α} {gs : List (Side α ν)}
    {word : List ν} {v : α} :
    v ∈ follow front gs word ↔ ∃ a ∈ front, Path a gs word v := by
  induction gs generalizing front word with
  | nil =>
    cases word with
    | nil =>
      constructor
      · intro h
        exact ⟨v,h,.stop⟩
      · rintro ⟨a,ha,hh⟩
        cases hh
        exact ha
    | cons a as =>
      constructor
      · intro h
        exact (List.not_mem_nil h).elim
      · rintro ⟨a,_,hh⟩
        cases hh
  | cons g gs ih =>
    cases word with
    | nil =>
      constructor
      · intro h
        exact (List.not_mem_nil h).elim
      · rintro ⟨a,_,hh⟩
        cases hh
    | cons a as =>
      rw [follow,ih]
      constructor
      · rintro ⟨b,hb,hp⟩
        obtain ⟨hrow,hread,c,hc,he⟩ := post_iff.mp hb
        exact ⟨c,hc,.next hrow hread he hp⟩
      · rintro ⟨c,hc,hp⟩
        cases hp with
        | next hrow hread he rest =>
          exact ⟨_,post_iff.mpr ⟨hrow,hread,c,hc,he⟩,rest⟩

abbrev State (α : Type) := List α × List α

def move [DecidableEq ν] (g : Layer α ν) (curr : State α) (letter : ν) : State α :=
  (post g.ref curr.1 letter,post g.target curr.2 letter)

def drive [DecidableEq ν] (start : State α) :
    List (Layer α ν) → List ν → Option (State α)
  | [], [] => some start
  | g::gs, a::as => if a ∈ g.alphabet then drive (move g start a) gs as else none
  | _, _ => none

theorem drive_length [DecidableEq ν] {start endState : State α}
    {gs : List (Layer α ν)} {word : List ν}
    (h : drive start gs word = some endState) : gs.length = word.length := by
  induction gs generalizing start word with
  | nil => cases word <;> simp_all [drive]
  | cons g gs ih =>
    cases word with
    | nil => simp [drive] at h
    | cons a as =>
      by_cases ha : a ∈ g.alphabet
      · simp only [drive,if_pos ha] at h
        simp [ih h]
      · simp [drive,ha] at h

theorem drive_readback [DecidableEq ν] {start finish : State α}
    {gs : List (Layer α ν)} {word : List ν} (h : drive start gs word = some finish) :
    finish.1 = follow start.1 (gs.map Layer.ref) word ∧
    finish.2 = follow start.2 (gs.map Layer.target) word := by
  induction gs generalizing start word with
  | nil =>
    cases word with
    | nil => simp [drive] at h; simp [← h,follow]
    | cons a as => simp [drive] at h
  | cons g gs ih =>
    cases word with
    | nil => simp [drive] at h
    | cons a as =>
      by_cases ha : a ∈ g.alphabet
      · simp only [drive,if_pos ha] at h
        simpa only [List.map_cons,follow,move] using ih h
      · simp [drive,ha] at h

def bad (p : State α) : Bool := !p.1.isEmpty && p.2.isEmpty

theorem bad_is_concrete [DecidableEq ν] {start finish : State α}
    {gs : List (Layer α ν)} {word : List ν} (h : drive start gs word = some finish) :
    bad finish = true ↔
      (∃ a ∈ start.1, ∃ b, Path a (gs.map Layer.ref) word b) ∧
      ¬ (∃ a ∈ start.2, ∃ b, Path a (gs.map Layer.target) word b) := by
  have found (start : List α) (sides : List (Side α ν)) :
      (follow start sides word).isEmpty = false ↔ ∃ a ∈ start, ∃ b, Path a sides word b := by
    constructor
    · intro hh
      match hg : follow start sides word with
      | [] => simp [hg] at hh
      | c::cs =>
        have hm : c ∈ follow start sides word := by simp [hg]
        obtain ⟨a,ha,hr⟩ := follow_iff.mp hm
        exact ⟨a,ha,c,hr⟩
    · rintro ⟨a,ha,b,hp⟩
      have hm := follow_iff.mpr ⟨a,ha,hp⟩
      match he : follow start sides word with
      | [] => simp [he] at hm
      | _::_ => rfl
  obtain ⟨hr,ht⟩ := drive_readback h
  unfold bad
  rw [hr,ht,Bool.and_eq_true,Bool.not_eq_true',found]
  have h' := found start.2 (gs.map Layer.target)
  cases hh : (follow start.2 (gs.map Layer.target) word).isEmpty <;> simp_all

private def uniq [DecidableEq α] : List α → List α
  | [] => []
  | a::as => if a ∈ as then uniq as else a::uniq as

private theorem mem_uniq [DecidableEq α] {x : α} {xs : List α} :
    x ∈ uniq xs ↔ x ∈ xs := by
  induction xs with
  | nil => rfl
  | cons a as ih =>
    by_cases h : a ∈ as
    · simp [uniq,h,ih]; grind
    · simp [uniq,h,ih]

def next [DecidableEq α] [DecidableEq ν] (g : Layer α ν) (pool : List (State α)) :
    List (State α) :=
  uniq (pool.flatMap fun s => g.alphabet.map (move g s))

theorem next_iff [DecidableEq α] [DecidableEq ν] {g : Layer α ν}
    {pool : List (State α)} {s : State α} :
    s ∈ next g pool ↔ ∃ p ∈ pool, ∃ a ∈ g.alphabet, move g p a = s := by
  simp [next,mem_uniq,List.mem_flatMap,List.mem_map]

def frontier [DecidableEq α] [DecidableEq ν] (pool : List (State α))
    (gs : List (Layer α ν)) : List (State α) :=
  gs.foldl (fun p g => next g p) pool

theorem frontier_iff [DecidableEq α] [DecidableEq ν] {pool : List (State α)}
    {gs : List (Layer α ν)} {s : State α} :
    s ∈ frontier pool gs ↔ ∃ p ∈ pool, ∃ word, drive p gs word = some s := by
  induction gs generalizing pool with
  | nil =>
    constructor
    · intro hs
      exact ⟨s,hs,[],rfl⟩
    · rintro ⟨p,hp,word,h⟩
      cases word with
      | nil => simp [drive] at h; simpa [h,frontier] using hp
      | cons a as => simp [drive] at h
  | cons g gs ih =>
    change s ∈ frontier (next g pool) gs ↔ _
    rw [ih]
    constructor
    · rintro ⟨p,hp,word,h⟩
      obtain ⟨q,hq,a,ha,he⟩ := next_iff.mp hp
      exact ⟨q,hq,a::word,by simp [drive,ha,he,h]⟩
    · rintro ⟨p,hp,word,h⟩
      cases word with
      | nil => simp [drive] at h
      | cons a as =>
        by_cases ha : a ∈ g.alphabet
        · exact ⟨move g p a,next_iff.mpr ⟨p,hp,a,ha,rfl⟩,as,by simpa [drive,ha] using h⟩
        · simp [drive,ha] at h

private def safeBefore [DecidableEq α] [DecidableEq ν] (pool : List (State α)) :
    List (Layer α ν) → Nat → Bool
  | _, 0 => true
  | [], _+1 => pool.all fun s => !bad s
  | g::gs, n+1 => (pool.all fun s => !bad s) && safeBefore (next g pool) gs n

private theorem safeBefore_iff [DecidableEq α] [DecidableEq ν] (pool : List (State α))
    (gs : List (Layer α ν)) (bound : Nat) :
    safeBefore pool gs bound = true ↔
      ∀ i < bound, ∀ s ∈ frontier pool (gs.take i), bad s = false := by
  induction bound generalizing gs pool with
  | zero => simp [safeBefore]
  | succ n ih =>
    cases gs with
    | nil =>
      simp only [safeBefore,List.all_eq_true,Bool.not_eq_true',List.take_nil,frontier,List.foldl_nil]
      constructor
      · exact fun h _ _ => h
      · exact fun h => h 0 (Nat.zero_lt_succ _)
    | cons g gs =>
      simp only [safeBefore,Bool.and_eq_true,List.all_eq_true,Bool.not_eq_true',ih]
      constructor
      · rintro ⟨h0,ht⟩ i hi
        cases i with
        | zero => exact h0
        | succ i => exact ht i (Nat.lt_of_succ_lt_succ hi)
      · intro h
        exact ⟨h 0 (Nat.zero_lt_succ _),fun i hi => h (i+1) (Nat.succ_lt_succ hi)⟩

/-- A missing word must be admitted by the reference but have no target path. -/
def Missing [DecidableEq ν] (start : State α) (gs : List (Layer α ν)) (word : List ν) : Prop :=
  ∃ s, drive start (gs.take word.length) word = some s ∧ bad s = true

/-- The certificate contains only a word. Its verifier deduplicates pairs
of reachable subsets at each earlier depth, without storing paths. -/
def check [DecidableEq α] [DecidableEq ν] (start : State α)
    (gs : List (Layer α ν)) (word : List ν) : Bool :=
  (drive start (gs.take word.length) word).any bad &&
    safeBefore [start] gs word.length

theorem check_iff [DecidableEq α] [DecidableEq ν] {start : State α}
    {gs : List (Layer α ν)} {word : List ν} :
    check start gs word = true ↔
      Missing start gs word ∧ ∀ w, w.length < word.length → ¬ Missing start gs w := by
  have exactHit : (drive start (gs.take word.length) word).any bad = true ↔ Missing start gs word := by
    unfold Missing
    cases hx : drive start (gs.take word.length) word <;> simp
  unfold check
  rw [Bool.and_eq_true, exactHit, safeBefore_iff]
  refine and_congr_right fun _ => ?_
  constructor
  · rintro h w hw ⟨s,hs,hb⟩
    have hm : s ∈ frontier [start] (gs.take w.length) :=
      frontier_iff.mpr ⟨start,List.mem_cons_self,w,hs⟩
    rw [h w.length hw s hm] at hb
    contradiction
  · intro h i hi s hs
    obtain ⟨p,hp,w,hw⟩ := frontier_iff.mp hs
    have hEq : p = start := by simpa using hp
    subst p
    have hw' := drive_length hw
    have hLen : w.length ≤ i := hw'.symm ▸ List.length_take_le _ _
    have hTake : gs.take w.length = gs.take i := by
      calc
        gs.take w.length = (gs.take i).take w.length := by
          rw [List.take_take,Nat.min_eq_left hLen]
        _ = gs.take i := by rw [← hw',List.take_length]
    cases hbad : bad s
    · rfl
    · exact (h w (Nat.lt_of_le_of_lt hLen hi) ⟨s,by rwa [hTake],hbad⟩).elim

private def prune [DecidableEq α] : List (State α × List ν) → List (State α × List ν)
  | [] => []
  | p::ps =>
      if ps.any (fun q => decide (q.1 = p.1)) then prune ps else p::prune ps

private def scan [DecidableEq α] [DecidableEq ν] (live : List (State α × List ν)) :
    List (Layer α ν) → Option (List ν)
  | [] => (live.find? (fun p => bad p.1)).map (fun p => p.2.reverse)
  | g::gs =>
    match live.find? (fun p => bad p.1) with
    | some p => some p.2.reverse
    | none => scan (prune (live.flatMap fun p =>
        g.alphabet.map fun a => (move g p.1 a,a::p.2))) gs

/-- Keep one observation word per subset pair. The emitted certificate
is checked independently of the producer's search order. -/
def seek [DecidableEq α] [DecidableEq ν] (start : State α)
    (gs : List (Layer α ν)) : Option (List ν) :=
  (scan [(start,[])] gs).filter (check start gs)

theorem seek_sound [DecidableEq α] [DecidableEq ν] {start : State α}
    {gs : List (Layer α ν)} {word : List ν} (h : seek start gs = some word) :
    Missing start gs word ∧ ∀ w, w.length < word.length → ¬ Missing start gs w := by
  apply check_iff.mp
  unfold seek at h
  cases hh : scan [(start,[])] gs with
  | none => simp [hh] at h
  | some w =>
    simp [hh] at h
    exact h.2

end ObservationPowerset

#print axioms ObservationPowerset.post_iff
#print axioms ObservationPowerset.follow_iff
#print axioms ObservationPowerset.drive_length
#print axioms ObservationPowerset.drive_readback
#print axioms ObservationPowerset.bad_is_concrete
#print axioms ObservationPowerset.next_iff
#print axioms ObservationPowerset.frontier_iff
#print axioms ObservationPowerset.check_iff
#print axioms ObservationPowerset.seek_sound
