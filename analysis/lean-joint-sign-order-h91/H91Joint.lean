import JointAlternatives

namespace H91Joint

inductive OrderId where
  | a | b
  deriving Repr, DecidableEq

inductive Sign where
  | pp | pm | mp | mm
  deriving Repr, DecidableEq

def signs : List Sign := [.pp,.pm,.mp,.mm]
def orders : List OrderId := [.a,.b]

def Sign.coeffs : Sign → Int × Int
  | .pp => (1,1)
  | .pm => (1,-1)
  | .mp => (-1,1)
  | .mm => (-1,-1)

def Sign.text : Sign → String
  | .pp => "++"
  | .pm => "+-"
  | .mp => "-+"
  | .mm => "--"

abbrev Key := OrderId × Sign

def menu : List Key := orders.flatMap (fun order => signs.map (fun sign => (order,sign)))

theorem uniqueKeys : menu.Nodup := by decide +kernel

def p : Nat := 67763063787851521
def H : Nat := 3631649510045549017179160270682369
def x : Nat := 1411896129411405555447206829291890
def y : Nat := 1516326113719969158795029889328149
def a : Nat := 6815261554
def b : Nat := 2489825329

def failC : Nat := 9665807472
def passC : Nat := 7487244648
def addresses : List Nat := [failC,passC]

structure Block where
  q : Nat
  orderA : Nat
  orderB : Nat
  deriving Repr, DecidableEq

def blocks : List Block :=
  [⟨29,1,29⟩,⟨137,137,1⟩,⟨293,293,293⟩,⟨1187,1187,1187⟩,⟨9,9,9⟩]

def Block.request (d : Block) : OrderId → Nat
  | .a => d.orderA
  | .b => d.orderB

def exponent (c : Nat) (s : Sign) : Int :=
  let (e,f) := s.coeffs
  e * (a : Int) + f * (b : Int) - (c : Int)

def exactOrder (q : Nat) (z : Int) : Nat := q / Int.gcd (q : Int) z

theorem exactOrder_residue (q : Nat) (z : Int) :
    exactOrder q (z % (q : Int)) = exactOrder q z := by
  calc
    _ = exactOrder q (z % (q : Int) + (q : Int) * (z / (q : Int))) := by simp [exactOrder]
    _ = _ := congrArg (exactOrder q) (Int.emod_add_mul_ediv z (q : Int))

def observed (c : Nat) (d : Block) (sign : Sign) : Nat := exactOrder d.q (exponent c sign)

def test (c : Nat) (d : Block) (key : Key) : Bool :=
  observed c d key.2 == d.request key.1

def tests (c : Nat) : List (Key → Bool) := blocks.map (test c)
abbrev JointMask := BitVec menu.length

def localMasks (c : Nat) : List JointMask := (tests c).map (Joint.mask menu)

def verdict (c : Nat) : JointMask := Joint.jointMask menu (tests c)

theorem nativeBit (c : Nat) (i : Fin menu.length) :
    (verdict c).getLsbD i = true ↔
      ∀ d ∈ blocks, observed c d menu[i.val].2 = d.request menu[i.val].1 := by
  rw [verdict,Joint.commonAlternative]
  constructor
  · intro hall d hd
    exact beq_iff_eq.mp (hall _ (List.mem_map.mpr ⟨d,hd,rfl⟩))
  · intro hall row hrow
    obtain ⟨d,hd,rfl⟩ := List.mem_map.mp hrow
    exact beq_iff_eq.mpr (hall d hd)

def survivors : List Nat := Joint.accepted menu tests addresses

theorem survivorSpec (c : Nat) :
    c ∈ survivors ↔ c ∈ addresses ∧ ∃ key ∈ menu, ∀ d ∈ blocks, observed c d key.2 = d.request key.1 := by
  rw [survivors,Joint.mem_accepted]
  simp only [tests,List.forall_mem_map, test,beq_iff_eq]

theorem uniqueAddresses : addresses.Nodup := by decide +kernel

theorem survivors_unique : survivors.Nodup := Joint.accepted_nodup menu tests uniqueAddresses

theorem nativeCountOnce (c : Nat) :
    survivors.count c =
      if c ∈ addresses ∧ ∃ key ∈ menu, ∀ d ∈ blocks, observed c d key.2 = d.request key.1
      then 1 else 0 := by
  classical
  rw [survivors_unique.count]
  simp only [survivorSpec]

def N : Nat := blocks.foldr (fun d n => d.q * n) 1
def targetOrder (o : OrderId) : Nat := blocks.foldr (fun d n => d.request o * n) 1

def fullMatch (c : Nat) (key : Key) : Bool :=
  exactOrder N (exponent c key.2) == targetOrder key.1

private theorem finiteFullCheck :
    addresses.all (fun c => verdict c == Joint.mask menu (fullMatch c)) = true := by
  decide +kernel

theorem nativeFullOrder (c : Nat) (hc : c ∈ addresses) (i : Fin menu.length) :
    (verdict c).getLsbD i = true ↔ exactOrder N (exponent c menu[i.val].2) = targetOrder menu[i.val].1 := by
  rw [beq_iff_eq.mp (List.all_eq_true.mp finiteFullCheck c hc),Joint.mask_bit]
  exact beq_iff_eq

/-- Failure of the shortcut that tests upper divisibility of the order. -/
theorem properSuborder :
    exactOrder N (exponent failC .pp) = 3130119 ∧
      3130119 < targetOrder .a ∧ 3130119 ∣ targetOrder .a ∧
      3130119 < targetOrder .b ∧ 3130119 ∣ targetOrder .b := by
  decide +kernel

end H91Joint
