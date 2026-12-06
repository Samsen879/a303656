import ObservationPowerset

namespace StationaryObserver

open ObservationPowerset

variable {α ν : Type}

abbrev Pool (α : Type) := List (State α)

def run [DecidableEq ν] (g : Layer α ν) (start : State α) (word : List ν) :
    Option (State α) :=
  drive start (List.replicate word.length g) word

@[simp] theorem run_nil [DecidableEq ν] (g : Layer α ν) (start : State α) :
    run g start [] = some start := rfl

theorem run_cons [DecidableEq ν] (g : Layer α ν) (start : State α) (a : ν) (w : List ν) :
    run g start (a::w) =
      if a ∈ g.alphabet then run g (move g start a) w else none := by
  simp only [run,List.length_cons,List.replicate_succ,drive]

theorem run_append [DecidableEq ν] (g : Layer α ν) (start : State α) (w v : List ν) :
    run g start (w++v) = (run g start w).bind (fun s => run g s v) := by
  induction w generalizing start with
  | nil => rfl
  | cons a w ih =>
    rw [List.cons_append,run_cons,run_cons]
    by_cases ha : a ∈ g.alphabet
    · simpa only [if_pos ha] using ih (move g start a)
    · simp [ha]

/-- A post-fixed finite pool covers the start, contains no bad pair and
is closed under every allowed letter of the same stationary layer. -/
def check [DecidableEq α] [DecidableEq ν] (g : Layer α ν) (start : State α)
    (pool : Pool α) : Bool :=
  decide (start ∈ pool) &&
    pool.all (fun s => !bad s && g.alphabet.all (fun a => decide (move g s a ∈ pool)))

