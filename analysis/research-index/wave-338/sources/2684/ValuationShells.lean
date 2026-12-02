import ClockTower

open MovingOffset.ClockLift

namespace MovingOffset.ValuationShells

/-- Count an executable predicate on the half-open prefix [0,n). -/
def countPrefix (n : Nat) (test : Nat → Bool) : Nat :=
  (List.range n).countP test

/-- Count an executable predicate on the half-open window [start,start+len). -/
def countWindow (start len : Nat) (test : Nat → Bool) : Nat :=
  (List.range' start len).countP test

theorem countWindow_eq_sub (start len : Nat) (test : Nat → Bool) :
    countWindow start len test = countPrefix (start + len) test - countPrefix start test := by
  unfold countWindow countPrefix
  rw [List.range_add, List.countP_append, ← List.range'_eq_map_range, Nat.add_sub_cancel_left]

private theorem countMod_partial (n m r : Nat) (hn : n ≤ m) :
    countPrefix n (fun t => t % m == r) = if r < n then 1 else 0 := by
  unfold countPrefix
  have same : (List.range n).countP (fun t => t % m == r) =
      (List.range n).countP (fun t => t == r) := by
    apply List.countP_congr
    intro t ht
    rw [Nat.mod_eq_of_lt (Nat.lt_of_lt_of_le (List.mem_range.mp ht) hn)]
  simp only [same, ← List.count_eq_countP, List.nodup_range.count, List.mem_range]

private theorem countMod_blocks (m r blocks : Nat) (hr : r < m) :
    countPrefix (m * blocks) (fun t => t % m == r) = blocks := by
  induction blocks with
  | zero => rfl
  | succ b ih =>
    unfold countPrefix at *
    rw [Nat.mul_succ, List.range_add, List.countP_append, ih, List.countP_map]
    have same : (List.range m).countP ((fun t => t % m == r) ∘ (m * b + ·)) =
        (List.range m).countP (fun t => t % m == r) := by
      apply List.countP_congr
      intro t _
      simp only [Function.comp_apply, Nat.mul_add_mod_self_left]
    rw [same, show (List.range m).countP (fun t => t % m == r) = 1 by
      simpa only [countPrefix, if_pos hr] using countMod_partial m m r (Nat.le_refl m)]

/-- Closed form for a single canonical residue in any finite prefix. -/
def residueMass (m r n : Nat) : Nat :=
  n / m + if r < n % m then 1 else 0

theorem countMod_prefix (n m r : Nat) (hr : r < m) :
    countPrefix n (fun t => t % m == r) = residueMass m r n := by
  have hm : 0 < m := by omega
  have split := Nat.div_add_mod n m
  have splitCount : countPrefix n (fun t => t % m == r) =
      countPrefix (m * (n/m)) (fun t => t % m == r) +
      countPrefix (n%m) (fun t => t % m == r) := by
    calc
      _ = countPrefix (m*(n/m) + n%m) (fun t => t % m == r) :=
        congrArg (fun bound => countPrefix bound (fun t => t % m == r)) split.symm
      _ = _ := by
        unfold countPrefix
        rw [List.range_add, List.countP_append, List.countP_map]
        congr 1
        apply List.countP_congr
        intro t _
        simp only [Function.comp_apply, Nat.mul_add_mod_self_left]
  rw [splitCount, countMod_blocks m r (n/m) hr,
    countMod_partial (n%m) m r (Nat.le_of_lt (Nat.mod_lt n hm))]
  rfl

/-- A complete set of periods has the same count from every starting index. -/
theorem countMod_window (start m r blocks : Nat) (hr : r < m) :
    countWindow start (m * blocks) (fun t => t % m == r) = blocks := by
  have hm : 0 < m := by omega
  rw [countWindow_eq_sub, countMod_prefix _ _ _ hr, countMod_prefix _ _ _ hr]
  unfold residueMass
  rw [Nat.add_mul_div_left _ _ hm, Nat.add_mul_mod_self_left]
  omega

/-- Divisibility and exact-power tests are meaningful even for value zero.
The latter always rejects zero. -/
def atLeast (F : Nat → Int) (p e t : Nat) : Bool := decide ((p : Int)^e ∣ F t)

def exactPower (F : Nat → Int) (p e t : Nat) : Bool :=
  !(atLeast F p (e+1) t) && atLeast F p e t

theorem exactPower_iff (F : Nat → Int) (p e t : Nat) :
    exactPower F p e t = true ↔ (p : Int)^e ∣ F t ∧ ¬ (p : Int)^(e+1) ∣ F t := by
  simp [exactPower, atLeast, And.comm]

private theorem nestedCount (F : Nat → Int) (p e : Nat) (l : List Nat) :
    l.countP (exactPower F p e) =
      l.countP (atLeast F p e) - l.countP (atLeast F p (e+1)) := by
  let f := atLeast F p e
  let g := atLeast F p (e+1)
  have implication (t : Nat) (ht : g t) : f t := by
    have hdiv : (p : Int)^(e+1) ∣ F t := of_decide_eq_true ht
    exact decide_eq_true (Int.dvd_trans (power_dvd_succ (p : Int) e) hdiv)
  have hg : (l.countP (fun t => g t && f t)) = l.countP g := by
    apply List.countP_congr
    intro t _
    simp only [Bool.and_eq_true]
    exact ⟨fun h => h.1, fun h => ⟨h, implication t h⟩⟩
  have h := List.length_eq_countP_add_countP g (l := l.filter f)
  rw [← List.countP_eq_length_filter, List.countP_filter, List.countP_filter, hg] at h
  have he : l.countP (fun t => decide (¬g t) && f t) = l.countP (exactPower F p e) := by
    apply List.countP_congr
    intro t _
    change (decide (¬g t) && f t) = true ↔ (!(g t) && f t) = true
    cases g t <;> cases f t <;> decide
  rw [he] at h
  change l.countP (exactPower F p e) = l.countP f - l.countP g
  omega

/-- Canonical digit classes directly supply exact counts in any finite prefix. -/
theorem rootPrefix {F : Nat → Int} {p s i r : Nat} (h : RootClass F p s i r) (n : Nat) :
    countPrefix n (atLeast F p (s+i)) = residueMass (p^i) r n := by
  have same : countPrefix n (atLeast F p (s+i)) =
      countPrefix n (fun t => t % p^i == r) := by
    apply List.countP_congr
    intro t _
    simp only [atLeast, decide_eq_true_eq, beq_iff_eq]
    exact h.divides_iff t
  rw [same, countMod_prefix _ _ _ h.canonical]

theorem shellPrefix {F : Nat → Int} {p s i r u : Nat}
    (current : RootClass F p s i r) (next : RootClass F p s (i+1) u) (n : Nat) :
    countPrefix n (exactPower F p (s+i)) =
      residueMass (p^i) r n - residueMass (p^(i+1)) u n := by
  have h := nestedCount F p (s+i) (List.range n)
  change countPrefix n (exactPower F p (s+i)) =
    countPrefix n (atLeast F p (s+i)) - countPrefix n (atLeast F p (s+i+1)) at h
  rw [h, rootPrefix current, Nat.add_assoc, rootPrefix next]

/-- The exact shell count in an arbitrary half-open window is a difference
of two shell prefix counts. -/
theorem shellWindowExact {F : Nat → Int} {p s i r u : Nat}
    (current : RootClass F p s i r) (next : RootClass F p s (i+1) u) (start len : Nat) :
    countWindow start len (exactPower F p (s+i)) =
      (residueMass (p^i) r (start+len) - residueMass (p^(i+1)) u (start+len)) -
      (residueMass (p^i) r start - residueMass (p^(i+1)) u start) := by
  rw [countWindow_eq_sub, shellPrefix current next, shellPrefix current next]

/-- A depth-i root occurs p^(D-i) times in every half-open window of length p^D. -/
theorem rootWindow {F : Nat → Int} {p s i r D : Nat}
    (h : RootClass F p s i r) (hi : i ≤ D) (start : Nat) :
    countWindow start (p^D) (atLeast F p (s+i)) = p^(D-i) := by
  have same : countWindow start (p^D) (atLeast F p (s+i)) =
      countWindow start (p^D) (fun t => t % p^i == r) := by
    apply List.countP_congr
    intro t _
    simp only [atLeast, decide_eq_true_eq, beq_iff_eq]
    exact h.divides_iff t
  have hpow : p^D = p^i * p^(D-i) := by
    rw [← Nat.pow_add, Nat.add_sub_of_le hi]
  rw [same, hpow]
  exact countMod_window start _ _ _ h.canonical

/-- A shell is the current class minus its unique next lift. -/
theorem shellWindow {F : Nat → Int} {p s i r u D : Nat}
    (current : RootClass F p s i r) (next : RootClass F p s (i+1) u)
    (hi : i < D) (start : Nat) :
    countWindow start (p^D) (exactPower F p (s+i)) = (p-1)*p^(D-(i+1)) := by
  have h := nestedCount F p (s+i) (List.range' start (p^D))
  change countWindow start (p^D) (exactPower F p (s+i)) =
    countWindow start (p^D) (atLeast F p (s+i)) -
      countWindow start (p^D) (atLeast F p (s+i+1)) at h
  rw [h, rootWindow current (by omega), Nat.add_assoc, rootWindow next (by omega)]
  rw [show D-i = (D-(i+1))+1 by omega, Nat.pow_succ']
  simpa only [Nat.one_mul] using (Nat.mul_sub_right_distrib p 1 (p^(D-(i+1)))).symm


def fiber (F : Nat → Int) (p e r : Nat) : Nat → Int :=
  fun k => F (r + p^e * k)

/-- Restrict a compatible child root class to the quotient coordinate
of its parent fiber. Compatibility follows from divisibility of powers. -/
theorem restrictToFiber {F : Nat → Int} {p s e i r u : Nat}
    (hp : 1 < p) (parent : RootClass F p s e r)
    (child : RootClass F p s (e+i) u) :
    RootClass (fiber F p e r) p (s+e) i (u / p^e) := by
  have hpe : 0 < p^e := Nat.pow_pos (by omega)
  have hd : (p : Int)^(s+e) ∣ (p : Int)^(s+(e+i)) := by
    rw [show s+(e+i) = (s+e)+i by omega, Int.pow_add (p : Int) (s+e) i]
    exact Int.dvd_mul_right _ _
  have hu : u % p^e = r :=
    (parent.divides_iff u).mp (Int.dvd_trans hd
      ((child.divides_iff u).mpr (Nat.mod_eq_of_lt child.canonical)))
  have hdecomp : u = r + p^e * (u/p^e) := by
    have hm := Nat.mod_add_div u (p^e)
    rwa [hu, eq_comm] at hm
  have hcanon : u / p^e < p^i := by
    apply (Nat.div_lt_iff_lt_mul hpe).mpr
    rw [Nat.mul_comm, ← Nat.pow_add]
    exact child.canonical
  refine ⟨hcanon, ?_⟩
  intro k
  have hmod : (r + p^e*k) % p^(e+i) = r + p^e * (k % p^i) := by
    rw [Nat.pow_add, Nat.mod_mul, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt parent.canonical,
      Nat.add_mul_div_left _ _ hpe, Nat.div_eq_of_lt parent.canonical, Nat.zero_add]
  unfold fiber
  rw [Nat.add_assoc, child.divides_iff, hmod]
  constructor
  · intro h
    exact Nat.mul_left_cancel hpe (Nat.add_left_cancel (h.trans hdecomp))
  · intro h
    rw [h]
    exact hdecomp.symm

/-- The entire fiber has the base divisibility. In a window of p^D
quotient addresses, every finite shell strictly below the cap has the
stated count and exactly one address reaches the cap. -/
theorem finiteRootFiberShells {F : Nat → Int} {p s e D r : Nat}
    (hp : 1 < p) (parent : RootClass F p s e r)
    (tower : ∀ i ≤ D, 0 < i → ∃ u, RootClass F p s (e+i) u) (start : Nat) :
    (∀ k, atLeast (fiber F p e r) p (s+e) k = true) ∧
    (∀ i < D, countWindow start (p^D) (exactPower (fiber F p e r) p (s+e+i)) =
      (p-1)*p^(D-(i+1))) ∧
    countWindow start (p^D) (atLeast (fiber F p e r) p (s+e+D)) = 1 := by
  have roots (i : Nat) (hi : i ≤ D) : ∃ v, RootClass (fiber F p e r) p (s+e) i v := by
    rcases Nat.eq_zero_or_pos i with rfl | hpos
    · have hparent : RootClass F p s (e+0) r := parent
      exact ⟨_, restrictToFiber hp parent hparent⟩
    · obtain ⟨v, hv⟩ := tower i hi hpos
      exact ⟨_, restrictToFiber hp parent hv⟩
  refine ⟨?_, ?_, ?_⟩
  · intro k
    apply decide_eq_true
    apply (parent.divides_iff _).mpr
    simp [Nat.mod_eq_of_lt parent.canonical]
  · intro i hi
    obtain ⟨a, ha⟩ := roots i (by omega)
    obtain ⟨b, hb⟩ := roots (i+1) (by omega)
    exact shellWindow ha hb hi start
  · obtain ⟨a, ha⟩ := roots D (Nat.le_refl D)
    simpa using rootWindow ha (Nat.le_refl D) start

/-- An invertible finite Taylor certificate supplies every compatible
class the counting theorem needs, using only rows below e+D. -/
theorem finiteRootFiberShellsFromTaylor (F : Nat → Int) (p s e D : Nat) (c inv : Int)
    (hp : 1 < p) (depth : 0 < e+D) (unit : Congruent (p : Int) (c*inv) 1)
    (origin : (p : Int)^s ∣ F 0) (law : TaylorThrough F p s (e+D) c) :
    ∃ r, RootClass F p s e r ∧ ∀ start,
      (∀ i < D, countWindow start (p^D) (exactPower (fiber F p e r) p (s+e+i)) =
        (p-1)*p^(D-(i+1))) ∧
      countWindow start (p^D) (atLeast (fiber F p e r) p (s+e+D)) = 1 := by
  have roots := rootClassThroughFromOrigin F p s (e+D) c inv hp depth unit origin law
  obtain ⟨r, parent⟩ := roots e (by omega)
  exact ⟨r, parent, fun start =>
    (finiteRootFiberShells hp parent (fun i hi _ => roots (e+i) (by omega)) start).2⟩

end MovingOffset.ValuationShells
