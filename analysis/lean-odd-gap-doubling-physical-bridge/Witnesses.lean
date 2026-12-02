import EvenNorm

namespace EvenNorm

structure Label where
  c : Nat
  d : Nat
  deriving Repr, DecidableEq

def Label.shift (l : Label) : Nat := 3^l.c + 5^l.d

def Label.halfShift (l : Label) : Nat := l.shift/2

private theorem odd_power (base exp : Nat) (odd : base % 2 = 1) : base^exp % 2 = 1 := by
  induction exp with
  | zero => rfl
  | succ n ih =>
    rw [Nat.pow_succ,Nat.mul_mod,ih,odd]

theorem Label.shift_even (l : Label) : 2 ∣ l.shift := by
  rw [Nat.dvd_iff_mod_eq_zero,Label.shift,Nat.add_mod,
    odd_power 3 _ (by decide),odd_power 5 _ (by decide)]

theorem Label.twice_halfShift (l : Label) : 2*l.halfShift = l.shift := by
  exact (Nat.mul_comm _ _).trans (Nat.div_mul_cancel l.shift_even)

inductive Units where
  | whole | half
  deriving Repr, DecidableEq

def Label.inUnits (l : Label) : Units → Nat
  | .whole => l.shift
  | .half => l.halfShift

/-- Position in the supplied list is the label occurrence identity. -/
structure Witness (labels : List Label) where
  slot : Fin labels.length
  pair : Pair
  deriving Repr, DecidableEq

theorem Witness.ext {labels : List Label} {w x : Witness labels}
    (hi : w.slot = x.slot) (hp : w.pair = x.pair) : w = x := by
  cases w
  cases x
  cases hi
  cases hp
  rfl

def Witness.label {labels : List Label} (w : Witness labels) : Label := labels[w.slot.val]

def Witness.total {labels : List Label} (w : Witness labels) (u : Units) : Nat :=
  w.label.inUnits u + w.pair.norm

def Witness.double {labels : List Label} (w : Witness labels) : Witness labels :=
  ⟨w.slot,w.pair.double⟩

def Witness.half {labels : List Label} (w : Witness labels) : Witness labels :=
  ⟨w.slot,w.pair.half⟩

theorem Witness.double_total {labels : List Label} (w : Witness labels) :
    w.double.total .whole = 2 * w.total .half := by
  change w.label.shift + w.pair.double.norm = 2 * (w.label.halfShift + w.pair.norm)
  rw [← w.label.twice_halfShift,w.pair.double_norm]
  omega

theorem Witness.half_double {labels : List Label} (w : Witness labels) : w.double.half = w :=
  Witness.ext rfl w.pair.half_double