theorem check_iff [DecidableEq α] [DecidableEq ν] {g : Layer α ν} {start : State α}
    {pool : Pool α} :
    check g start pool = true ↔
      start ∈ pool ∧ ∀ s ∈ pool, bad s = false ∧ ∀ a ∈ g.alphabet, move g s a ∈ pool := by
  simp only [check,Bool.and_eq_true,List.all_eq_true,decide_eq_true_eq,Bool.not_eq_true']

theorem run_in_pool [DecidableEq ν] {g : Layer α ν} {pool : Pool α}
    (closed : ∀ s ∈ pool, ∀ a ∈ g.alphabet, move g s a ∈ pool)
    {start finish : State α} {word : List ν}
    (hs : start ∈ pool) (hr : run g start word = some finish) :
    finish ∈ pool := by
  induction word generalizing start with
  | nil =>
    simp only [run_nil,Option.some.injEq] at hr
    exact hr ▸ hs
  | cons a w ih =>
    by_cases ha : a ∈ g.alphabet
    · rw [run_cons,if_pos ha] at hr
      exact ih (closed start hs a ha) hr
    · rw [run_cons,if_neg ha] at hr
      cases hr

theorem verified_run [DecidableEq α] [DecidableEq ν] {g : Layer α ν}
    {start finish : State α} {pool : Pool α} {word : List ν}
    (h : check g start pool = true) (hr : run g start word = some finish) :
    finish ∈ pool ∧ bad finish = false := by
  obtain ⟨hStart,hRest⟩ := check_iff.mp h
  have hm := run_in_pool (fun s hs => (hRest s hs).2) hStart hr
  exact ⟨hm,(hRest finish hm).1⟩

/-- Any finite length is admitted by the inclusion claim. The alphabet
guard is supplied by the successful run. -/
theorem language_inclusion [DecidableEq α] [DecidableEq ν] {g : Layer α ν}
    {start finish : State α} {pool : Pool α} {word : List ν}
    (h : check g start pool = true) (hr : run g start word = some finish)
    (href : ∃ a ∈ start.1, ∃ b, Path a (List.replicate word.length g.ref) word b) :
    ∃ a ∈ start.2, ∃ b, Path a (List.replicate word.length g.target) word b := by
  apply Classical.byContradiction
  intro hNo
  have hb : bad finish = true := (bad_is_concrete hr).mpr
    (by simpa only [List.map_replicate] using And.intro href hNo)
  rw [(verified_run h hr).2] at hb
  contradiction

private def grow [DecidableEq α] [DecidableEq ν] (g : Layer α ν) (pool : Pool α) :
    Pool α :=
  pool ++ (next g pool).filter (fun s => decide (s ∉ pool))

/-- A bounded producer. A fuel limit never licenses a positive result;
the final pool must pass the independent post-fixed check. -/
def discover [DecidableEq α] [DecidableEq ν] (g : Layer α ν) (start : State α) :
    Nat → Pool α
  | 0 => [start]
  | n+1 => grow g (discover g start n)

theorem discovered_reachable [DecidableEq α] [DecidableEq ν] {g : Layer α ν}
    {start state : State α} {n : Nat} (hs : state ∈ discover g start n) :
    ∃ word, word.length ≤ n ∧ run g start word = some state := by
  induction n generalizing state with
  | zero =>
    have he : state = start := by simpa [discover] using hs
    exact ⟨[],by simp,by simp [he]⟩
  | succ n ih =>
    simp only [discover,grow,List.mem_append,List.mem_filter] at hs
    rcases hs with h | ⟨h,_⟩
    · obtain ⟨w,hw,hr⟩ := ih h
      exact ⟨w,Nat.le_trans hw (Nat.le_succ _),hr⟩
    · obtain ⟨p,hp,a,ha,rfl⟩ := next_iff.mp h
      obtain ⟨w,hw,hr⟩ := ih hp
      refine ⟨w++[a],by simpa using Nat.succ_le_succ hw,?_⟩
      rw [run_append,hr]
      simp [run_cons,ha]

theorem accepted_discovery_exact [DecidableEq α] [DecidableEq ν] {g : Layer α ν}
    {start state : State α} {n : Nat} (h : check g start (discover g start n) = true) :
    state ∈ discover g start n ↔ ∃ word, run g start word = some state := by
  constructor
  · intro hs
    obtain ⟨w,_,hw⟩ := discovered_reachable hs
    exact ⟨w,hw⟩
  · rintro ⟨w,hw⟩
    exact (verified_run h hw).1

/-- A separate on-demand traversal returns one path. The certificate
itself keeps neither paths nor predecessor pointers. -/
def recover [DecidableEq ν] (g : Side α ν) (front : List α) : List ν → Option (List α)
  | [] => front.head?.map List.singleton
  | a::w => front.findSome? fun b => (recover g (post g [b] a) w).map (List.cons b)

def Realizes [DecidableEq ν] (g : Side α ν) (front : List α) :
    List ν → List α → Prop
  | [], [a] => a ∈ front
  | b::w, a::path => a ∈ front ∧ Realizes g (post g [a] b) w path
  | _, _ => False

theorem recover_sound [DecidableEq ν] {g : Side α ν} {front : List α} {word : List ν}
    {path : List α} (h : recover g front word = some path) : Realizes g front word path := by
  induction word generalizing front path with
  | nil =>
    cases front with
    | nil => cases h
    | cons a as =>
      have hp : [a] = path := Option.some.inj h
      subst path
      exact List.mem_cons_self
  | cons a w ih =>
    obtain ⟨b,hb,hp⟩ := List.exists_of_findSome?_eq_some h
    cases hh : recover g (post g [b] a) w with
    | none => simp [hh] at hp
    | some ps =>
      simp only [hh,Option.map_some,Option.some.injEq] at hp
      subst path
      exact ⟨hb,ih hh⟩

theorem recover_complete [DecidableEq ν] {g : Side α ν} {front : List α}
    {word : List ν} {a b : α} (ha : a ∈ front)
    (h : Path a (List.replicate word.length g) word b) :
    ∃ path, recover g front word = some path := by
  induction word generalizing front a b with
  | nil =>
    cases front with
    | nil => exact (List.not_mem_nil ha).elim
    | cons c cs => exact ⟨[c],rfl⟩
  | cons letter word ih =>
    cases h with
    | next hrow hobs hedge hp =>
      have hm := (post_iff (front := [a])).mpr ⟨hrow,hobs,a,List.mem_cons_self,hedge⟩
      obtain ⟨path,hpath⟩ := ih hm hp
      cases hr : recover g front (letter::word) with
      | some ps => exact ⟨ps,rfl⟩
      | none =>
        change front.findSome? (fun b => (recover g (post g [b] letter) word).map (List.cons b)) =
          none at hr
        have bad := List.findSome?_eq_none_iff.mp hr a ha
        rw [hpath] at bad
        cases bad

theorem included_word_recoverable [DecidableEq α] [DecidableEq ν]
    {g : Layer α ν} {start finish : State α} {pool : Pool α} {word : List ν}
    (h : check g start pool = true) (hr : run g start word = some finish)
    (href : ∃ a ∈ start.1, ∃ b, Path a (List.replicate word.length g.ref) word b) :
    ∃ path, recover g.target start.2 word = some path ∧ Realizes g.target start.2 word path := by
  obtain ⟨a,ha,b,hb⟩ := language_inclusion h hr href
  obtain ⟨path,hPath⟩ := recover_complete ha hb
  exact ⟨path,hPath,recover_sound hPath⟩

end StationaryObserver

#print axioms StationaryObserver.run_append
#print axioms StationaryObserver.check_iff
#print axioms StationaryObserver.run_in_pool
#print axioms StationaryObserver.verified_run
#print axioms StationaryObserver.language_inclusion
#print axioms StationaryObserver.discovered_reachable
#print axioms StationaryObserver.accepted_discovery_exact
#print axioms StationaryObserver.recover_sound
#print axioms StationaryObserver.recover_complete
#print axioms StationaryObserver.included_word_recoverable
