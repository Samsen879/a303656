import Std

namespace SyncResidues

/-- Read a deterministic orbit after exactly n steps. -/
def walk (step : α → α) : Nat → α → α
  | 0, x => x
  | n+1, x => walk step n (step x)

theorem walk_add (step : α → α) (x : α) (a b : Nat) :
    walk step (a+b) x = walk step b (walk step a x) := by
  induction a generalizing x with
  | zero => simp [walk]
  | succ a ih => simpa only [Nat.succ_add, walk] using ih (step x)

theorem period_mod (step : α → α) (x : α) {p : Nat}
    (ret : walk step p x = x) (n : Nat) :
    walk step n x = walk step (n%p) x := by
  have returns (q : Nat) : walk step (p*q) x = x := by
    induction q with
    | zero => simp [walk]
    | succ q ih => rw [Nat.mul_succ, walk_add, ih, ret]
  calc
    _ = walk step (n % p + p*(n/p)) x := congrArg (fun t => walk step t x) (Nat.mod_add_div n p).symm
    _ = _ := by
      rw [Nat.add_comm, walk_add, returns]

structure Row where
  a : Nat
  b : Nat
  j : Nat
  deriving DecidableEq, Repr

def Positive (m : Row) : Prop := 0 < m.a ∧ 0 < m.b ∧ 0 < m.j

def Divides (m n : Row) : Prop := m.a ∣ n.a ∧ m.b ∣ n.b ∧ m.j ∣ n.j

def canon (m x : Row) : Row := ⟨x.a % m.a, x.b % m.b, x.j % m.j⟩

def join (m n : Row) : Row := ⟨m.a.lcm n.a, m.b.lcm n.b, m.j.lcm n.j⟩

theorem canon_canon {small large : Row} (h : Divides small large) (x : Row) :
    canon small (canon large x) = canon small x := by
  simp only [canon, Nat.mod_mod_of_dvd _ h.1, Nat.mod_mod_of_dvd _ h.2.1,
    Nat.mod_mod_of_dvd _ h.2.2]

def axis (m n r : Nat) : List Nat :=
  if r < m then (List.range (n/m)).map (fun q => r + m*q) else []

