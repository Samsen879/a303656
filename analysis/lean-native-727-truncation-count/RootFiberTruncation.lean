import PeriodicCounts

open MovingOffset.ClockLift MovingOffset.ValuationShells

namespace MovingOffset.PeriodicTruncation

/-- At each active canonical residue a, the clock on a+width*k has one
certified root class at each depth from zero through the finite cap. -/
structure RootFiberUnion where
  p : Nat
  width : Nat
  depth : Nat
  hp : 1 < p
  hw : 0 < width
  value : Nat → Int
  active : Nat → Bool
  base : Nat → Nat
  digit : Nat → Nat → Nat
  certified : ∀ a < width, active a → ∀ i ≤ depth,
    RootClass (fun k => value (a+width*k)) p (base a) i (digit a i)

namespace RootFiberUnion

def period (C : RootFiberUnion) : Nat := C.width * C.p^C.depth

theorem period_positive (C : RootFiberUnion) : 0 < C.period :=
  Nat.mul_pos C.hw (Nat.pow_pos (by have := C.hp; omega))

def level (C : RootFiberUnion) (i n : Nat) : Bool :=
  C.active (n%C.width) && ((n/C.width)%C.p^i == C.digit (n%C.width) i)

def shell (C : RootFiberUnion) (i n : Nat) : Bool :=
  C.level i n && !(C.level (i+1) n)

def lower (C : RootFiberUnion) (select : Nat → Nat → Bool) (n : Nat) : Bool :=
  (List.range C.depth).any (fun i => select (n%C.width) i && C.shell i n)

def cap (C : RootFiberUnion) : Nat → Bool := C.level C.depth

theorem level_iff (C : RootFiberUnion) (i n : Nat) (hi : i ≤ C.depth) :
    C.level i n = true ↔
      C.active (n%C.width) = true ∧ (C.p : Int)^(C.base (n%C.width)+i) ∣ C.value n := by
  simp only [level, Bool.and_eq_true, beq_iff_eq]
  by_cases h : C.active (n%C.width) = true
  · simp only [h, true_and]
    have cert := C.certified _ (Nat.mod_lt _ C.hw) h i hi
    have he := (cert.divides_iff (n/C.width)).symm
    simpa only [Nat.mod_add_div] using he
  · simp [h]

theorem shell_iff (C : RootFiberUnion) (i n : Nat) (hi : i < C.depth) :
    C.shell i n = true ↔ C.active (n%C.width) = true ∧
      exactPower C.value C.p (C.base (n%C.width)+i) n = true := by
  rw [exactPower_iff, Nat.add_assoc]
  simp only [shell, Bool.and_eq_true, Bool.not_eq_true', Bool.eq_false_iff,
    level_iff C i n (by omega)]
  have next := C.level_iff (i+1) n (by omega)
  constructor
  · rintro ⟨⟨ha, hh⟩, hn⟩
    exact ⟨ha, hh, fun hh' => hn (next.mpr ⟨ha,hh'⟩)⟩
  · rintro ⟨ha, hh, hn⟩
    exact ⟨⟨ha,hh⟩, fun hf => hn (next.mp hf).2⟩

theorem lower_iff (C : RootFiberUnion) (select : Nat → Nat → Bool) (n : Nat) :
    C.lower select n = true ↔ ∃ i < C.depth,
      select (n%C.width) i = true ∧ C.active (n%C.width) = true ∧
        exactPower C.value C.p (C.base (n%C.width)+i) n = true := by
  simp only [lower, List.any_eq_true, List.mem_range, Bool.and_eq_true]
  constructor
  · rintro ⟨i, hi, selected, h⟩
    exact ⟨i, hi, selected, (C.shell_iff i n hi).mp h⟩
  · rintro ⟨i, hi, selected, h⟩
    exact ⟨i, hi, selected, (C.shell_iff i n hi).mpr h⟩

theorem shellCount (C : RootFiberUnion) (a : Nat) (ha : a < C.width) (active : C.active a)
    (i start : Nat) (hi : i < C.depth) :
    countWindow start (C.p^C.depth)
      (exactPower (fun k => C.value (a+C.width*k)) C.p (C.base a+i)) =
      (C.p-1)*C.p^(C.depth-(i+1)) :=
  shellWindow (C.certified a ha active i (by omega))
    (C.certified a ha active (i+1) (by omega)) hi start

