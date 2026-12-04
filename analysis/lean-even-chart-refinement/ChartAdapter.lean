import Chart3563

namespace ChartAdapter

open SyncResidues
open Chart3563 (Pair Spec Checked powStep start shift red shiftStep pow_walk shift_walk layer)

structure Mask where
  aMod : Nat
  bMod : Nat
  rows : List (Nat × Nat)

/-- The rows are in absolute, synchronized exponent coordinates. -/
def Mask.Matches (mask : Mask) (a b : Nat) : Prop :=
  (a % mask.aMod, b % mask.bMod) ∈ mask.rows

def Mask.Canonical (mask : Mask) : Prop :=
  ∀ r ∈ mask.rows, r.1 < mask.aMod ∧ r.2 < mask.bMod

/-- Move an absolute residue to the coordinate with the chosen tail offset. -/
def back (m offset residue : Nat) : Nat :=
  (residue + (m - offset % m)) % m

private theorem add_complement {m : Nat} (hm : 0 < m) (x offset : Nat) :
    (x + (offset + (m - offset % m))) % m = x % m := by
  rw [← Nat.add_assoc]
  have hc : (x + offset) % m = (x + offset % m) % m := (Nat.add_mod_mod x offset m).symm
  rw [Nat.add_mod_eq_add_mod_right (m - offset % m) hc, Nat.add_assoc,
    Nat.add_comm (offset % m) (m - offset % m),
    Nat.sub_add_cancel (Nat.le_of_lt (Nat.mod_lt offset hm)), Nat.add_mod_right]

theorem back_of_advance {m : Nat} (hm : 0 < m) (t offset : Nat) :
    back m offset ((t + offset) % m) = t % m := by
  rw [back, Nat.mod_add_mod, Nat.add_assoc, add_complement hm]

theorem advance_of_back {m : Nat} (hm : 0 < m) (r offset : Nat) :
    (back m offset r + offset) % m = r % m := by
  rw [back, Nat.mod_add_mod, Nat.add_assoc, Nat.add_comm (m - offset % m) offset,
    add_complement hm]

/-- The powers start at 3^8 and 5^3 in the pinned tail interface.
    Every natural shift index is initially allowed. -/
def Mask.initial (mask : Mask) : State :=
  ⟨⟨mask.aMod,mask.bMod,1⟩,
    mask.rows.map fun r => ⟨back mask.aMod 8 r.1,back mask.bMod 3 r.2,0⟩⟩

def Equation (seed : Pair) (r : Row) : Prop :=
  (3:Int)^(r.a+8) + (5:Int)^(r.b+3) = (walk shift r.j seed).1

def Solution (mask : Mask) (seed : Pair) (r : Row) : Prop :=
  mask.Matches (r.a+8) (r.b+3) ∧ Equation seed r

theorem mask_to_initial {mask : Mask} (ha : 0 < mask.aMod) (hb : 0 < mask.bMod)
    {r : Row} (h : mask.Matches (r.a+8) (r.b+3)) :
    canon mask.initial.moduli r ∈ mask.initial.rows := by
  change Row.mk (r.a % mask.aMod) (r.b % mask.bMod) (r.j % 1) ∈ _
  apply List.mem_map.mpr
  exact ⟨_, h, by rw [back_of_advance ha, back_of_advance hb, Nat.mod_one]⟩

