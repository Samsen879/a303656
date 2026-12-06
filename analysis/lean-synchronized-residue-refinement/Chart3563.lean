import SyncResidues

namespace Chart3563

open SyncResidues

abbrev Pair := Int × Int

def powStep (m base : Int) (x : Int) : Int := (x*base)%m
def start (m base : Int) (offset : Nat) : Int := base^offset % m

def shift (x : Pair) : Pair := (x.2, 62*x.2-x.1-1080)
def red (m : Int) (x : Pair) : Pair := (x.1%m, x.2%m)
def shiftStep (m : Int) (x : Pair) : Pair := red m (shift x)

private theorem subCong {m a b c d : Int} (h₁ : a%m = c%m) (h₂ : b%m = d%m) :
    (a-b)%m = (c-d)%m := by
  rw [Int.sub_emod a b m, h₁, h₂, ← Int.sub_emod]

private theorem mulCong {m a b c d : Int} (h₁ : a%m = c%m) (h₂ : b%m = d%m) :
    (a*b)%m = (c*d)%m := by
  rw [Int.mul_emod a b m, h₁, h₂, ← Int.mul_emod]

theorem pow_walk (m base : Int) (offset n : Nat) :
    walk (powStep m base) n (start m base offset) = base^(offset+n)%m := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [walk_add, ih, Nat.add_succ, Int.pow_succ]
    change (base^(offset+n)%m * base)%m = (base^(offset+n)*base)%m
    exact mulCong (Int.emod_emod _ _) rfl

private theorem shift_reduce (m : Int) (x : Pair) : shiftStep m (red m x) = red m (shift x) := by
  apply Prod.ext
  · exact Int.emod_emod _ _
  · exact subCong (subCong (mulCong rfl (Int.emod_emod _ _)) (Int.emod_emod _ _)) rfl

theorem shift_walk (m : Int) (seed : Pair) (n : Nat) :
    walk (shiftStep m) n (red m seed) = red m (walk shift n seed) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [walk_add, walk_add, ih]
    exact shift_reduce m _

structure Spec where
  modulus : Int
  periods : Row
  deriving Repr

def Checked (seed : Pair) (d : Spec) : Prop :=
  0 < d.modulus ∧ Positive d.periods ∧
  walk (powStep d.modulus 3) d.periods.a (start d.modulus 3 8) = start d.modulus 3 8 ∧
  walk (powStep d.modulus 5) d.periods.b (start d.modulus 5 3) = start d.modulus 5 3 ∧
  walk (shiftStep d.modulus) d.periods.j (red d.modulus seed) = red d.modulus seed

instance (seed : Pair) (d : Spec) : Decidable (Checked seed d) := by
  unfold Checked Positive
  infer_instance

def layer (seed : Pair) (d : Spec) : Layer :=
  let m := d.modulus
  ⟨d.periods, fun r => decide (
    (walk (powStep m 3) r.a (start m 3 8) +
     walk (powStep m 5) r.b (start m 5 3)) % m =
    (walk (shiftStep m) r.j (red m seed)).1)⟩

/-- Coordinates a and b in the checker are the offsets from the theorem's
    lower bounds 8 and 3. The integer shift recurrence is a chart premise. -/
def Solution (seed : Pair) (r : Row) : Prop :=
  (r.a+8)%4 = 3 ∧ ((r.b+3)%60 = 2 ∨ (r.b+3)%60 = 22) ∧
    (3:Int)^(r.a+8) + (5:Int)^(r.b+3) = (walk shift r.j seed).1

theorem layer_valid {seed : Pair} {d : Spec} (h : Checked seed d) :
    Valid (Solution seed) (layer seed d) := by
  obtain ⟨_, hpos, hp, hq, hh⟩ := h
  refine ⟨hpos, ?_⟩
  intro r hr
  apply decide_eq_true
  let m := d.modulus
  change (walk (powStep m 3) (r.a%d.periods.a) (start m 3 8) +
    walk (powStep m 5) (r.b%d.periods.b) (start m 5 3)) % m =
    (walk (shiftStep m) (r.j%d.periods.j) (red m seed)).1
  rw [← period_mod _ _ hp r.a, ← period_mod _ _ hq r.b, ← period_mod _ _ hh r.j,
    pow_walk, pow_walk, shift_walk, ← Int.add_emod]
  change ((3:Int)^(8+r.a) + (5:Int)^(3+r.b)) % m = (walk shift r.j seed).1 % m
  rw [Nat.add_comm 8 r.a, Nat.add_comm 3 r.b, hr.2.2]

