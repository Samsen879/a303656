import Bridge

namespace DyadicShell

open EvenNorm

def upPow : Nat → Pair → Pair
  | 0,p => p
  | e+1,p => (upPow e p).double

def downPow : Nat → Pair → Pair
  | 0,p => p
  | e+1,p => downPow e p.half

theorem upPow_norm (e : Nat) (p : Pair) : (upPow e p).norm=2^e*p.norm := by
  induction e with
  | zero => simp [upPow]
  | succ e ih =>
    rw [upPow,Nat.pow_succ,Pair.double_norm,ih]
    ac_rfl

private theorem exact_half (e k : Nat) (p : Pair) (h : p.norm=2^(e+1)*k) :
    2 ∣ p.norm ∧ p.half.norm=2^e*k := by
  have scale : p.norm=2*(2^e*k) := by
    rw [h,Nat.pow_succ]
    ac_rfl
  have even : 2 ∣ p.norm := ⟨_,scale⟩
  have hc := p.twice_half_norm even
  rw [scale] at hc
  exact ⟨even,Nat.mul_left_cancel (by decide) hc⟩

theorem downPow_norm (e k : Nat) (p : Pair) (h : p.norm=2^e*k) :
    (downPow e p).norm=k := by
  induction e generalizing p with
  | zero => simpa [downPow] using h
  | succ e ih =>
    exact ih _ (exact_half e k p h).2

theorem down_up_pow (e : Nat) (p : Pair) : downPow e (upPow e p)=p := by
  induction e with
  | zero => rfl
  | succ e ih =>
    rw [downPow,upPow,Pair.half_double,ih]

theorem up_down_pow (e k : Nat) (p : Pair) (h : p.norm=2^e*k) :
    upPow e (downPow e p)=p := by
  induction e generalizing p with
  | zero => rfl
  | succ e ih =>
    obtain ⟨even,rest⟩ := exact_half e k p h
    change (upPow e (downPow e p.half)).double=p
    rw [ih _ rest,p.double_half even]

def upFiber {k : Nat} (e : Nat) (p : Fiber k) : Fiber (2^e*k) :=
  ⟨upPow e p.val,(upPow_norm e p.val).trans (congrArg (2^e*·) p.property)⟩

def downFiber {k : Nat} (e : Nat) (p : Fiber (2^e*k)) : Fiber k :=
  ⟨downPow e p.val,downPow_norm e k p.val p.property⟩

theorem down_up_fiber {k : Nat} (e : Nat) (p : Fiber k) : downFiber e (upFiber e p)=p :=
  Subtype.ext (down_up_pow e p.val)

theorem up_down_fiber {k : Nat} (e : Nat) (p : Fiber (2^e*k)) : upFiber e (downFiber e p)=p :=
  Subtype.ext (up_down_pow e k p.val p.property)

theorem twice_doubling (p : Pair) :
    (upPow 2 p).a=2*p.a ∧ (upPow 2 p).b=2*p.b := by
  have order := p.ordered
  simp only [upPow,Pair.double]
  omega

theorem zero_up_pow (e : Nat) : upPow e zeroPair=zeroPair := by
  induction e with
  | zero => rfl
  | succ e ih => rw [upPow,ih,zero_fixed.1]

theorem zero_down_pow (e : Nat) : downPow e zeroPair=zeroPair := by
  induction e with
  | zero => rfl
  | succ e ih => rw [downPow,zero_fixed.2,ih]

end DyadicShell
