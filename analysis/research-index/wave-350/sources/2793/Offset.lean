import Power

namespace DyadicShell

open EvenNorm

/-- Use the existing occurrence type with n interpreted as the offset from
the larger shift. Both original list slots travel with the witnesses. -/
abbrev OffsetOccurrence := OddGapBridge.Occurrence

def Valid {left right : List Label} (h : Nat) (p : OffsetOccurrence left right) : Prop :=
  p.l.pair.norm=p.n+h ∧ p.r.pair.norm=p.n

abbrev AtOffset (left right : List Label) (h k : Nat) :=
  {p : OffsetOccurrence left right // p.n=k ∧ p.l.pair.norm=k+h ∧ p.r.pair.norm=k}

def raise {left right : List Label} (e : Nat) (p : OffsetOccurrence left right) :
    OffsetOccurrence left right :=
  ⟨2^e*p.n,⟨p.l.slot,upPow e p.l.pair⟩,⟨p.r.slot,upPow e p.r.pair⟩⟩

def lower {left right : List Label} (e : Nat) (p : OffsetOccurrence left right) :
    OffsetOccurrence left right :=
  ⟨p.n/2^e,⟨p.l.slot,downPow e p.l.pair⟩,⟨p.r.slot,downPow e p.r.pair⟩⟩

theorem raise_slots {left right : List Label} (e : Nat) (p : OffsetOccurrence left right) :
    (raise e p).l.slot=p.l.slot ∧ (raise e p).r.slot=p.r.slot :=
  ⟨rfl,rfl⟩

theorem lower_slots {left right : List Label} (e : Nat) (p : OffsetOccurrence left right) :
    (lower e p).l.slot=p.l.slot ∧ (lower e p).r.slot=p.r.slot :=
  ⟨rfl,rfl⟩

theorem raise_two {left right : List Label} (p : OffsetOccurrence left right) :
    raise 2 p=p.double.double := by
  apply OddGapBridge.Occurrence.ext
  · change 4*p.n=2*(2*p.n)
    omega
  · rfl
  · rfl

def upAt {left right : List Label} {h k : Nat} (e : Nat)
    (p : AtOffset left right h k) : AtOffset left right (2^e*h) (2^e*k) := by
  refine ⟨raise e p.val,congrArg (2^e*·) p.property.1,?_,?_⟩
  · change (upPow e p.val.l.pair).norm=2^e*k+2^e*h
    rw [upPow_norm,p.property.2.1,Nat.mul_add]
  · exact (upPow_norm e p.val.r.pair).trans (congrArg (2^e*·) p.property.2.2)

def downAt {left right : List Label} {h k : Nat} (e : Nat)
    (p : AtOffset left right (2^e*h) (2^e*k)) : AtOffset left right h k := by
  have hl : p.val.l.pair.norm=2^e*(k+h) := by
    rw [p.property.2.1,Nat.mul_add]
  refine ⟨lower e p.val,?_,downPow_norm e (k+h) _ hl,downPow_norm e k _ p.property.2.2⟩
  change p.val.n/2^e=k
  rw [p.property.1,Nat.mul_div_cancel_left _ (Nat.two_pow_pos e)]

theorem down_up_at {left right : List Label} {h k : Nat} (e : Nat)
    (p : AtOffset left right h k) : downAt e (upAt e p)=p := by
  apply Subtype.ext
  apply OddGapBridge.Occurrence.ext
  · change (2^e*p.val.n)/2^e=p.val.n
    exact Nat.mul_div_cancel_left _ (Nat.two_pow_pos e)
  · exact Witness.ext rfl (down_up_pow e _)
  · exact Witness.ext rfl (down_up_pow e _)

theorem up_down_at {left right : List Label} {h k : Nat} (e : Nat)
    (p : AtOffset left right (2^e*h) (2^e*k)) : upAt e (downAt e p)=p := by
  apply Subtype.ext
  apply OddGapBridge.Occurrence.ext
  · change 2^e*(p.val.n/2^e)=p.val.n
    rw [p.property.1,Nat.mul_div_cancel_left _ (Nat.two_pow_pos e)]
  · refine Witness.ext rfl ?_
    apply up_down_pow e (k+h)
    rw [p.property.2.1,Nat.mul_add]
  · exact Witness.ext rfl (up_down_pow e k _ p.property.2.2)

/-- The offset lives in the nonnegative integers. Physical inequalities use Int,
so a translated endpoint less than the larger shift is preserved. -/
def InCut (L U t : Int) (k : Nat) : Prop := L<t+(k : Int) ∧ t+(k : Int)≤U

instance (L U t : Int) (k : Nat) : Decidable (InCut L U t k) := by
  unfold InCut
  infer_instance

theorem scaled_cut (a : Nat) (pos : 0<a) (L U t : Int) (k : Nat) :
    InCut L U t (a*k) ↔ InCut ((L-t)/(a : Int)) ((U-t)/(a : Int)) 0 k := by
  have h : (0 : Int)<(a : Int) := by omega
  simp only [InCut,Int.natCast_mul,Int.zero_add,
    Int.ediv_lt_iff_lt_mul h,Int.le_ediv_iff_mul_le h]
  rw [Int.mul_comm (k : Int) (a : Int)]
  omega

theorem dyadic_cut (e : Nat) (L U t : Int) (k : Nat) :
    InCut L U t (2^e*k) ↔ InCut ((L-t)/((2^e : Nat) : Int))
      ((U-t)/((2^e : Nat) : Int)) 0 k :=
  scaled_cut _ (Nat.two_pow_pos e) L U t k

theorem zero_atom (e : Nat) (L U t : Int) :
    InCut ((L-t)/((2^e : Nat) : Int)) ((U-t)/((2^e : Nat) : Int)) 0 0 ↔ L<t ∧ t≤U := by
  rw [← dyadic_cut]
  simp [InCut]

theorem residue15_scale (e k j : Nat) :
    (2^e*k)%15=(2^e*j)%15 ↔ k%15=j%15 := by
  induction e with
  | zero => simp
  | succ e ih =>
    have cancel (x y : Nat) : (2*x)%15=(2*y)%15 ↔ x%15=y%15 := by omega
    rw [Nat.pow_succ,Nat.mul_assoc,Nat.mul_assoc,Nat.mul_left_comm (2^e) 2 k,
      Nat.mul_left_comm (2^e) 2 j,cancel,ih]

end DyadicShell