abbrev At (labels : List Label) (u : Units) (n : Nat) :=
  {w : Witness labels // w.total u = n}

theorem whole_pair_even {labels : List Label} {m : Nat} (w : At labels .whole (2*m)) :
    2 ∣ w.val.pair.norm := by
  have h := w.property
  change w.val.label.shift + w.val.pair.norm = 2*m at h
  rw [← w.val.label.twice_halfShift] at h
  apply Nat.dvd_iff_mod_eq_zero.mpr
  omega

def upWitness {labels : List Label} {m : Nat} (w : At labels .half m) :
    At labels .whole (2*m) :=
  ⟨w.val.double,w.val.double_total.trans (congrArg (2*·) w.property)⟩

def downWitness {labels : List Label} {m : Nat} (w : At labels .whole (2*m)) :
    At labels .half m := by
  have h := w.property
  change w.val.label.shift + w.val.pair.norm = 2*m at h
  rw [← w.val.label.twice_halfShift,← w.val.pair.twice_half_norm (whole_pair_even w)] at h
  refine ⟨w.val.half,?_⟩
  change w.val.label.halfShift + w.val.pair.half.norm = m
  omega

theorem witness_down_up {labels : List Label} {m : Nat} (w : At labels .half m) :
    downWitness (upWitness w) = w := Subtype.ext w.val.half_double

theorem witness_up_down {labels : List Label} {m : Nat} (w : At labels .whole (2*m)) :
    upWitness (downWitness w) = w :=
  Subtype.ext (Witness.ext rfl (w.val.pair.double_half (whole_pair_even w)))

theorem witness_keeps_slot {labels : List Label} {m : Nat} (w : At labels .half m) :
    (upWitness w).val.slot = w.val.slot ∧ (upWitness w).val.label = w.val.label := ⟨rfl,rfl⟩

private theorem finRange_unique (n : Nat) : (List.finRange n).Nodup := by
  rw [List.Nodup,List.pairwise_iff_getElem]
  intro i j hi hj hlt eq
  have h := congrArg Fin.val eq
  simp at h
  omega

private theorem nodup_map_inj {xs : List α} {f : α → β}
    (h : xs.Nodup) (inj : ∀ ⦃x y⦄, f x = f y → x = y) : (xs.map f).Nodup :=
  List.pairwise_map.mpr (h.imp (fun ne eq => ne (inj eq)))

private theorem nodup_rows {xs : List α} {f : α → List β} (readKey : β → α)
    (h : xs.Nodup) (each : ∀ a, (f a).Nodup)
    (key : ∀ a x, x ∈ f a → readKey x = a) : (xs.flatMap f).Nodup := by
  apply List.pairwise_flatMap.mpr
  exact ⟨fun a _ => each a,h.imp (fun {a b} ne x hx y hy eq =>
    ne ((key a x hx).symm.trans ((congrArg readKey eq).trans (key b y hy))))⟩

private def rowPairs (b : Nat) : List Pair :=
  (List.finRange (b+1)).map (fun a => ⟨a.val,b,by omega⟩)

def pairs (cap : Nat) : List Pair := (List.range (cap+1)).flatMap rowPairs

theorem pairs_nodup (cap : Nat) : (pairs cap).Nodup := by
  apply nodup_rows Pair.b List.nodup_range
  · intro b
    exact nodup_map_inj (finRange_unique _) (fun {_ _} eq => Fin.ext (congrArg Pair.a eq))
  · intro b p hp
    obtain ⟨a,_,rfl⟩ := List.mem_map.mp hp
    rfl

theorem mem_pairs (cap : Nat) (p : Pair) : p ∈ pairs cap ↔ p.b ≤ cap := by
  constructor
  · intro mem
    obtain ⟨b,hb,hm⟩ := List.mem_flatMap.mp mem
    obtain ⟨a,_,rfl⟩ := List.mem_map.mp hm
    have h := List.mem_range.mp hb
    change b ≤ cap
    omega
  · intro hp
    have lim : p.a < p.b + 1 := by have h := p.ordered; omega
    refine List.mem_flatMap.mpr ⟨p.b,List.mem_range.mpr (by omega),?_⟩
    exact List.mem_map.mpr ⟨⟨p.a,lim⟩,List.mem_finRange _,Pair.ext rfl rfl⟩

def bounded (labels : List Label) (cap : Nat) : List (Witness labels) :=
  (List.finRange labels.length).flatMap (fun i => (pairs cap).map (Witness.mk i))

theorem bounded_nodup (labels : List Label) (cap : Nat) : (bounded labels cap).Nodup := by
  apply nodup_rows Witness.slot (finRange_unique _)
  · intro i
    exact nodup_map_inj (pairs_nodup _) (fun {_ _} eq => congrArg Witness.pair eq)
  · intro i w hw
    obtain ⟨p,_,rfl⟩ := List.mem_map.mp hw
    rfl

theorem mem_bounded {labels : List Label} (cap : Nat) (w : Witness labels) :
    w ∈ bounded labels cap ↔ w.pair.b ≤ cap := by
  constructor
  · intro mem
    obtain ⟨i,_,hm⟩ := List.mem_flatMap.mp mem
    obtain ⟨p,hp,rfl⟩ := List.mem_map.mp hm
    exact (mem_pairs cap p).mp hp
  · intro h
    exact List.mem_flatMap.mpr ⟨w.slot,List.mem_finRange _,
      List.mem_map.mpr ⟨w.pair,(mem_pairs cap w.pair).mpr h,Witness.ext rfl rfl⟩⟩

def enumerate (labels : List Label) (u : Units) (n cap : Nat) : List (Witness labels) :=
  (bounded labels cap).filter (fun w => decide (w.total u = n))

theorem mem_enumerate {labels : List Label} {u : Units} {n cap : Nat}
    (covers : n < (cap+1)*(cap+1)) (w : Witness labels) :
    w ∈ enumerate labels u n cap ↔ w.total u = n := by
  simp only [enumerate,List.mem_filter,mem_bounded,decide_eq_true_eq]
  refine ⟨And.right,fun eq => ⟨?_,eq⟩⟩
  by_cases h : w.pair.b ≤ cap
  · exact h
  · have hb : cap+1 ≤ w.pair.b := by omega
    have hs := Nat.mul_le_mul hb hb
    unfold Witness.total Pair.norm at eq
    omega

/-- The two exhaustive enumerations agree as lists up to permutation.
The map leaves each original label occurrence in its own slot. -/
theorem finite_bijection (labels : List Label) {m small wide : Nat}
    (halfCover : m < (small+1)*(small+1)) (wholeCover : 2*m < (wide+1)*(wide+1)) :
    ((enumerate labels .half m small).map Witness.double).Perm
      (enumerate labels .whole (2*m) wide) := by
  have uniqueHalf : (enumerate labels .half m small).Nodup :=
    List.filter_sublist.nodup (bounded_nodup _ _)
  have uniqueMapped := nodup_map_inj uniqueHalf (f := Witness.double) (fun {_ _} eq => by
    have h := congrArg Witness.half eq
    simpa only [Witness.half_double] using h)
  have uniqueWhole : (enumerate labels .whole (2*m) wide).Nodup :=
    List.filter_sublist.nodup (bounded_nodup _ _)
  apply List.perm_iff_count.mpr
  intro w
  rw [uniqueMapped.count,uniqueWhole.count]
  have same : w ∈ (enumerate labels .half m small).map Witness.double ↔
      w ∈ enumerate labels .whole (2*m) wide := by
    constructor
    · intro hm
      obtain ⟨x,hx,rfl⟩ := List.mem_map.mp hm
      apply (mem_enumerate wholeCover _).mpr
      rw [x.double_total,(mem_enumerate halfCover _).mp hx]
    · intro hw
      let orig : At labels .whole (2*m) := ⟨w,(mem_enumerate wholeCover _).mp hw⟩
      let pre := downWitness orig
      exact List.mem_map.mpr ⟨pre.val,(mem_enumerate halfCover _).mpr pre.property,
        congrArg Subtype.val (witness_up_down orig)⟩
  simp only [same]

end EvenNorm
