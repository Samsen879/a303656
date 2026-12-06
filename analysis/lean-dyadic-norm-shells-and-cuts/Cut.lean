import Shell

namespace DyadicShell

open EvenNorm

def floorCut (e : Nat) (t x : Int) : Int := (x-t)/((2^e : Nat) : Int)

abbrev SmallCut (left right : List Label) (e h : Nat) (L U t : Int) :=
  {p : OffsetOccurrence left right // Valid h p ∧ InCut (floorCut e t L) (floorCut e t U) 0 p.n}

abbrev LargeCut (left right : List Label) (e h : Nat) (L U t : Int) :=
  {p : OffsetOccurrence left right // Valid (2^e*h) p ∧ 2^e ∣ p.n ∧ InCut L U t p.n}

private def asAt {left right : List Label} {h : Nat} (p : OffsetOccurrence left right)
    (v : Valid h p) : AtOffset left right h p.n := ⟨p,rfl,v⟩

private def asMultiple {left right : List Label} (e : Nat) {h : Nat} (p : OffsetOccurrence left right)
    (v : Valid (2^e*h) p) (d : 2^e ∣ p.n) : AtOffset left right (2^e*h) (2^e*(p.n/2^e)) := by
  have eq := Nat.mul_div_cancel_left' d
  exact ⟨p,eq.symm,by rwa [eq]⟩

def upCut {left right : List Label} {e h : Nat} {L U t : Int}
    (p : SmallCut left right e h L U t) : LargeCut left right e h L U t := by
  let q := upAt e (asAt p.val p.property.1)
  have v : Valid (2^e*h) q.val := by
    unfold Valid
    rw [q.property.1]
    exact q.property.2
  refine ⟨q.val,v,⟨p.val.n,q.property.1⟩,?_⟩
  rw [q.property.1]
  exact (dyadic_cut e L U t _).mpr p.property.2

def downCut {left right : List Label} {e h : Nat} {L U t : Int}
    (p : LargeCut left right e h L U t) : SmallCut left right e h L U t := by
  let q := asMultiple e p.val p.property.1 p.property.2.1
  let r := downAt e q
  have v : Valid h r.val := by
    unfold Valid
    rw [r.property.1]
    exact r.property.2
  refine ⟨r.val,v,?_⟩
  rw [r.property.1]
  apply (dyadic_cut e L U t _).mp
  change InCut L U t (2^e*(p.val.n/2^e))
  rw [Nat.mul_div_cancel_left' p.property.2.1]
  exact p.property.2.2

theorem down_up_cut {left right : List Label} {e h : Nat} {L U t : Int}
    (p : SmallCut left right e h L U t) : downCut (upCut p)=p := by
  apply Subtype.ext
  change lower e (raise e p.val)=p.val
  exact congrArg (fun r : AtOffset left right h p.val.n => r.val)
    (down_up_at e (asAt p.val p.property.1))

theorem up_down_cut {left right : List Label} {e h : Nat} {L U t : Int}
    (p : LargeCut left right e h L U t) : upCut (downCut p)=p := by
  apply Subtype.ext
  change raise e (lower e p.val)=p.val
  exact congrArg (fun r : AtOffset left right (2^e*h) (2^e*(p.val.n/2^e)) => r.val)
    (up_down_at e (asMultiple e p.val p.property.1 p.property.2.1))

theorem up_cut_keeps_slots {left right : List Label} {e h : Nat} {L U t : Int}
    (p : SmallCut left right e h L U t) :
    (upCut p).val.l.slot=p.val.l.slot ∧ (upCut p).val.r.slot=p.val.r.slot :=
  raise_slots e p.val

theorem four_chart {left right : List Label} {h k : Nat} (p : AtOffset left right h k) :
    (upAt 2 p).val=p.val.double.double :=
  raise_two p.val

theorem four_cut_chart {left right : List Label} {h : Nat} {L U t : Int}
    (p : SmallCut left right 2 h L U t) :
    (upCut p).val=p.val.double.double :=
  raise_two p.val

/-- Specialize the general cut bijection to the residue-zero shell at any gap divisible by four. -/
theorem four_shell_cut_iff {left right : List Label} {h : Nat} (gap : 4 ∣ h)
    (L U t : Int) (p : OffsetOccurrence left right) :
    (Valid h p ∧ FourShell 0 p.n ∧ InCut L U t p.n) ↔
      (Valid (2^2*(h/4)) p ∧ 2^2 ∣ p.n ∧ InCut L U t p.n) := by
  change (Valid h p ∧ p.n%4=0 ∧ InCut L U t p.n) ↔
    (Valid (4*(h/4)) p ∧ 4 ∣ p.n ∧ InCut L U t p.n)
  rw [Nat.mul_div_cancel_left' gap,Nat.dvd_iff_mod_eq_zero]

end DyadicShell