theorem zeroInCap (C : RootFiberUnion) (n : Nat)
    (active : C.active (n%C.width)) (zero : C.value n = 0) : C.cap n = true := by
  apply (C.level_iff C.depth n (Nat.le_refl _)).mpr
  exact ⟨active, by rw [zero]; exact Int.dvd_zero _⟩

/-- A full gate on an active row may accept exact valuation shells at any
depth and can specify separately whether the value zero is accepted. -/
def policy (C : RootFiberUnion) (select : Nat → Nat → Bool) (keepZero : Nat → Bool)
    (n : Nat) : Prop :=
  C.active (n%C.width) = true ∧
    ((keepZero (n%C.width) = true ∧ C.value n = 0) ∨
      ∃ i, select (n%C.width) i = true ∧
        exactPower C.value C.p (C.base (n%C.width)+i) n = true)

theorem policySandwich (C : RootFiberUnion) (select : Nat → Nat → Bool)
    (keepZero : Nat → Bool) (n : Nat) :
    (C.lower select n → C.policy select keepZero n) ∧
      (C.policy select keepZero n → C.lower select n ∨ C.cap n) := by
  constructor
  · intro h
    obtain ⟨i, _, selected, ha, h⟩ := (C.lower_iff select n).mp h
    exact ⟨ha, Or.inr ⟨i, selected, h⟩⟩
  · rintro ⟨ha, (⟨_, hz⟩ | ⟨i, selected, hex⟩)⟩
    · exact Or.inr (C.zeroInCap n ha hz)
    · by_cases hi : i < C.depth
      · exact Or.inl ((C.lower_iff select n).mpr ⟨i, hi, selected, ha, hex⟩)
      · right
        apply (C.level_iff C.depth n (Nat.le_refl _)).mpr
        have hd : (C.p : Int)^(C.base (n%C.width)+C.depth) ∣
            (C.p : Int)^(C.base (n%C.width)+i) := by
          rw [show C.base (n%C.width)+i = (C.base (n%C.width)+C.depth)+(i-C.depth) by omega,
            Int.pow_add (C.p : Int) (C.base (n%C.width)+C.depth) (i-C.depth)]
          exact Int.dvd_mul_right _ _
        exact ⟨ha, Int.dvd_trans hd ((exactPower_iff _ _ _ _).mp hex).1⟩

private theorem baseMod (C : RootFiberUnion) (n : Nat) : n%C.period%C.width = n%C.width :=
  Nat.mod_mul_right_mod n C.width (C.p^C.depth)

theorem levelPeriodic (C : RootFiberUnion) (i : Nat) (hi : i ≤ C.depth) :
    Periodic C.period (C.level i) := by
  intro n
  have hq : (n%C.period/C.width)%C.p^i = (n/C.width)%C.p^i := by
    unfold period
    rw [Nat.mod_mul_right_div_self, Nat.mod_mod_of_dvd _ (Nat.pow_dvd_pow C.p hi)]
  simp only [level, C.baseMod, hq]

theorem capPeriodic (C : RootFiberUnion) : Periodic C.period C.cap :=
  C.levelPeriodic C.depth (Nat.le_refl _)

theorem lowerPeriodic (C : RootFiberUnion) (select : Nat → Nat → Bool) :
    Periodic C.period (C.lower select) := by
  intro n
  unfold lower
  rw [C.baseMod]
  have equal : ∀ i ∈ List.range C.depth,
      (select (n%C.width) i && C.shell i (n%C.period)) =
        (select (n%C.width) i && C.shell i n) := by
    intro i hi
    have h := List.mem_range.mp hi
    unfold shell
    rw [C.levelPeriodic i (by omega) n, C.levelPeriodic (i+1) (by omega) n]
  have hm := List.map_inj_left.mpr equal
  simpa only [List.any_map] using congrArg (fun x : List Bool => x.any id) hm

/-- The unique cap location in a canonical period for the active base row a. -/
def capAddress (C : RootFiberUnion) (a : Nat) : Nat :=
  a+C.width*C.digit a C.depth