def initial : State := ⟨⟨4,60,1⟩,[⟨3,59,0⟩,⟨3,19,0⟩]⟩

theorem initial_covers (seed : Pair) : Survives (Solution seed) initial := by
  intro r hr
  have ha : r.a%4 = 3 := by have := hr.1; omega
  have hj : r.j%1 = 0 := Nat.mod_one _
  rcases hr.2.1 with hb | hb
  · have h : r.b%60 = 59 := by omega
    simp [initial, canon, ha, h, hj]
  · have h : r.b%60 = 19 := by omega
    simp [initial, canon, ha, h, hj]

def seed : Pair := (112, 5812)

def specs : List Spec :=
  [⟨8,⟨2,2,2⟩⟩, ⟨61,⟨10,30,6⟩⟩, ⟨7,⟨6,6,3⟩⟩, ⟨31,⟨30,3,4⟩⟩,
   ⟨27,⟨1,18,3⟩⟩, ⟨275,⟨20,5,5⟩⟩, ⟨19,⟨18,9,10⟩⟩, ⟨41,⟨8,20,21⟩⟩,
   ⟨433,⟨27,432,7⟩⟩, ⟨81,⟨1,54,9⟩⟩, ⟨1009,⟨168,504,63⟩⟩]

def layers : List Layer := specs.map (layer seed)

set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
theorem returns : specs.all (fun d => decide (Checked seed d)) = true := by decide

theorem layers_valid : ∀ l ∈ layers, Valid (Solution seed) l := by
  intro l hl
  obtain ⟨d, hd, rfl⟩ := List.mem_map.mp hl
  exact layer_valid (of_decide_eq_true ((List.all_eq_true.mp returns) d hd))

def trace (seed : Pair) : List Spec → State → List State
  | [], _ => []
  | d::ds, old => let new := refine old (layer seed d); new :: trace seed ds new

set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
theorem counts :
    (trace seed specs initial).map (fun s => s.rows.length) = [2,1,1,1,1,1,1,1,1,1,0] := by decide

set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
theorem penultimate :
    ((specs.take 10).map (layer seed)).foldl refine initial =
      ⟨⟨1080,2160,1260⟩,[⟨1075,2159,419⟩]⟩ := by decide

/-- Re-express the published row in actual exponent coordinates. -/
theorem penultimate_absolute :
    (canon ⟨1080,2160,1260⟩ ⟨1075+8,2159+3,419⟩) = ⟨3,2,419⟩ := by decide

set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
theorem final_state :
    layers.foldl refine initial = ⟨⟨7560,15120,1260⟩,[]⟩ := by decide

theorem pinned_chart_excludes (a b j : Nat) (ha : 8 ≤ a) (hb : 3 ≤ b)
    (h4 : a%4 = 3) (h60 : b%60 = 2 ∨ b%60 = 22)
    (h : (3:Int)^a + (5:Int)^b = (walk shift j seed).1) : False := by
  have none := empty_replay (solution := Solution seed) (s := initial) (layers := layers)
    (by unfold Positive; decide) (initial_covers seed) layers_valid (by rw [final_state])
  apply none ⟨a-8,b-3,j⟩
  change (a-8+8)%4 = 3 ∧ ((b-3+3)%60 = 2 ∨ (b-3+3)%60 = 22) ∧
    (3:Int)^(a-8+8) + (5:Int)^(b-3+3) = (walk shift j seed).1
  rw [Nat.sub_add_cancel ha, Nat.sub_add_cancel hb]
  exact ⟨h4,h60,h⟩

/-- Mutating the true period 10 to 1 at modulus 19 passes the
    first-coordinate check but fails the ordered-pair certificate. -/
theorem bad_period :
    red 19 seed = (17,17) ∧ walk (shiftStep 19) 1 (red 19 seed) = (17,14) ∧
    ¬ Checked seed ⟨19,⟨18,9,1⟩⟩ := by decide

#print axioms pow_walk
#print axioms shift_walk
#print axioms layer_valid
#print axioms initial_covers
#print axioms returns
#print axioms counts
#print axioms penultimate
#print axioms penultimate_absolute
#print axioms final_state
#print axioms pinned_chart_excludes
#print axioms bad_period

end Chart3563
