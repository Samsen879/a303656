import StripDelta

namespace StripDelta

open AffineCycle SignedGate

def GatePred (c : Gate) (x : Int) : Prop :=
  Congr c.stride x c.origin ∧ Congr c.modulus x c.target

instance (c : Gate) (x : Int) : Decidable (GatePred c x) :=
  inferInstanceAs (Decidable (Congr c.stride x c.origin ∧ Congr c.modulus x c.target))

/-- An empty strip needs neither a physical-point scan nor a gate certificate. -/
def gateAtom (c : Gate) (i : Int) (w : Window) : Option Nat :=
  if w.hi < w.lo then some 0 else checkedCount c i w.lo w.hi

theorem gate_atom_sound {c : Gate} {i : Int} {w : Window} {n : Nat}
    (h : gateAtom c i w = some n) : count (GatePred c) w = n := by
  by_cases he : w.hi < w.lo
  · have hz : 0 = n := by simpa only [gateAtom,if_pos he,Option.some.injEq] using h
    rw [count_empty (GatePred c) he,hz]
  · have hResult : checkedCount c i w.lo w.hi = some n := by simpa [gateAtom,he] using h
    obtain ⟨hnd,hlen,hm⟩ := checked_count_sound hResult
    let points := w.points.filter (fun x => decide (GatePred c x))
    have hp : points.Nodup := (points_nodup w).sublist List.filter_sublist
    have hmem (x : Int) : x ∈ points ↔ x ∈ c.hits i w.lo w.hi := by
      simp only [points,List.mem_filter,points_mem,decide_eq_true_eq,hm,
        Window.contains,GatePred,Gate.accepts,and_assoc]
    have hPerm := perm_of_nodup_membership hp hnd hmem
    exact hPerm.length_eq.trans hlen

/-- A checked congruence atom can certify any predicate equivalent on this strip. -/
theorem gate_atom_for_predicate (P : Int → Prop) [DecidablePred P]
    {c : Gate} {i : Int} {w : Window} {n : Nat} (h : gateAtom c i w = some n)
    (hLocal : ∀ x, w.contains x → (P x ↔ GatePred c x)) : count P w = n := by
  have hEq : w.points.filter (fun x => decide (P x)) =
      w.points.filter (fun x => decide (GatePred c x)) := by
    apply List.filter_congr
    intro x hx
    have hp := hLocal x ((points_mem w x).mp hx)
    cases ha : decide (P x) <;> cases hb : decide (GatePred c x) <;>
      simp_all only [decide_eq_true_eq, decide_eq_false_iff_not]
  unfold count
  rw [hEq]
  exact gate_atom_sound h

def gateStrips (c : Gate) (i : Int) (s : Strips) : Option Nat := do
  let x ← gateAtom c i s.left
  let y ← gateAtom c i s.right
  pure (x+y)

theorem gate_strips_sound {c : Gate} {i : Int} {s : Strips} {n : Nat}
    (h : gateStrips c i s = some n) : stripCount (GatePred c) s = n := by
  cases hL : gateAtom c i s.left with
  | none => simp [gateStrips,hL] at h
  | some a =>
    cases hR : gateAtom c i s.right with
    | none => simp [gateStrips,hL,hR] at h
    | some b =>
      have hSum : a+b = n := by simpa [gateStrips,hL,hR] using h
      rw [stripCount,gate_atom_sound hL,gate_atom_sound hR,hSum]

/-- At most four floor-count atoms. There is no scan of either full window. -/
def gateDelta (c : Gate) (i : Int) (old new : Window) : Option Int := do
  let a ← gateStrips c i (added old new)
  let b ← gateStrips c i (removed old new)
  pure ((a : Int)-b)

theorem gate_delta_sound {c : Gate} {i : Int} {old new : Window} {n : Int}
    (h : gateDelta c i old new = some n) :
    (count (GatePred c) new : Int) = count (GatePred c) old+n := by
  cases hA : gateStrips c i (added old new) with
  | none => simp [gateDelta,hA] at h
  | some a =>
    cases hR : gateStrips c i (removed old new) with
    | none => simp [gateDelta,hA,hR] at h
    | some b =>
      have hd : (a : Int)-b = n := by simpa [gateDelta,hA,hR] using h
      have hEq := count_update (GatePred c) old new
      rw [delta,gate_strips_sound hA,gate_strips_sound hR,hd] at hEq
      exact hEq

theorem gate_delta_reverse {c : Gate} {i : Int} {old new : Window} {n : Int}
    (h : gateDelta c i old new = some n) : gateDelta c i new old = some (-n) := by
  cases hA : gateStrips c i (added old new) with
  | none => simp [gateDelta,hA] at h
  | some a =>
    cases hR : gateStrips c i (removed old new) with
    | none => simp [gateDelta,hA,hR] at h
    | some b =>
      have hd : (a : Int)-b = n := by simpa [gateDelta,hA,hR] using h
      change gateStrips c i (removed old new) >>= (fun a =>
        gateStrips c i (added old new) >>= fun b => some ((a : Int)-b)) = some (-n)
      simp [hA,hR]
      omega

/-- Count candidate vetoes as a union, including when two tests hit the same address. -/
theorem veto_union_exact (Cand V W : Int → Prop)
    [DecidablePred Cand] [DecidablePred V] [DecidablePred W] (w : Window) :
    count (fun x => Cand x ∧ ¬ (V x ∨ W x)) w +
      count (fun x => Cand x ∧ (V x ∨ W x)) w = count Cand w := by
  have h := List.length_eq_countP_add_countP
    (fun x => decide (V x ∨ W x)) (l := w.points.filter fun x => decide (Cand x))
  simp only [List.countP_eq_length_filter,List.filter_filter,decide_not,Bool.decide_eq_true] at h
  simpa only [count,Bool.decide_and,decide_not,Bool.and_comm,Nat.add_comm] using h.symm

end StripDelta