private theorem capAddress_mod (C : RootFiberUnion) {a : Nat} (ha : a < C.width) :
    C.capAddress a % C.width = a := by
  unfold capAddress
  rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt ha]

private theorem capAddress_quot (C : RootFiberUnion) {a : Nat} (ha : a < C.width) :
    C.capAddress a / C.width = C.digit a C.depth := by
  unfold capAddress
  rw [Nat.add_mul_div_left _ _ C.hw, Nat.div_eq_of_lt ha, Nat.zero_add]

theorem capAddress_bound (C : RootFiberUnion) {a : Nat} (ha : a < C.width) (active : C.active a) :
    C.capAddress a < C.period := by
  have hd := (C.certified a ha active C.depth (Nat.le_refl _)).canonical
  have hm := Nat.mul_le_mul_left C.width (show C.digit a C.depth + 1 ≤ C.p^C.depth by omega)
  rw [Nat.mul_succ] at hm
  unfold capAddress period
  omega

private theorem capAtAddress (C : RootFiberUnion) {a : Nat} (ha : a < C.width) (active : C.active a) :
    C.cap (C.capAddress a) = true := by
  have hd := (C.certified a ha active C.depth (Nat.le_refl _)).canonical
  simp only [cap, level, C.capAddress_mod ha, C.capAddress_quot ha, Nat.mod_eq_of_lt hd,
    active, beq_self_eq_true, Bool.and_self]

private theorem capClassify (C : RootFiberUnion) {n : Nat} (hn : n < C.period)
    (h : C.cap n = true) : C.active (n%C.width) = true ∧ C.capAddress (n%C.width) = n := by
  have hq : n/C.width < C.p^C.depth := by
    apply (Nat.div_lt_iff_lt_mul C.hw).mpr
    simpa only [period, Nat.mul_comm] using hn
  simp only [cap, level, Bool.and_eq_true, beq_iff_eq, Nat.mod_eq_of_lt hq] at h
  exact ⟨h.1, by rw [capAddress, ← h.2, Nat.mod_add_div]⟩

/-- Explicit endpoint cap term, by testing each active row's cap address
against the endpoint residue. -/
def capPrefix (C : RootFiberUnion) (x : Nat) : Nat :=
  countPrefix C.width (fun a => C.active a && decide (C.capAddress a < x))

theorem capPrefix_exact (C : RootFiberUnion) (x : Nat) (hx : x ≤ C.period) :
    countPrefix x C.cap = C.capPrefix x := by
  let rows := (List.range C.width).filter (fun a => C.active a && decide (C.capAddress a < x))
  let cells := (List.range x).filter C.cap
  have hr {a : Nat} : a ∈ rows ↔ a < C.width ∧ C.active a = true ∧ C.capAddress a < x := by
    simp [rows]
  have hc {n : Nat} : n ∈ cells ↔ n < x ∧ C.cap n = true := by
    simp [cells]
  have hmem (n : Nat) : n ∈ cells ↔ n ∈ rows.map C.capAddress := by
    rw [hc, List.mem_map]
    constructor
    · rintro ⟨hn, hcap⟩
      obtain ⟨active, equal⟩ := C.capClassify (Nat.lt_of_lt_of_le hn hx) hcap
      exact ⟨n%C.width, hr.mpr ⟨Nat.mod_lt _ C.hw, active, by rw [equal]; exact hn⟩, equal⟩
    · rintro ⟨a, ha, rfl⟩
      obtain ⟨ha, active, hlt⟩ := hr.mp ha
      exact ⟨hlt, C.capAtAddress ha active⟩
  have hrows : rows.Nodup := List.nodup_range.sublist List.filter_sublist
  have hcells : cells.Nodup := List.nodup_range.sublist List.filter_sublist
  have hmap : (rows.map C.capAddress).Nodup := by
    rw [List.nodup_iff_pairwise_ne, List.pairwise_map]
    apply hrows.imp_of_mem
    intro a b ha hb hne equal
    apply hne
    have h := congrArg (fun n => n % C.width) equal
    change C.capAddress a % C.width = C.capAddress b % C.width at h
    rwa [C.capAddress_mod (hr.mp ha).1, C.capAddress_mod (hr.mp hb).1] at h
  have hperm : List.Perm cells (rows.map C.capAddress) := by
    apply List.perm_iff_count.mpr
    intro n
    simp only [hcells.count, hmap.count, hmem]
  simp only [countPrefix, capPrefix, List.countP_eq_length_filter]
  exact hperm.length_eq.trans (List.length_map C.capAddress)