theorem mem_axis {m n r x : Nat} (hm : 0 < m) (hd : m ∣ n) :
    x ∈ axis m n r ↔ x < n ∧ x % m = r := by
  by_cases hr : r < m
  · simp only [axis, if_pos hr, List.mem_map, List.mem_range]
    constructor
    · rintro ⟨q, hq, rfl⟩
      refine ⟨?_, by simpa using Nat.mod_eq_of_lt hr⟩
      have h : m*(q+1) ≤ n := by
        rw [← Nat.mul_div_cancel' hd]
        exact Nat.mul_le_mul_left m hq
      rw [Nat.mul_succ] at h
      omega
    · rintro ⟨hx, hmod⟩
      refine ⟨x/m, ?_, ?_⟩
      · have h : m * (x/m) < m * (n/m) := by
          rw [Nat.mul_div_cancel' hd]
          have h := Nat.mod_add_div x m
          omega
        exact Nat.lt_of_mul_lt_mul_left h
      · simpa only [hmod] using Nat.mod_add_div x m
  · simp [axis, hr]
    intro _ h
    have := Nat.mod_lt x hm
    omega

structure State where
  moduli : Row
  rows : List Row
  deriving DecidableEq, Repr

/-- A stage reads a single common triple, reduced in all three periods. -/
structure Layer where
  periods : Row
  gate : Row → Bool

def liftRows (m n r : Row) : List Row :=
  (axis m.a n.a r.a).flatMap fun a =>
    (axis m.b n.b r.b).flatMap fun b =>
      (axis m.j n.j r.j).map fun j => ⟨a,b,j⟩

theorem mem_liftRows {m n r x : Row} (hm : Positive m) (hd : Divides m n) :
    x ∈ liftRows m n r ↔
      (x.a < n.a ∧ x.b < n.b ∧ x.j < n.j) ∧ canon m x = r := by
  simp only [liftRows, List.mem_flatMap, List.mem_map]
  constructor
  · rintro ⟨a, ha,b,hb,j,hj,hx⟩
    subst x
    obtain ⟨ha, ea⟩ := (mem_axis hm.1 hd.1).mp ha
    obtain ⟨hb, eb⟩ := (mem_axis hm.2.1 hd.2.1).mp hb
    obtain ⟨hj, ej⟩ := (mem_axis hm.2.2 hd.2.2).mp hj
    exact ⟨⟨ha,hb,hj⟩, by cases r; simp_all [canon]⟩
  · rintro ⟨⟨ha,hb,hj⟩, h⟩
    refine ⟨x.a, (mem_axis hm.1 hd.1).mpr ⟨ha, congrArg Row.a h⟩,
      x.b, (mem_axis hm.2.1 hd.2.1).mpr ⟨hb, congrArg Row.b h⟩,
      x.j, (mem_axis hm.2.2 hd.2.2).mpr ⟨hj, congrArg Row.j h⟩, ?_⟩
    cases x
    rfl

def refine (s : State) (l : Layer) : State :=
  let n := join s.moduli l.periods
  ⟨n, (s.rows.flatMap (liftRows s.moduli n)).filter (fun x => l.gate (canon l.periods x))⟩

/-- The list realizes exactly the canonical lifts that pass the shared gate. -/
theorem mem_refine {s : State} {l : Layer} {x : Row} (hm : Positive s.moduli) :
    x ∈ (refine s l).rows ↔
      (x.a < (refine s l).moduli.a ∧ x.b < (refine s l).moduli.b ∧
        x.j < (refine s l).moduli.j) ∧
      canon s.moduli x ∈ s.rows ∧ l.gate (canon l.periods x) = true := by
  let n := join s.moduli l.periods
  have hmn : Divides s.moduli n :=
    ⟨Nat.dvd_lcm_left .., Nat.dvd_lcm_left .., Nat.dvd_lcm_left ..⟩
  change x ∈ (s.rows.flatMap (liftRows s.moduli n)).filter _ ↔ _
  simp only [List.mem_filter, List.mem_flatMap]
  constructor
  · rintro ⟨⟨r, hr, hx⟩, hg⟩
    obtain ⟨bounds, eq⟩ := (mem_liftRows hm hmn).mp hx
    exact ⟨bounds, eq ▸ hr, hg⟩
  · rintro ⟨bounds, hx, hg⟩
    exact ⟨⟨canon s.moduli x, hx, (mem_liftRows hm hmn).mpr ⟨bounds, rfl⟩⟩, hg⟩

def Survives (solution : Row → Prop) (s : State) : Prop :=
  ∀ x, solution x → canon s.moduli x ∈ s.rows

def Valid (solution : Row → Prop) (l : Layer) : Prop :=
  Positive l.periods ∧ ∀ x, solution x → l.gate (canon l.periods x) = true

/-- The residue of the same exact solution occurs at the next stage. -/
theorem refine_preserves {solution : Row → Prop} {s : State} {l : Layer}
    (hm : Positive s.moduli) (hl : Valid solution l) (hs : Survives solution s) :
    Positive (refine s l).moduli ∧ Survives solution (refine s l) := by
  let n := join s.moduli l.periods
  have hn : Positive n := ⟨Nat.lcm_pos hm.1 hl.1.1,
    Nat.lcm_pos hm.2.1 hl.1.2.1, Nat.lcm_pos hm.2.2 hl.1.2.2⟩
  have hmn : Divides s.moduli n :=
    ⟨Nat.dvd_lcm_left .., Nat.dvd_lcm_left .., Nat.dvd_lcm_left ..⟩
  have hln : Divides l.periods n :=
    ⟨Nat.dvd_lcm_right .., Nat.dvd_lcm_right .., Nat.dvd_lcm_right ..⟩
  refine ⟨hn, ?_⟩
  intro x hx
  apply (mem_refine hm).mpr
  refine ⟨⟨Nat.mod_lt _ hn.1, Nat.mod_lt _ hn.2.1, Nat.mod_lt _ hn.2.2⟩, ?_, ?_⟩
  · change canon s.moduli (canon n x) ∈ s.rows
    rw [canon_canon hmn]
    exact hs x hx
  · change l.gate (canon l.periods (canon n x)) = true
    rw [canon_canon hln]
    exact hl.2 x hx

theorem replay_preserves {solution : Row → Prop} (layers : List Layer) (s : State)
    (hm : Positive s.moduli) (hs : Survives solution s)
    (hv : ∀ l ∈ layers, Valid solution l) :
    Survives solution (layers.foldl refine s) := by
  induction layers generalizing s with
  | nil => exact hs
  | cons l ls ih =>
    have step := refine_preserves hm (hv l (by simp)) hs
    exact ih (refine s l) step.1 step.2 (fun c hc => hv c (by simp [hc]))

theorem empty_replay {solution : Row → Prop} {s : State} {layers : List Layer}
    (hm : Positive s.moduli) (hs : Survives solution s)
    (hv : ∀ l ∈ layers, Valid solution l)
    (hempty : (layers.foldl refine s).rows = []) :
    ∀ x, ¬ solution x := by
  intro x hx
  have h := replay_preserves layers s hm hs hv x hx
  rw [hempty] at h
  exact List.not_mem_nil h

#print axioms period_mod
#print axioms mem_liftRows
#print axioms mem_refine
#print axioms refine_preserves
#print axioms empty_replay

end SyncResidues