theorem initial_exact {mask : Mask} (ha : 0 < mask.aMod) (hb : 0 < mask.bMod)
    (hc : mask.Canonical) (r : Row) :
    canon mask.initial.moduli r ∈ mask.initial.rows ↔ mask.Matches (r.a+8) (r.b+3) := by
  constructor
  · intro h
    obtain ⟨s, hs, heq⟩ := List.mem_map.mp h
    have ha' : back mask.aMod 8 s.1 = r.a % mask.aMod := congrArg Row.a heq
    have hb' : back mask.bMod 3 s.2 = r.b % mask.bMod := congrArg Row.b heq
    have hca := hc s hs
    have ea : (r.a+8)%mask.aMod = s.1 := by
      rw [← Nat.mod_add_mod r.a mask.aMod 8, ← ha', advance_of_back ha,
        Nat.mod_eq_of_lt hca.1]
    have eb : (r.b+3)%mask.bMod = s.2 := by
      rw [← Nat.mod_add_mod r.b mask.bMod 3, ← hb', advance_of_back hb,
        Nat.mod_eq_of_lt hca.2]
    change ((r.a+8)%mask.aMod,(r.b+3)%mask.bMod) ∈ mask.rows
    rw [ea, eb]
    exact hs
  · exact mask_to_initial ha hb

/-- A full ordered-pair return certifies the gate for any exact equation
    and any mask. The state reduction itself is imported from #3568. -/
theorem layer_valid {mask : Mask} {seed : Pair} {d : Spec} (h : Checked seed d) :
    Valid (Solution mask seed) (layer seed d) := by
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
  have hEq : Equation seed r := hr.2
  unfold Equation at hEq
  rw [Nat.add_comm 8 r.a, Nat.add_comm 3 r.b, hEq]

/-- The checker accepts any mask, ordered seed, and list of certified periods. -/
def run (mask : Mask) (seed : Pair) (specs : List Spec) : State :=
  (specs.map (layer seed)).foldl refine mask.initial

theorem trace_take (seed : Pair) (specs : List Spec) (s : State) (n : Nat) :
    (Chart3563.trace seed specs s).take n = Chart3563.trace seed (specs.take n) s := by
  induction n generalizing specs s with
  | zero => simp [Chart3563.trace]
  | succ n ih => cases specs <;> simp [Chart3563.trace, ih]

theorem trace_last (seed : Pair) (specs : List Spec) (s : State) :
    (Chart3563.trace seed specs s).getLastD s = (specs.map (layer seed)).foldl refine s := by
  induction specs generalizing s with
  | nil => rfl
  | cons d ds ih =>
    rw [Chart3563.trace, List.getLastD_cons]
    exact ih _

theorem run_take (mask : Mask) (seed : Pair) (specs : List Spec) (n : Nat) :
    run mask seed (specs.take n) = ((Chart3563.trace seed specs mask.initial).take n).getLastD mask.initial := by
  rw [trace_take, trace_last, run]

theorem excludes {mask : Mask} {seed : Pair} {specs : List Spec}
    (ha : 0 < mask.aMod) (hb : 0 < mask.bMod)
    (hc : specs.all (fun d => decide (Checked seed d)) = true)
    (he : (run mask seed specs).rows = [])
    {a b j : Nat} (ha8 : 8 ≤ a) (hb3 : 3 ≤ b)
    (hm : mask.Matches a b) (hEq : (3:Int)^a + (5:Int)^b = (walk shift j seed).1) :
    False := by
  have hvalid : ∀ l ∈ specs.map (layer seed), Valid (Solution mask seed) l := by
    intro l hl
    obtain ⟨d, hd, rfl⟩ := List.mem_map.mp hl
    exact layer_valid (of_decide_eq_true ((List.all_eq_true.mp hc) d hd))
  have hcovered : Survives (Solution mask seed) mask.initial :=
    fun _ h => mask_to_initial ha hb h.1
  have hmod : Positive mask.initial.moduli := ⟨ha, hb, Nat.zero_lt_one⟩
  have h := empty_replay hmod hcovered hvalid he
  apply h ⟨a-8,b-3,j⟩
  change mask.Matches (a-8+8) (b-3+3) ∧
    (3:Int)^(a-8+8) + (5:Int)^(b-3+3) = (walk shift j seed).1
  rw [Nat.sub_add_cancel ha8, Nat.sub_add_cancel hb3]
  exact ⟨hm,hEq⟩

#print axioms back_of_advance
#print axioms advance_of_back
#print axioms initial_exact
#print axioms layer_valid
#print axioms run_take
#print axioms excludes

end ChartAdapter