theorem capMass (C : RootFiberUnion) :
    countPrefix C.period C.cap = countPrefix C.width C.active := by
  rw [C.capPrefix_exact _ (Nat.le_refl _)]
  unfold capPrefix countPrefix
  apply List.countP_congr
  intro a ha
  simp only [Bool.and_eq_true, decide_eq_true_eq]
  exact ⟨And.left, fun active => ⟨active, C.capAddress_bound (List.mem_range.mp ha) active⟩⟩

theorem capWindow (C : RootFiberUnion) (start len : Nat) :
    countWindow start len C.cap + C.capPrefix (start%C.period) =
      crossings C.period start len * countPrefix C.width C.active +
        C.capPrefix ((start+len)%C.period) := by
  have h := periodicWindow C.period C.cap C.capPeriodic start len
  unfold remainder at h
  rw [C.capMass, C.capPrefix_exact _ (Nat.le_of_lt (Nat.mod_lt _ C.period_positive)),
    C.capPrefix_exact _ (Nat.le_of_lt (Nat.mod_lt _ C.period_positive))] at h
  exact h

/-- The lower count plus explicit endpoint corrections is exact up to an
unknown contribution from the genuine unresolved cap. Each active row
can contribute at most one unit of cap error per complete period. -/
theorem truncationBound (C : RootFiberUnion) (select : Nat → Nat → Bool) (actual : Nat → Bool)
    (start len : Nat)
    (sound : ∀ n, start ≤ n → n < start+len → C.lower select n → actual n)
    (covered : ∀ n, start ≤ n → n < start+len → actual n → C.lower select n ∨ C.cap n) :
    ∃ extra : Nat,
      countWindow start len actual + remainder C.period (C.lower select) start =
        crossings C.period start len * countPrefix C.period (C.lower select) +
          remainder C.period (C.lower select) (start+len) + extra ∧
      extra ≤ countWindow start len C.cap ∧
      extra + C.capPrefix (start%C.period) ≤
        crossings C.period start len * countPrefix C.width C.active +
          C.capPrefix ((start+len)%C.period) := by
  obtain ⟨extra, balance, bound, _⟩ :=
    periodicTruncationBound C.period actual (C.lower select) C.cap
      (C.lowerPeriodic select) C.capPeriodic start len sound covered
  have capEq := C.capWindow start len
  exact ⟨extra, balance, bound, by omega⟩


/-- The same bound around the exact finite periodic reference len*mass/period,
expressed with integer arithmetic by multiplying through by the period. -/
theorem scaledTruncationBound (C : RootFiberUnion) (select : Nat → Nat → Bool) (actual : Nat → Bool)
    (start len : Nat)
    (sound : ∀ n, start ≤ n → n < start+len → C.lower select n → actual n)
    (covered : ∀ n, start ≤ n → n < start+len → actual n → C.lower select n ∨ C.cap n) :
    ∃ extra : Nat,
      (C.period : Int) * (countWindow start len actual : Int) -
        (len : Int) * (countPrefix C.period (C.lower select) : Int) =
          endpointDeviation C.period (C.lower select) (start+len) -
          endpointDeviation C.period (C.lower select) start + (C.period : Int) * (extra : Int) ∧
      extra ≤ countWindow start len C.cap ∧
      extra + C.capPrefix (start%C.period) ≤
        crossings C.period start len * countPrefix C.width C.active +
          C.capPrefix ((start+len)%C.period) := by
  obtain ⟨extra, balance, bound, endpoints⟩ := C.truncationBound select actual start len sound covered
  exact ⟨extra, scaledWindowBalance _ _ _ _ _ _ _ _ balance, bound, endpoints⟩

end RootFiberUnion

end MovingOffset.PeriodicTruncation
