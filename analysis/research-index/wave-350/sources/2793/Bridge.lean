import Witnesses

namespace OddGapBridge

open EvenNorm

private theorem square_mod_four (a : Nat) : a*a%4=a%2 := by
  have classes : a%4=0 ∨ a%4=1 ∨ a%4=2 ∨ a%4=3 := by omega
  rw [Nat.mul_mod a a 4]
  rcases classes with h | h | h | h <;> rw [h] <;> omega

theorem odd_norm_mod_four (p : Pair) (odd : p.norm%2=1) : p.norm%4=1 := by
  have hv : p.norm%4=(p.a%2+p.b%2)%4 := by
    rw [Pair.norm,Nat.add_mod,square_mod_four,square_mod_four]
  omega

/-- The target cannot be odd when the two original shifts have opposite parity. -/
theorem doubled_point_even {u v n : Nat} (different : u%2≠v%2) {p q : Pair}
    (hp : 2*u+p.norm=n) (hq : 2*v+q.norm=n) : n%2=0 := by
  by_cases he : n%2=0
  · exact he
  · have h₁ : p.norm%2=1 := by omega
    have h₂ : q.norm%2=1 := by omega
    have r₁ := odd_norm_mod_four p h₁
    have r₂ := odd_norm_mod_four q h₂
    omega

theorem doubled_point_even_of_odd_gap {u v n : Nat} (ordered : u≤v) (odd : (v-u)%2=1)
    {p q : Pair} (hp : 2*u+p.norm=n) (hq : 2*v+q.norm=n) : n%2=0 :=
  doubled_point_even (by omega) hp hq

/-- The obstruction also holds for arbitrary integral shifts. Represented norms are nonnegative. -/
theorem doubled_integer_even {u v n : Int} (oddGap : (v-u)%2=1) {p q : Pair}
    (hp : 2*u+(p.norm : Int)=n) (hq : 2*v+(q.norm : Int)=n) : n%2=0 := by
  by_cases even : n%2=0
  · exact even
  · have op : p.norm%2=1 := by omega
    have oq : q.norm%2=1 := by omega
    have fp : (p.norm : Int)%4=1 := by exact_mod_cast odd_norm_mod_four p op
    have fq : (q.norm : Int)%4=1 := by exact_mod_cast odd_norm_mod_four q oq
    omega

/-- When the denominator is positive the first two inequalities test (L/D,U/D]. -/
def InWindow (L U D : Int) (j n : Nat) : Prop :=
  L<D*(n : Int) ∧ D*(n : Int)≤U ∧ n%3=j%3

instance (L U D : Int) (j n : Nat) : Decidable (InWindow L U D j n) := by
  unfold InWindow
  infer_instance

theorem doubled_mod3 (m j : Nat) : (2*m)%3=(2*j)%3 ↔ m%3=j%3 := by omega

theorem doubled_mod6 (m : Nat) : (2*m)%6=2*(m%3) := by omega

theorem doubled_window (L U D : Int) (j m : Nat) :
    InWindow L U D j m ↔ InWindow (2*L) (2*U) D (2*j) (2*m) := by
  have scale : D*((2*m : Nat) : Int)=2*(D*(m : Int)) := by
    rw [Int.natCast_mul]
    exact Int.mul_left_comm D 2 _
  unfold InWindow
  rw [scale,doubled_mod3]
  omega

/-- An ordered pair of witness occurrences retains both original list slots. -/
structure Occurrence (left right : List Label) where
  n : Nat
  l : Witness left
  r : Witness right
  deriving Repr, DecidableEq

theorem Occurrence.ext {left right : List Label} {p q : Occurrence left right}
    (hn : p.n=q.n) (hl : p.l=q.l) (hr : p.r=q.r) : p=q := by
  cases p
  cases q
  cases hn
  cases hl
  cases hr
  rfl

def Occurrence.Valid {left right : List Label} (p : Occurrence left right) (u : Units) : Prop :=
  p.l.total u=p.n ∧ p.r.total u=p.n

def Occurrence.OddGap {left right : List Label} (p : Occurrence left right) : Prop :=
  p.l.label.halfShift%2≠p.r.label.halfShift%2

instance {left right : List Label} (p : Occurrence left right) : Decidable p.OddGap := by
  unfold Occurrence.OddGap
  infer_instance

def Occurrence.double {left right : List Label} (p : Occurrence left right) : Occurrence left right :=
  ⟨2*p.n,p.l.double,p.r.double⟩

def Occurrence.half {left right : List Label} (p : Occurrence left right) : Occurrence left right :=
  ⟨p.n/2,p.l.half,p.r.half⟩

