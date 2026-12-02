import LabelQuartic

namespace LabelFourth.Fixture

open LabelCube

inductive Label where
  | shift28Left | shift28Right | shift2 | shift8 | shift10
  deriving DecidableEq

def labels : List Label := [.shift28Left, .shift28Right, .shift2, .shift8, .shift10]

def shift : Label → Int
  | .shift28Left | .shift28Right => 28
  | .shift2 => 2
  | .shift8 => 8
  | .shift10 => 10

/-- Synthetic witness weights chosen to distinguish the repeated roles. -/
def weight : Label → Nat
  | .shift28Left | .shift10 => 2
  | .shift28Right => 3
  | .shift2 => 1
  | .shift8 => 4

def menu : List Int := support (labels.map shift)
def g : Int → Nat := groupWeight labels shift weight

def expected : Parts := ⟨898, 5912, 3654, 9312, 960⟩

theorem retained_copies :
    g 28 = 5 ∧ multiplicity labels shift 28 = 2 ∧
      groupWeight [.shift28Left, .shift28Left, .shift28Right] shift weight 28 = 7 := by
  decide +kernel

theorem direct_values : direct labels shift weight = expected := by
  decide +kernel

theorem grouped_values : grouped labels shift weight = expected :=
  (exact_partition labels shift weight).symm.trans direct_values

theorem total_value : (grouped labels shift weight).total = 20736 := by
  rw [grouped_values]
  decide +kernel

def selectedRepeated (r a b : Int) : Nat :=
  12 * order4 menu g (fun x y z t =>
    if x = r ∧ z = a ∧ t = b then increasingSingles x y z t else 0)

def repeated28 : Nat := selectedRepeated 28 2 8
def repeated8 : Nat := selectedRepeated 8 2 28

theorem repeated_role_countercontrol :
    repeated28 = 1200 ∧ repeated8 = 960 ∧ repeated28 ≠ repeated8 := by
  decide +kernel

def orderedTwoPairs : Nat := 6 * order4 menu g firstPairing

theorem double_pair_countercontrol :
    orderedTwoPairs = 7308 ∧ (grouped labels shift weight).twoPairs = 3654 ∧
      orderedTwoPairs ≠ (grouped labels shift weight).twoPairs := by
  decide +kernel

end LabelFourth.Fixture