theorem Occurrence.double_slots {left right : List Label} (p : Occurrence left right) :
    p.double.l.slot=p.l.slot ∧ p.double.r.slot=p.r.slot ∧
      p.double.l.label=p.l.label ∧ p.double.r.label=p.r.label := ⟨rfl,rfl,rfl,rfl⟩

theorem Occurrence.half_slots {left right : List Label} (p : Occurrence left right) :
    p.half.l.slot=p.l.slot ∧ p.half.r.slot=p.r.slot ∧
      p.half.l.label=p.l.label ∧ p.half.r.label=p.r.label := ⟨rfl,rfl,rfl,rfl⟩

theorem Occurrence.double_valid {left right : List Label} (p : Occurrence left right)
    (h : p.Valid .half) : p.double.Valid .whole :=
  ⟨p.l.double_total.trans (congrArg (2*·) h.1),
    p.r.double_total.trans (congrArg (2*·) h.2)⟩

theorem Occurrence.whole_even {left right : List Label} (p : Occurrence left right)
    (h : p.Valid .whole) (odd : p.OddGap) : p.n%2=0 := by
  obtain ⟨hL,hR⟩ := h
  change p.l.label.shift+p.l.pair.norm=p.n at hL
  change p.r.label.shift+p.r.pair.norm=p.n at hR
  rw [← p.l.label.twice_halfShift] at hL
  rw [← p.r.label.twice_halfShift] at hR
  exact doubled_point_even odd hL hR

private theorem Occurrence.reindex_whole {left right : List Label} (p : Occurrence left right)
    (h : p.Valid .whole) (even : p.n%2=0) :
    p.l.total .whole=2*(p.n/2) ∧ p.r.total .whole=2*(p.n/2) := by
  have eq : 2*(p.n/2)=p.n := by omega
  rwa [eq]

theorem Occurrence.half_valid {left right : List Label} (p : Occurrence left right)
    (h : p.Valid .whole) (even : p.n%2=0) : p.half.Valid .half := by
  obtain ⟨hL,hR⟩ := p.reindex_whole h even
  exact ⟨(downWitness ⟨p.l,hL⟩).property,(downWitness ⟨p.r,hR⟩).property⟩

theorem Occurrence.half_double {left right : List Label} (p : Occurrence left right) :
    p.double.half=p := by
  apply Occurrence.ext
  · change (2*p.n)/2=p.n
    omega
  · exact p.l.half_double
  · exact p.r.half_double

theorem Occurrence.double_half {left right : List Label} (p : Occurrence left right)
    (h : p.Valid .whole) (even : p.n%2=0) : p.half.double=p := by
  obtain ⟨hL,hR⟩ := p.reindex_whole h even
  apply Occurrence.ext
  · change 2*(p.n/2)=p.n
    omega
  · exact congrArg (fun x : At left .whole (2*(p.n/2)) => x.val) (witness_up_down ⟨p.l,hL⟩)
  · exact congrArg (fun x : At right .whole (2*(p.n/2)) => x.val) (witness_up_down ⟨p.r,hR⟩)

abbrev Slice (left right : List Label) (u : Units) (L U D : Int) (j : Nat) :=
  {p : Occurrence left right // p.Valid u ∧ p.OddGap ∧ InWindow L U D j p.n}

def forward {left right : List Label} {L U D : Int} {j : Nat}
    (p : Slice left right .half L U D j) : Slice left right .whole (2*L) (2*U) D (2*j) :=
  ⟨p.val.double,p.val.double_valid p.property.1,p.property.2.1,
    (doubled_window L U D j p.val.n).mp p.property.2.2⟩

def inverse {left right : List Label} {L U D : Int} {j : Nat}
    (p : Slice left right .whole (2*L) (2*U) D (2*j)) : Slice left right .half L U D j := by
  have even := p.val.whole_even p.property.1 p.property.2.1
  have eq : 2*(p.val.n/2)=p.val.n := by omega
  exact ⟨p.val.half,p.val.half_valid p.property.1 even,p.property.2.1,
    (doubled_window L U D j (p.val.n/2)).mpr (eq.symm ▸ p.property.2.2)⟩

theorem inverse_forward {left right : List Label} {L U D : Int} {j : Nat}
    (p : Slice left right .half L U D j) : inverse (forward p)=p :=
  Subtype.ext p.val.half_double

theorem forward_inverse {left right : List Label} {L U D : Int} {j : Nat}
    (p : Slice left right .whole (2*L) (2*U) D (2*j)) : forward (inverse p)=p :=
  Subtype.ext (p.val.double_half p.property.1 (p.val.whole_even p.property.1 p.property.2.1))

end OddGapBridge
